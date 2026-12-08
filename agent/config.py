"""Configurazione: legge /opt/cgslim-agent/.env senza dipendenze esterne."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_DIR = ROOT / "state"
REPORTS_DIR = ROOT / "reports"
KNOWLEDGE_DIR = ROOT / "knowledge"


def _load_env(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env(ROOT / ".env")


def env(name: str, default: str = "") -> str:
    return os.environ.get(name, default)


# Macchine di sviluppo/test: fuori dai controlli (decisione utente 2026-11-01)
EXCLUDED_MHD_PREFIXES = ("7788", "7777")

# I centri commerciali spengono le macchine la notte (si riaccendono 05-09):
# offline e' un problema solo in questa fascia, ora italiana [inizio, fine)
ACTIVE_HOURS = (10, 20)

# Soglie del livello 1 (regole). Valori tarati sui dati di novembre 2026.
OFFLINE_WARN_MIN = 35        # il reporter manda ogni 15 min: 35 = due giri persi
OFFLINE_CRIT_HOURS = 6
RUNTIME_STALE_S = 300        # heartbeat di main.py vecchio con Pi online
REBOOT_STORM = (3, 6)        # >= 3 reboot in 6 ore
RESTART_STORM = (5, 6)       # >= 5 app_restart in 6 ore
CPU_TEMP_WARN = 75.0
DISK_FREE_WARN_MB = 1000
CLOCK_SKEW_WARN_S = 120
RENOTIFY_HOURS = 12          # un problema critico ancora aperto si ripete ogni 12 h
# Minuti di persistenza prima del primo avviso, per gli stati che vanno e vengono
DEBOUNCE_MIN = {"pos_error": 30, "runtime_stale": 15, "app_not_running": 15}

# Telegram del livello 1 (decisione utente 2026-12-08: troppi messaggi, si finiva per
# ignorarli). Il check gira ogni 15 min ma gli avvisi vanno in coda e partono in un
# solo messaggio riassuntivo: al massimo uno ogni ora, solo in questa fascia oraria
# (ora italiana, [inizio, fine): 21 = l'ultimo parte verso le 20). Il report delle
# 10:00 resta com'e'; quello che e' in coda da prima del report non viene ripetuto.
DIGEST_HOURS = (11, 21)
DIGEST_MIN_GAP_MIN = 55      # 55 e non 60: il timer non scatta al secondo preciso
DAILY_REPORT_HOUR = 10

# Urgenti: scavalcano la coda e partono subito, in un messaggio a parte (decisione
# utente 2026-12-08). Solo cio' che ferma gli incassi e non si sistema da solo, o
# che tocca un cliente/soldi, o lo stesso guasto su tante macchine insieme.
URGENT_HOURS = (9, 21)       # fuori fascia restano nel riassunto/report (di notte sono spente)
URGENT_NOW = {"gmi_blocked", "serial_recovery_exhausted", "gate_short_change"}
URGENT_AFTER_MIN = {"app_not_running": 30, "serial_missing": 30}  # solo se dura
URGENT_FLEET = {"pos_error", "app_down", "gmi_flash_failed"}      # raggruppati, >= 3 macchine
URGENT_FLEET_MIN_DEVICES = 3
# Freno: al massimo un urgente per macchina (o per guasto di flotta) al giorno, e lo
# stesso problema aperto non torna mai urgente
