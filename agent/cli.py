"""cgslim-agent: controllo della flotta CGSLIM.

  python -m agent.cli check [--dry-run] [--now]  livello 1, ogni 15 min (timer systemd);
                                          Telegram: riassunto max 1/ora, 11-20 (vedi config)
  python -m agent.cli status              stampa i problemi aperti adesso, senza inviare
  python -m agent.cli telegram-chat-id    legge il chat_id dopo /start al bot
  python -m agent.cli daily [--no-send] [--force]  livello 2, report giornaliero con Claude (timer 10:00)
  python -m agent.cli inbox               messaggi al bot -> note per l'agente (prima di ogni check)
"""
import argparse
import json
import sys
import urllib.request

from . import checks, db, gitsync, notify, state
from .config import env

ICON = {"crit": "🔴", "warn": "🟠", "info": "⚪"}
CHECK_WINDOW_H = 0.5  # eventi puntuali: un po' piu' del passo del timer, il doppione lo toglie state


def _fmt(f: dict) -> str:
    """f: voce della coda (state._item)."""
    line = f"{ICON[f['severity']]} <b>{notify.esc(f['title'])}</b>"
    if f.get("detail"):
        line += f"\n    {notify.esc(f['detail'])}"
    if f.get("devices"):
        line += f"\n    <i>{notify.esc(', '.join(f['devices']))}</i>"
    return line


def _by_severity(items: list[dict]) -> list[dict]:
    return sorted(items, key=lambda f: (checks.SEVERITY_ORDER.get(f["severity"], 9), f["title"]))


def cmd_check(args) -> int:
    with db.connect() as conn:
        devices = db.devices(conn, slim=True)
        events = db.events(conn, hours=6)
    devices, events = checks.production_only(devices, events)
    findings = checks.run_all(devices, events, CHECK_WINDOW_H) + checks.check_server()
    st = state.load()
    new, repeat, resolved = state.diff(st, findings)
    state.enqueue(st, new, repeat, resolved)  # parte col riassunto orario, non subito
    urgent = state.take_urgent(st, findings)  # tranne questi: subito, messaggio a parte
    digest = state.take_digest(st, force=args.now)

    urgent_msg = ""
    if urgent:
        urgent_msg = "🚨 <b>URGENTE · Flotta CGSLIM</b>\n\n" + "\n".join(_fmt(f) for f in _by_severity(urgent))

    msg = ""
    if digest:
        parts = []
        if digest["new"]:
            parts.append("<b>Nuovi problemi</b>\n" + "\n".join(_fmt(f) for f in _by_severity(digest["new"])))
        if digest["repeat"]:
            parts.append("<b>Ancora aperti</b>\n" + "\n".join(_fmt(f) for f in _by_severity(digest["repeat"])))
        if digest["resolved"]:
            parts.append("<b>Risolti</b>\n" + "\n".join(f"✅ {notify.esc(r['title'])}"
                                                         for r in digest["resolved"]))
        online = sum(1 for d in devices if d["age_s"] < 35 * 60)
        msg = f"🛠 <b>Flotta CGSLIM</b> · {online}/{len(devices)} online\n\n" + "\n\n".join(parts)

    if args.dry_run:
        box = st.get("outbox") or {}
        print(urgent_msg + "\n" if urgent_msg else "", end="")
        print(msg or "(niente riassunto in questo giro)")
        print(f"\n[dry-run] aperti: {len(findings)}, nuovi {len(new)}, ripetuti {len(repeat)}, "
              f"risolti {len(resolved)}, urgenti {len(urgent)}; in coda: " + ", ".join(f"{k} {len(v)}" for k, v in box.items()))
        return 0
    if urgent_msg:
        notify.telegram(urgent_msg)
    if msg:
        notify.telegram(msg)
    if digest:
        state.mark_digest_sent(st)
    state.save(st)  # dopo l'invio: se Telegram fallisce, il prossimo giro ritenta
    return 0


def cmd_status(args) -> int:
    with db.connect() as conn:
        devices = db.devices(conn, slim=True)
        events = db.events(conn, hours=24)
    devices, events = checks.production_only(devices, events)
    findings = checks.run_all(devices, events, 24)
    online = sum(1 for d in devices if d["age_s"] < 35 * 60)
    print(f"Macchine {len(devices)}, online {online}, problemi {len(findings)}\n")
    for f in findings:
        print(f"{ICON[f.severity]} {f.title}" + (f"\n     {f.detail}" if f.detail else "")
              + (f"\n     {', '.join(f.data['devices'])}" if f.data.get("devices") else ""))
    return 0


def cmd_chat_id(args) -> int:
    url = f"https://api.telegram.org/bot{env('TELEGRAM_BOT_TOKEN')}/getUpdates"
    with urllib.request.urlopen(url, timeout=20) as r:
        updates = json.load(r).get("result", [])
    chats = {(u.get("message") or {}).get("chat", {}).get("id"): (u.get("message") or {}).get("chat", {})
             for u in updates if u.get("message")}
    if not chats:
        print("Nessun messaggio: scrivi /start al bot e riprova")
        return 1
    for cid, chat in chats.items():
        print(cid, chat.get("username") or chat.get("title") or chat.get("first_name"))
    return 0


def cmd_daily(args) -> int:
    from . import daily
    usage = daily.run(send=not args.no_send, force=args.force)
    print(f"report fatto: {usage}")
    # il registro va nel repo: e' cosi' che arriva allo sviluppo. Il server committa
    # solo i dati; il codice arriva dal Mac, quindi rebase sui commit di GitHub
    print("git:", gitsync.commit_and_push(["ISSUES.md", "reports", "data", "notes"],
                                          "Report giornaliero e registro problemi"))
    return 0


def cmd_inbox(args) -> int:
    """Messaggi al bot -> note per l'agente (gira prima di ogni check, ogni 15 min)."""
    from . import notes

    if notes.poll_telegram():
        print("git:", gitsync.commit_and_push(["notes"], "Note da Telegram"))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(prog="cgslim-agent")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--dry-run", action="store_true")
    c.add_argument("--now", action="store_true", help="manda subito il riassunto, ignora fascia oraria e pausa")
    c.set_defaults(fn=cmd_check)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    sub.add_parser("telegram-chat-id").set_defaults(fn=cmd_chat_id)
    sub.add_parser("inbox").set_defaults(fn=cmd_inbox)
    d = sub.add_parser("daily")
    d.add_argument("--no-send", action="store_true", help="scrive report e registro senza inviarli")
    d.add_argument("--force", action="store_true", help="analisi con Claude anche senza novita'")
    d.set_defaults(fn=cmd_daily)
    args = p.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
