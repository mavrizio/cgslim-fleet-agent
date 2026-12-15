# Piano: stato della flotta "quasi in tempo reale" leggibile da Claude

_Memoria della chiacchierata con Claude del 15/12/2026 sera. Da riprendere con Claude Code._

## Il problema
Da Claude (app, anche a voce in macchina) non si raggiunge il DB della flotta: le credenziali
`fleet_agent` stanno solo nel `.env` del server di casa (`/opt/cgslim-agent`). Oggi Claude può
leggere solo i report giornalieri in `reports/`, cioè lo stato delle 10:00.

Obiettivo: Maurizio vuole lo stato in tempo reale, da qualunque postazione.

## Decisione presa
- **Niente porte aperte** sul server di casa (niente API esposte, niente tunnel verso il DB).
  Sicurezza prima di tutto: il tempo reale vero (Tailscale/Cloudflare Tunnel + endpoint di sola
  lettura) si valuta più avanti, eventualmente.
- **Via di mezzo**: il server pubblica ogni 15 minuti un piccolo **snapshot dello stato** in un
  posto che Claude sa già leggere. Il server spinge fuori i dati, nessuno entra.
- **Zero token** per lo snapshot: lo scrive codice Python, non un modello. Claude consuma token
  solo quando Maurizio chiede "come va la flotta?" (legge il file) e nel report del mattino.

## Cosa contiene lo snapshot (breve, leggibile a voce)
File unico, es. `stato/STATO.md` (+ eventuale `stato/stato.json`):
- ora di generazione (Europe/Rome) e "età" dei dati;
- totale macchine / online / offline, con elenco offline (MHD, centro, da quando);
- avvisi aperti dal livello 1 (`state/alerts.json`): critici prima;
- pagamenti ultime 2-3 ore e ultime 24 h: approvati / rifiutati / timeout / error, e le macchine
  con carte che non passano;
- macchine con sottotensione, seriale assente, GMI bloccata, POS in errore.
Niente segreti, niente IP, niente TID completi se non servono.

## Dove pubblicarlo — due opzioni da scegliere domani
1. **GitHub (consigliata da valutare per prima)**: il server già fa commit/push di `reports/` e
   `ISSUES.md`, quindi ha già le credenziali. Per non riempire la storia di `main` con un commit
   ogni 15 min: branch dedicato `stato` riscritto ogni volta (un solo commit, `push --force` solo
   su quel branch). Claude lo legge clonando quel branch.
   - Attenzione: il repo `cgslim-fleet-agent` è **pubblico**. Lo snapshot finirebbe pubblico.
     Valutare se va bene, oppure rendere il repo privato / usare un repo privato separato
     (es. `cgslim-fleet-stato`).
2. **Google Drive**: un file aggiornato sul Drive di Maurizio, che Claude legge con il connettore
   Drive già collegato. Serve un service account o OAuth sul server (nuova credenziale da gestire
   nel `.env`), ma il file resta privato.

## Come implementarlo (bozza)
- Nuovo comando `agent.cli snapshot` (o integrato alla fine di `agent.cli check`, che gira già
  ogni 15 min con `cgslim-agent-check.timer`).
- **Riusare i dati già letti dal check** (`db.devices(conn, slim=True)`, avvisi in
  `state/alerts.json`): Supabase free conta il traffico in uscita (5 GB/mese), quindi non fare
  query in più se non servono. Le transazioni recenti: query leggera solo sulle ultime ore.
- Scrittura atomica del file, poi push (GitHub) o upload (Drive). Se il push fallisce, non deve
  far fallire il check né mandare avvisi Telegram a raffica: log e basta.
- Escludere le macchine `7788…` / `7777…` come nel resto dell'agente.
- Ricordare: il codice si modifica sul Mac, commit e push; il server lo prende da solo con
  `cgslim-agent-update.timer` (prova `agent.cli status`, rollback se fallisce).

## Domande aperte per domani
- GitHub o Drive? (e: repo pubblico va bene per questi dati?)
- Ogni 15 min va bene o meglio ogni 5 nelle ore di apertura (10-20)?
- Serve anche una versione JSON per eventuali usi futuri (dashboard, widget sul telefono)?
