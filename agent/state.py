"""Memoria degli avvisi tra un giro e l'altro (state/alerts.json).

Decide cosa mandare: nuovo problema, critico ancora aperto da ripetere,
problema risolto. Gli eventi puntuali (flash fallito, eccezione...) non
"si risolvono": escono dalla finestra e basta, senza messaggio di chiusura.
"""
import json
import os
from datetime import datetime, timedelta, timezone

from . import config as cfg
from .checks import EVENT_RULES, Finding

STATE_FILE = cfg.STATE_DIR / "alerts.json"
POINT_EVENTS = set(EVENT_RULES) | {"exception"}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def load() -> dict:
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {"open": {}, "history": []}


def save(state: dict) -> None:
    cfg.STATE_DIR.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    os.replace(tmp, STATE_FILE)


def diff(state: dict, findings: list[Finding]) -> tuple[list[Finding], list[Finding], list[dict]]:
    """Ritorna (nuovi da avvisare, critici da ripetere, risolti) e aggiorna state."""
    now = _now()
    open_ = state.setdefault("open", {})
    history = state.setdefault("history", [])
    current = {f.key: f for f in findings}

    new, repeat = [], []
    for key, f in current.items():
        rec = open_.get(key)
        if rec is None or rec.get("last_sent") is None:
            # mai avvisato: parte solo se e' grave e dura da almeno DEBOUNCE_MIN
            if rec is None:
                rec = open_[key] = {"rule": f.rule, "severity": f.severity, "device_id": f.device_id,
                                    "first_seen": now.isoformat(), "last_sent": None}
            rec.update(key=key, severity=f.severity, last_seen=now.isoformat(), title=f.title, detail=f.detail)
            open_for = now - datetime.fromisoformat(rec["first_seen"])
            if f.severity in ("crit", "warn") and \
                    open_for >= timedelta(minutes=cfg.DEBOUNCE_MIN.get(f.rule, 0)):
                new.append(f)
                rec["last_sent"] = now.isoformat()
            continue
        rec.update(key=key, last_seen=now.isoformat(), title=f.title, detail=f.detail)
        escalated = f.severity == "crit" and rec["severity"] != "crit"
        rec["severity"] = f.severity
        last_sent = datetime.fromisoformat(rec["last_sent"]) if rec.get("last_sent") else None
        if escalated or (f.severity == "crit" and
                         (last_sent is None or now - last_sent > timedelta(hours=cfg.RENOTIFY_HOURS))):
            repeat.append(f)
            rec["last_sent"] = now.isoformat()

    resolved = []
    for key in list(open_):
        if key in current:
            continue
        rec = open_.pop(key)
        rec["resolved_at"] = now.isoformat()
        history.append(rec)
        if rec["rule"] not in POINT_EVENTS and rec.get("last_sent"):
            resolved.append(rec)
    # storico per il report giornaliero: ultimi 14 giorni
    cutoff = (now - timedelta(days=14)).isoformat()
    state["history"] = [h for h in history if h.get("resolved_at", "") > cutoff]
    return new, repeat, resolved


# --- Coda per il riassunto orario su Telegram --------------------------------
# diff() decide COSA meriterebbe un avviso; qui si decide QUANDO mandarlo. Gli
# avvisi restano in state["outbox"] fino al prossimo invio consentito (uno all'ora,
# solo in cfg.DIGEST_HOURS). Un problema che compare e si risolve tra due invii
# non arriva proprio: niente "nuovo" seguito dal "risolto" (era la gran parte del
# rumore: sottotensioni e offline brevi).

def _item(f: Finding, now: datetime) -> dict:
    return {"key": f.key, "rule": f.rule, "severity": f.severity, "title": f.title,
            "detail": f.detail, "devices": f.data.get("devices") or [], "queued_at": now.isoformat()}


def enqueue(state: dict, new: list[Finding], repeat: list[Finding], resolved: list[dict]) -> None:
    now = _now()
    box = state.setdefault("outbox", {"new": {}, "repeat": {}, "resolved": {}})
    for f in new:
        box["new"][f.key] = _item(f, now)
        box["resolved"].pop(f.key, None)
    for f in repeat:
        if f.key in box["new"]:  # non ancora mandato come nuovo: resta tra i nuovi, aggiornato
            box["new"][f.key] = _item(f, now)
        else:
            box["repeat"][f.key] = _item(f, now)
    for rec in resolved:
        key = rec.get("key") or _key_of(rec)
        if box["new"].pop(key, None):  # mai mandato: sparisce e basta
            continue
        box["repeat"].pop(key, None)
        box["resolved"][key] = {"key": key, "title": rec.get("title", ""), "queued_at": now.isoformat()}


def _key_of(rec: dict) -> str:
    """Per i record scritti prima che diff() salvasse la chiave: stessa regola di Finding.key."""
    return Finding(rec["rule"], rec.get("severity", "warn"), rec.get("device_id"), "", rec.get("detail", "")).key


def take_digest(state: dict, force: bool = False) -> dict | None:
    """Se adesso si puo' mandare, svuota la coda e ritorna {new, repeat, resolved}."""
    from zoneinfo import ZoneInfo

    now = _now()
    local = now.astimezone(ZoneInfo("Europe/Rome"))
    if not force:
        start, end = cfg.DIGEST_HOURS
        if not start <= local.hour < end:
            return None
        last = state.get("last_digest")
        if last and now - datetime.fromisoformat(last) < timedelta(minutes=cfg.DIGEST_MIN_GAP_MIN):
            return None
    box = state.get("outbox") or {}
    # quello che era in coda prima del report delle 10 e' gia' nel report
    report = local.replace(hour=cfg.DAILY_REPORT_HOUR, minute=0, second=0, microsecond=0)
    cutoff = report if local >= report else report - timedelta(days=1)
    out = {k: [v for v in (box.get(k) or {}).values()
               if datetime.fromisoformat(v["queued_at"]) >= cutoff]
           for k in ("new", "repeat", "resolved")}
    if not any(out.values()):
        state["outbox"] = {"new": {}, "repeat": {}, "resolved": {}}
        return None
    return out


def mark_digest_sent(state: dict) -> None:
    state["outbox"] = {"new": {}, "repeat": {}, "resolved": {}}
    state["last_digest"] = _now().isoformat()
