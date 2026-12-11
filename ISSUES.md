# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 11/12/2026 10:02. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 37109, 24350 e 21784 senza carte approvate; 24350 'refused' per il terzo giorno; POS non raggiungibile sulla nuova 21786

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-11
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416, 21786
- **Prove:** 10-11/12, orari locali.
37109 (SLIM-200):
- 34 transazioni tra le 10:27 e le 22:00, 32 cash approvate;
- 2 carte 'nessuna carta' (13:58, 21:27), 0 approvate (ultima il 10/11);
- POS DISCONNECTED con timeout di get_advanced_config;
- avvisi pos_error alle 23:32 e dalle 08:32 alle 09:02.
24350 (4.21.01):
- 8 transazioni: 5 cash approvate, 3 carte (2 annullate, 1 'nessuna carta' alle 15:22), 0 approvate;
- 'Connection refused';
- down_s 39467 con uptime 2889 (accesa alle 09:12): il conteggio parte da circa le 22:50 di ieri, cioe' dall'ultimo report. Terzo giorno uguale.
37008 (lab): refused, down_s 178241 (~49 h); 9 vendite cash.
21786 (nuova, SLIM-200):
- POS DISCONNECTED con timeout di get_advanced_config;
- avviso 'Broken pipe' tra le 09:17 e le 09:32.
L'avviso 'POS in errore su 4 macchine' riguarda 37109, 24350, 37008 e 21786.
20451: offline dal 03/12. Il Pi CG-BFE33BEC, che il 09/12 mostrava il suo terminale 54559242, ora e' la 34602 con terminale proprio 54111428.
Codice 90: nessuno senza nota nelle 24 h. La nota 'POS riattivato dopo codice 90' compare:
- su SLIM-200: 16234 (16:52), 37115 (12:29), 37114 (20:53), 37113 (12:00, poi 'nessuna carta');
- su SLIM-210: 34602 (11:29).
- **Ipotesi:** 24350, 37008 e 20451: il terminale rifiuta il TCP (POS spento o sessione bloccata), il Pi non c'entra.
down_s e' contato dall'ultima disconnessione prima dello spegnimento e conservato tra i riavvii: confermato per il terzo giorno.
37109 e 21786: il POS accetta la connessione ma non risponde alla lettura iniziale. La SLIM-200 offre la carta lo stesso.
La SLIM-200 di mod5 sembra contenere gia' la riattivazione dopo codice 90. Non confermato.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350, controllare IP e porta ECR.
Udine: spegnere e riaccendere il POS della 37109.
21786: controllare cavo, IP e porta ECR del POS alla messa in servizio.
Lab: POS della 37008.
Maurizio:
- merge di 208+ su mod5;
- nascondere la carta quando il POS e' in errore;
- down_s: azzerarlo al boot o documentarlo;
- confermare quale versione introduce la nota 'riattivato dopo codice 90' (compare su SLIM-200).
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): 32996 e 25158 anche stamattina, recuperate; 37116 pulita da 9 giorni

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-11
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** 11/12:
- 32996 (BG03ER1N): alle 09:04 serial_missing not_enumerated ed eccezione ttyUSB0 (uptime 113); reboot alle 09:08 (uptime 50), serial_recovery alle 09:09;
- 25158 (BG03ES5F): alle 09:22 serial_missing ed eccezione (uptime 113); reboot alle 09:26 (uptime 55), serial_recovery alle 09:27.
Nella diagnosi USB c'e' solo il touch ILITEK su 1-1.2, il FTDI non c'e'.
Nessun recovery_exhausted.
Vendite del 10/12: 25158 3 su 4; la 32996 nessuna transazione, pur essendo accesa fino alle 22:58.
37116 (BG03ER0O): accesa alle 08:53 senza errori, nono giorno pulito.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Si presenta alla prima accensione del mattino. Non confermato.
Le zero vendite della 32996 ieri non sono spiegate dai dati: forse traffico.
- **Proposta:** Campo Parma: cavo AL05 su 32996 e 25158; controllare che la 32996 venda.
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio):
- riavvio anticipato;
- uhubctl;
- TX della GMI in high-Z;
- a recupero esaurito, avviso critico e reset della GMI.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione: 37119 offline da 45 h; 24349 12 episodi ieri; 29597 0x50000 per il terzo giorno

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-11
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356, 77700011
- **Prove:** Orari locali.
37119: offline dal 09/12 alle 12:55 (2705 min), dopo 9 riavvii. Ultimo dato 0x50005, fe 4252. Ieri il tecnico era a Udine (menu su 37111 e 37112 dalle 15:18 alle 15:49), ma la 37119 non e' tornata.
24349, 12 episodi di sottotensione ADESSO il 10/12:
- 11:02, 13:02, 13:47-15:47, 16:17;
- 17:02, 18:17-18:32, 19:02-19:32, 20:02;
- 20:32-20:47, 21:17, 21:47-22:02, 22:32.
Ultimo dato 0x50000.
29597: 0x50000 dopo l'accensione delle 06:53 (uptime 11096), terzo giorno.
37111: 0x50000 con uptime 752453 (~8,7 giorni).
25356 e 24350: 0x0.
Offline: 20451 (0x50000), 24254 (0x50005), 77700011 (lab, 0x50000, dal 10/12 alle 11:57).
- **Ipotesi:** 37119: alimentazione del Pi che non regge piu', fino a non restare accesa.
24349: alimentatore debole.
29597: sottotensione all'avvio, ripetuta ogni mattina. Non confermato.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 37119 (Udine), subito;
2. 24349 (Parma);
3. 24254 (Aprilia);
4. 29597 (Aprilia);
5. da tenere d'occhio: 37111;
6. lab: 24338, 20451, 77700011.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): sedicesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-11
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 23013 min.
Aprilia accese oggi:
- 24866 alle 05:42;
- 29598 alle 06:46;
- 29597 alle 06:53;
- 26087 alle 07:30.
Vendite del 10/12:
- 26087: 8 su 8;
- 29597: 4 su 4;
- 29598: 3 su 3;
- 24866: 2 su 2.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-018"></a>

### CG-018 · 371xx/Udine: 37119 offline da 45 h nonostante il tecnico sul posto ieri; 37113 accesa alle 04:48 per la decima mattina; 37109 vende solo cash

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-09 → 2026-12-11
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** Intervento a Udine il 10/12:
- menu tecnico sulla 37111 dalle 15:18 alle 15:27;
- menu tecnico sulla 37112 dalle 15:38 alle 15:49, con due riavvii della GMI (avvio_gmi alle 15:47 e alle 15:49);
- blocchi gmi_hostlink sulla 37115 alle 15:10 e alle 15:14, sulla 36805 alle 16:10.
37119: ancora offline dal 09/12 alle 12:55.
37113: reboot alle 04:50 (uptime 143, accesa verso le 04:48), decima mattina; a buchi di rete.
37109: accesa alle 08:18, 32 vendite cash su 34, centro null.
Udine accese oggi:
- 37115 alle 08:06;
- 37109 alle 08:18;
- 37112 alle 08:33;
- 37114 alle 08:48;
- 36804 alle 08:52;
- 37116 alle 08:53;
- 36805 alle 09:03.
37111 non spenta (uptime ~8,7 giorni).
Vendite del 10/12:
- 37109: 32 su 34;
- 37112: 16 su 16;
- 37113: 8 su 12;
- 36805: 8 su 9;
- 36804: 6 su 6;
- 37115: 5 su 5;
- 37114: 3 su 3;
- 37111: 2 su 2;
- 37116: 1 su 1.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 33326 e 23718 dal 18/11.
- **Ipotesi:** 37119: alimentazione del Pi insufficiente, non sistemata durante l'intervento di ieri. 37113: qualcosa la riaccende verso le 04:50. Non confermato.
- **Proposta:** Udine:
- 37119: alimentatore e cavo, chiedere al tecnico perche' non e' stata toccata;
- 37113: timer, router e SIM;
- 37109: POS, e dire dove si trova.
Dashboard: centro alla 37109.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati (repo_healed)

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 offline dalle 19:46, tornata alle 09:59; 37113 a buchi tutto il giorno

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-11
- **Macchine:** 21784, 37113, 24349, 29597, 29598, 25355, 21786
- **Prove:** 21784:
- 10/12: reboot alle 10:56 (uptime 4364);
- update_failed: DNS alle 10:56 e alle 17:32, porta 443 alle 12:30, 13:52, 14:23, 15:54 (2) e 19:46, tutti rientrati;
- ultimi report prima dei buchi alle 10:56, 12:49, 14:34, 15:54, 17:32, 18:19 e 19:46;
- oggi reboot alle 09:59 (uptime 355), con un altro DNS fallito alle 09:59.
37113:
- ultimi report prima dei buchi alle 11:33, 13:39, 15:47, 21:41, 05:21 e 07:21;
- update_failed alle 11:10, 20:53, 21:41, 07:21 e 09:30, rientrati;
- RSSI -59.
21786: DNS fallito al primo avvio alle 08:33, rientrato.
- **Ipotesi:** Connettivita' LTE instabile (SIM, router o antenna) su 21784 e 37113. Non confermato.
- **Proposta:** Campo Tiburtino: SIM, antenna e router della 21784.
Udine: router e SIM della 37113.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): non ancora accesa alle 10:00 (timer verso le 10:25), 12 episodi di sottotensione ieri

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-11
- **Macchine:** 24349
- **Prove:** 10/12:
- reboot alle 10:25 (uptime 137), ottavo giorno alla stessa ora;
- avvio_app con pi_tx_gap 21,4 s, sblocco in 10 s;
- 4 vendite su 4 tra le 11:45 e le 17:46 (2 carte, 2 cash);
- 12 episodi di sottotensione ADESSO tra le 11:02 e le 22:32;
- ultimo report alle 23:00.
Oggi alle 10:00 offline da 659 min; le altre Parma accese tra le 08:26 (25157) e le 09:26 (25158).
Ultimo stato: mod 2, schermata 71, tramogge 1,0,0, 0x50000.
- **Ipotesi:** Timer impostato verso le 10:23, piu' alimentatore del Pi debole (CG-005). Non confermato.
- **Proposta:** Campo Parma:
1. orario del timer;
2. alimentatore e cavo del Pi;
3. tramoggia 2 e mod 2.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: ancora codice 20 (2 ieri alle 17:49), nessuna carta approvata dal 20/11

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-10
- **Macchine:** 21784
- **Prove:** 10/12: 7 transazioni tra le 14:11 e le 17:49:
- 5 cash approvate;
- 2 carte con errore 'POS non configurato (codice 20)' alle 17:49.
card_activity: ko 2, ok 0.
Ultima carta approvata il 20/11 (esito recuperato con H).
POS IDLE connesso, terminale 58127169, TID 75501208, ancora senza elenco acquirer. Lo stesso terminale e' visto anche come MDB (indirizzo 10, init true).
Oggi riaccesa alle 09:59 dopo una notte offline (CG-020).
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer: manca la lista acquirer, presente sulle altre. Non confermato.
- **Proposta:** Hardware/POS: verificare configurazione e acquirer del terminale 58127169 e fare una carta di prova sul posto.
Maurizio: nascondere la carta dopo un codice 20.
- **Gia' noto:** POS: altri errori

<a id="cg-041"></a>

### CG-041 · 25355 (Tiburtino, fw 4.20.93): transazione card_mdb del 04/12 su macchina solo POS, da verificare; cinque giorni puliti

- **Area:** pos · **Gravita':** high · **Visto:** 2026-12-04 → 2026-12-04
- **Macchine:** 25355
- **Prove:** 04/12: 6 transazioni, tutte approvate (cash 3, card_p95 2, card_mdb 1). MOD12, chl_mode 4, MDB agli indirizzi 10 e 60 init=false.
Nessuna card_mdb nei giorni dopo:
- 05/12: 15 transazioni;
- 06/12: 12;
- 07/12: 2;
- 08/12: 4;
- 09/12: 3, tutte cash approvate.
Mancano ancora importi ed extra.source della riga del 04/12.
Nessun money_mismatch in flotta.
- **Ipotesi:** Possibile ripetizione del caso 33089. Episodio isolato finora. Non confermato finche' non si legge la riga.
- **Proposta:** Maurizio:
- leggere la riga card_mdb del 04/12 (extra.source, pagato, consegnato);
- se source = gmi, quantificare il danno e portare 4.20.101+/SLIM-212+ su mod5.
Campo Tiburtino: contatori e SPARK della 25355.
- **Gia' noto:** Credito sbagliato dalla GMI: money_mismatch (riga card_mdb con source gmi su chl_mode 3/4)

<a id="cg-006"></a>

### CG-006 · TID di prova: 37113 ora con TID proprio; 97942484 sulla nuova 20451 e sulle macchine offline

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-10-30 → 2026-12-04
- **Macchine:** 20451, 23718, 37108, 37110, 37117, 37118, 24338, 28418
- **Prove:** 37113: TID 92819789, letto stamattina verso le 05:00.
20451 (nuova, preparata il 03/12): TID 97942484, con 2 carte approvate alle 11:40-11:45.
Ancora 97942484 nell'ultimo dato: 23718, 37108, 37110, 37117 e 37118 (offline).
Banco: 24338 97942485, 28418 97942488.
- **Ipotesi:** Le macchine nuove escono con il terminale di prova non riconfigurato.
- **Proposta:** Hardware/POS: TID propri per 20451, 37108, 37110, 37117 e 37118 prima che vadano in campo.
- **Gia' noto:** POS: altri errori (errore 48, TID duplicato su 24338)

<a id="cg-014"></a>

### CG-014 · Tramogge: 36842 sulla 72 (tramoggia monete a 0); 33957 riempita e ok; 33180 in mod 2 con un altro riavvio a meta' giornata

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-11
- **Macchine:** 24349, 24338, 37008, 33180, 20451, 36842
- **Prove:** 36842 (fw 4.21.01): ora schermata 72, tramogge 0,1,0; ieri 3 vendite approvate. Gia' vista a 0,1,0 il 16/11 (CG-023).
33957: il 10/12 avvio_gmi alle 15:24, menu tecnico alle 15:26 con hopper_fund 'riempito' sulla tramoggia 1. Ora tramogge 1,1,0, 13 vendite su 13: risolta.
33180:
- reboot alle 15:45 (uptime 67), secondo giorno con un riavvio a meta' giornata (ieri alle 17:32);
- 9 vendite cash;
- ora mod 2, schermata 40, tramogge 1,0,0, chl_mode 0; accesa alle 08:06.
24349: mod 2, schermata 71, tramogge 1,0,0.
Lab: 37008 e 24338 sulla 71 con 1,0,0.
- **Ipotesi:** 36842: la tramoggia monete non e' disponibile (vuota, inceppata o con monete non pagate). Con fw >= 4.20.100 non e' il difetto breve. 33180: lavori sul posto. Non confermato.
- **Proposta:** Campo Parma: tramoggia monete della 36842 (se la 72 dura); tramoggia 2 e mod 2 della 24349.
Campo Tiburtino: 33180, confermare mod 2 e stato delle tramogge 2 e 3; chiedere cosa e' stato fatto alle 15:45.
Lab: tramogge di 37008 e 24338.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: ore ancora in crescita su 37111 (283), 37008 (193), 24338 (178), 28418 (148)

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-11
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597, 37119
- **Prove:** Oggi, tra parentesi ieri:
- 37111: ore 283 (228); lato Pi brk 117 e frame 43, invariati;
- 37008: ore 193 (155), fe 0; lato Pi brk 5, nuovo;
- 24338: ore 178 (132);
- 28418: fe 71 (54), ne 66 (60), ore 148 (126);
- 37141: ore 33 (22);
- 29598: ne 197 a uptime 11022 (ieri 234 a 11014): si azzera a ogni accensione e risale a ~200 in 3 ore;
- 37119: fe 4252 nell'ultimo dato del 09/12 alle 12:55, ancora offline.
- **Ipotesi:** Gli ore crescono di ~40-55 al giorno sulle macchine accese 24 h: causa nel carico o nell'interrupt UART lato GMI. Sulla 28418 e sulla 29598 la linea e' disturbata. Non confermato.
- **Proposta:** Maurizio:
- origine degli ore lato GMI;
- contatori come delta giornaliero;
- brk/frame del Pi su 37111 e 37008.
Lab: cavo e test 8.4 della 28418.
Campo: test 8.4 su 29598 e, dopo il cambio di alimentatore, sulla 37119.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-024"></a>

### CG-024 · 33326 (lab): dopo il cambio SD/GMI del 18/11 in loop RDY con NCG 4.09, offline dalle 10:50

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-16 → 2026-11-18
- **Macchine:** 33326
- **Prove:** 18/11:
- 10:44: reboot (uptime 38), version_change 205->192, gmi_mute NCG4.09 no_bootloader;
- 10:45: fw da 4.20.31 a 4.09, device_key_mismatch;
- 10:49: version_change 192->200, app_down e 'RILEVATO LOOP BOOTLOADER (RDY)' (YRDYRDY...);
- da allora nessun report (alle 10:50).
L'avviso gmi_blocked (errore 98) si e' chiuso alle 10:47.
Ora: branch mod5 (era beta), fw riportato 4.09, schermata 88.
La 24338 ha fatto lo stesso giro alle 11:13 (205->192, fw 4.09), ma alle 11:30 e' tornata a 205 / 4.20.98.
- **Ipotesi:** In laboratorio stanno usando la SD golden e/o un'altra GMI. Sulla 33326 il flash e' rimasto a meta' (RDY), come il 16/11 al blocco 13824. Non confermato.
- **Proposta:** Laboratorio: dire cosa e' stato montato sulla 33326.
ST-Link (9.5) con bootloader V2 e 4.20.93/98, poi riaccenderla.
Maurizio: loggare l'indirizzo del blocco fallito.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-039"></a>

### CG-039 · 37113 (Udine): 'Broken pipe' durante un pagamento carta, esito H scartato perche' l'importo era diverso

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-12-03 → 2026-12-03
- **Macchine:** 37113
- **Prove:** 03/12 alle 10:27, carta da 100 cent: '[Errno 32] Broken pipe; esito H scartato: importo 200 diverso da 100', outcome error.
Nello stesso momento gmi_hostlink locked alle 10:26 e unlocked alle 10:27 (SLIM-4.20.200, senza causa).
POS allora appena rientrato; dopo, carte approvate (2 ok nelle 24 h). Terminale 58793281.
- **Ipotesi:** Il collegamento col POS e' caduto a meta' pagamento. Il recupero esito (H) ha restituito la transazione precedente da 200 e il Pi l'ha giustamente scartata. Non si sa se il pagamento da 1 euro sia stato addebitato al cliente senza credito. Il blocco della GMI nello stesso minuto fa pensare che il main loop si sia fermato. Non confermato.
- **Proposta:** Udine/POS: controllare nel giornale del terminale 58793281 se alle 10:27 c'e' un addebito da 1 euro, e in caso rimborsarlo.
Maurizio: verificare come la 208+ gestisce H con importo diverso (avviso tipo money_mismatch) e se pos-engine su 200 blocca il main loop.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208)

<a id="cg-045"></a>

### CG-045 · Cinecittadue Roma: tre macchine in vendita (34600, 34601, 34602); payout_error sulla 34602 in messa in servizio

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-09 → 2026-12-11
- **Macchine:** 34600, 34601, 34602
- **Prove:** 34602 (ex CG-BFE33BEC), il 10/12:
- alle 11:09 reboot e gmi_mute NCG4.09 no_bootloader;
- alle 11:10 ST-Link 4.20.100 riuscito; alle 11:11 fw_change 4.09->4.20.100;
- alle 11:28 payout_error (dovute 5, pagate 4, non pagate 1), poi lock/unlock della GMI alle 11:29 e menu tecnico alle 11:30-11:31;
- 3 vendite tra le 11:27 e le 11:29 (2 cash, 1 carta con 'POS riattivato dopo codice 90');
- tech_menu_close con dur_s 70723, durata non realistica.
Oggi 34602 accesa alle 08:41.
34600:
- reboot il 10/12 alle 11:38 (uptime 60), 4 cash e 1 carta rifiutata dalla banca (codice 04);
- oggi accesa alle 07:19;
- menu tecnico aperto alle 09:55, schermata 56.
34601: 7 cash il 10/12; oggi reboot alle 07:12 e alle 07:36 (uptime 126 entrambi).
Tutte e tre: SLIM-4.20.210, fw 4.20.100, mod5, chl_mode 4. Il SELF2000 compare anche come MDB init true all'indirizzo 10.
- **Ipotesi:** Installazione riuscita, con lavori ancora in corso: tecnico sul posto stamattina. La payout_error della 34602 viene dalla prova di erogazione con la tramoggia appena montata. Non confermato.
- **Proposta:** Campo Roma:
- tramoggia della 34602 (moneta non pagata del 10/12);
- chiedere il motivo del doppio avvio della 34601 stamattina.
Confermare se il doppio collegamento MDB+P95 e' voluto e tenere d'occhio righe card_mdb (CG-041).
Maurizio: calcolare dur_s del menu solo con l'orologio sincronizzato.
- **Gia' noto:** GMI 'muta' / NCG senza bootloader (menu 9.5 ST-Link); Profilo display auto / golden SD

<a id="cg-046"></a>

### CG-046 · Nuova 21786 (CG-E2BD233A): messa in servizio stamattina, GMI riprogrammata con ST-Link, POS non raggiungibile, senza centro

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-11 → 2026-12-11
- **Macchine:** 21786
- **Prove:** 11/12, alle 08:33:
- first_seen hostname CG-E2BD233A;
- gmi_mute (reason 'mute', 5 tentativi di contatto, fw null);
- ST-Link 4.20.92 riuscito (V2J29S7, 3,21 V, lettura 2,8 KiB/s), gmi_back;
- mode_change 255->5.
Alle 08:37 version_change 192->200; alle 08:40 fw 4.20.92->4.20.93. Reboot alle 09:05 (uptime 145).
4 vendite cash tra le 08:33 e le 08:42.
Ora: mod 4, schermata 20, tramogge 1,0,1, chl_mode 4.
POS DISCONNECTED, timeout di get_advanced_config, avviso 'Broken pipe' dalle 09:17 alle 09:32. Nessun dato del terminale (TID, seriale).
Centro null, branch mod5, adattatore A904RSJO.
- **Ipotesi:** Macchina in messa in servizio. POS non ancora collegato o configurato (IP/porta). La mod 4 riportata, diversa dalla 5 del mode_change, e' da capire. Non confermato.
- **Proposta:** Installatori: dire dove si trova la 21786, collegare e configurare il POS (IP e porta ECR), fare una carta di prova.
Dashboard: centro.
Maurizio: perche' mod 4 dopo il mode_change a 5.
- **Gia' noto:** GMI 'muta' / errore 97; POS: collegamento col terminale (CG-003)

<a id="cg-011"></a>

### CG-011 · Dashboard: CG-BFE33BEC era la 34602 (Cinecittadue); nuova 21786 senza centro; restano 11 macchine senza centro

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-11
- **Macchine:** 24338, 28418, 33326, 37008, 77700011, 37108, 37109, 37110, 37117, 37118, 20451, 21786
- **Prove:** Device bfe33bec, il Pi senza MHD del 09/12: dal 10/12 e' la 34602.
- Centro C.C. CINECITTADUE ROMA, terminale 54111428, TID 75675732.
- ST-Link alle 11:10.
21786 (CG-E2BD233A): first_seen 11/12 alle 08:33, centro null.
Il Pi senza MHD dell'11/11 resta offline.
Centro null anche su 24338, 28418, 33326, 37008, 77700011, 37108, 37109, 37110, 37117, 37118 e 20451.
Il device 79748d9f (SACOA) del 09/12 non compare tra le macchine.
- **Ipotesi:** CG-BFE33BEC e' stata preparata in lab con il POS della 20451, poi installata a Roma come 34602 con il suo POS.
- **Proposta:** Dashboard/Maurizio:
- centro a 37109 e 21786;
- marcare 'banco' le macchine di lab;
- ripulire 99999901 e il Pi senza MHD dell'11/11;
- dire a quale macchina corrisponde il device 79748d9f (SACOA).
- **Gia' noto:** Profilo display auto / golden SD

<a id="cg-037"></a>

### CG-037 · Tornello 37141: PI_IP non applicato, 'eth0 non gestita da NetworkManager'

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 37141
- **Prove:** 30/11 alle 13:28: pi_ip_failed, to 192.168.9.99, from null, error 'eth0 non gestita da NetworkManager'. Nello stesso minuto reboot e app_restart. SLIM-4.20.200.
- **Ipotesi:** Sull'immagine del tornello eth0 e' configurata fuori da NetworkManager (es. dhcpcd), quindi il cambio IP dalla dashboard non puo' funzionare. Non e' il caso 'indirizzo occupato' della scheda: non va segnalato al proprietario. Non confermato.
- **Proposta:** Maurizio: verificare la configurazione di rete dell'SD del tornello; gestire il caso nel Pi o mostrare l'errore chiaro in dashboard.
- **Gia' noto:** IP del Raspberry (PI_IP, SLIM-4.20.195)

<a id="cg-040"></a>

### CG-040 · Release piu' nuova del branch seguito: Parma 4.21.01 su mod12; 33957, 37111, 37112 (4.21.x) e 20451 (SLIM-210) su mod5

- **Area:** pi · **Gravita':** low · **Visto:** 2026-12-03 → 2026-12-07
- **Macchine:** 24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 36842, 33957, 20451, 37111, 37112
- **Prove:** 06/12: provisioning GIT_BRANCH applicato alle 10:11 e alle 10:20 (device 7a9fd21f = 37112). 37111 e 37112 sono passate da beta a mod5: commit f9b4cf3, app SLIM-4.21.02, fw 4.21.01.
Restano disallineate:
- Parma: mod12 acdd916 con app 4.21.01;
- 33957: mod5 con app 4.21.01;
- 20451: SLIM-210.
Nessun update_failed.
- **Ipotesi:** Il gitpuller non torna indietro di versione: le macchine restano sulla release piu' nuova finche' il branch non la supera. Non confermato che sia voluto.
- **Proposta:** Maurizio:
- confermare che e' voluto;
- merge di 4.21.x su mod12/mod5;
- in dashboard, segnalare app_version diversa dalla release del commit.

<a id="cg-042"></a>

### CG-042 · Tornello 37141 a Monza: 14 transazioni ieri, nessun gate_short_change, sempre acceso

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-07 → 2026-12-11
- **Macchine:** 37141
- **Prove:** 10/12: 14 transazioni tra le 11:20 e le 19:36, 13 approvate (10 cash, 4 card_p95), 1 'nessuna carta' alle 16:52.
Nessun gate_short_change.
Uptime 317586 (~88 h): nessuno spegnimento dal 07/12.
Tramogge 1,0,0, schermata 160; ore 33.
Branch mod5, SLIM-4.20.200, fw 4.20.93.
- **Ipotesi:** Il tornello resta alimentato 24 h. Il branch mod5 per un tornello resta da confermare.
- **Proposta:** Maurizio:
- confermare produzione e branch (mod5 o mod10);
- aggiornare la scheda di conoscenza sul tornello.
- **Gia' noto:** MOD10 Tornello (scivolo a pagamento)

## In osservazione

<a id="cg-019"></a>

### CG-019 · ST-Link: nessun 'unknown state'; 34602 e 21786 programmate al primo tentativo

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-10 → 2026-12-03
- **Macchine:** 58547455, 54124120, 1470000, 33089, 25254, 25355, 25356, 25357, 20451, 34600, 34601, 34602, 21786
- **Prove:** 12/11, Tiburtino, GMI NCG 4.09 senza bootloader:
- 33089: 5 fallimenti, riuscito alle 16:35;
- 25355: riuscito alle 17:35 dopo vari fallimenti;
- 25254: fallito, poi flash via seriale;
- 25357 e 25356: riusciti al secondo tentativo.
03/12, 20451 (NCG 4.05): riuscito al primo tentativo.
09/12: 34601 e 34600, riuscite al primo tentativo.
10/12 alle 11:10, 34602 (NCG4.09 no_bootloader): 4.20.100 al primo tentativo, ST-Link V2J37S7, 3,23 V, 89 KiB/s.
11/12 alle 08:33, 21786 (gmi_mute 'mute', 5 tentativi di contatto): 4.20.92 al primo tentativo con un altro ST-Link, V2J29S7, 3,21 V, lettura lenta 2,8 KiB/s.
- **Ipotesi:** Il fallimento dell'halt non dipende solo dalla NCG 4.09: forse da alcune GMI, dal cablaggio o dall'ST-Link usati a Tiburtino. La lettura lenta della V2J29S7 dipende forse dal firmware dell'ST-Link. Non confermato.
- **Proposta:** Maurizio: connect-under-reset (reset_config srst) e un secondo tentativo automatico dopo 'unknown state'.
Aggiornare l'ST-Link V2J29S7.
Chiudere se non ricapita nelle prossime installazioni.
- **Gia' noto:** GMI 'muta' / NCG senza bootloader (menu 9.5 ST-Link)

<a id="cg-036"></a>

### CG-036 · 28418: nessun flash fallito, ma linea ancora disturbata (fe 71, ne 66)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-11
- **Macchine:** 28418
- **Prove:** fe 71, ne 66, ore 148 (ieri 54, 60 e 126), uptime 679038.
Sulla 37008, stesso fw 4.21.03, fe 0 e ne 0.
Nessun gmi_flash_attempt_failed.
Test 8.4 KO del 24/11.
- **Ipotesi:** Linea della 28418 disturbata; i flash per ora reggono. Non confermato.
- **Proposta:** Lab: cambiare il cavo, fare il test 8.4 e annotare il colore della GMI.
Chiudere quando fe e ne restano bassi dopo un flash.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-044"></a>

### CG-044 · Parma: nessun riavvio di gruppo il 10/12 per 28416, 28417 e 32996

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-09
- **Macchine:** 28416, 28417, 32996
- **Prove:** 10/12: nessun riavvio in giornata a Parma.
Oggi accensioni normali:
- 28417 alle 08:33;
- 28416 alle 08:46;
- 32996 alle 09:04, con serial_missing (CG-004).
Vendite del 10/12:
- 28417: 3 su 3, tra le 11:14 e le 11:39;
- 28416: 1 su 1, alle 16:02;
- 32996: nessuna transazione.
Riavvii di gruppo precedenti: 30/11, 05/12 e 09/12 (alle 12:32 e alle 12:44).
- **Ipotesi:** Le tre macchine sono sulla stessa linea o presa, staccata durante lavori o interventi. Non confermato.
- **Proposta:** Campo Parma: chiedere cosa e' successo il 09/12 dalle 12:30 alle 12:45 e se le tre condividono la presa.
Verificare le vendite basse di 28416 e 32996.
Chiudere se non si ripete entro il 13/12.

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: blocchi senza riavvio su 37115 e 36805 durante l'intervento a Udine; avvio_gmi solo durante gli interventi; 37109 pulita

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-12 → 2026-12-11
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119, 33089, 33180, 24349, 37109, 33957, 34602, 34600, 36842
- **Prove:** 10-11/12.
Blocchi senza riavvio:
- SLIM-200, senza causa: 37115 dalle 15:10 alle 15:11 e dalle 15:14 alle 15:15, 36805 dalle 16:10 alle 16:11;
- 34602 (SLIM-210) alle 11:29, subito dopo la payout_error delle 11:28;
- 34600 dalle 09:58 alle 09:59, con il menu tecnico aperto alle 09:55.
avvio_gmi:
- 33957 alle 15:24, prima del riempimento della tramoggia alle 15:26, sblocco in 13 s;
- 37112 alle 15:47 e alle 15:49, durante il menu tecnico, sblocco in 11-13 s.
37109: solo il blocco all'accensione delle 08:18, nessuno a meta' giornata.
pi_tx_gap > 20 s all'avvio con app_uptime 37: 24349 21,4 s (10:25) e 36842 21,1 s (09:09). Sulle altre: 5,0 s con app_uptime 17-23.
Nessun 'linea' ne' 'pi_fermo'.
- **Ipotesi:** La protezione funziona. Gli avvio_gmi coincidono con interventi del tecnico (GMI spenta o riavviata). I blocchi di 37115 e 36805 sono probabilmente lo stesso intervento a Udine. Non confermato: la 200 non da' la causa.
24349 e 36842 partono piu' lente: sono le due con l'app che scrive alla GMI dopo 21 s.
- **Proposta:** Osservazione fino al 12/12.
Maurizio:
- la 208+/211 su mod5 darebbe la causa;
- capire perche' 24349 e 36842 hanno l'app lenta all'avvio (pi_tx_gap > 20 s).
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

## Risolti

<a id="cg-002"></a>

### CG-002 · 36842 offline dal 31/10 20:21: tornata online il 03/11 alle 12:21

- **Area:** campo · **Gravita':** high · **Visto:** 2026-10-31 → 2026-11-03
- **Macchine:** 36842
- **Prove:** 03/11:
- Reboot alle 12:21 (uptime 67) e alle 12:32.
- Aggiornata a SLIM-4.20.176 (12:32) e fw 4.20.84 (12:36).
- 1 vendita cash alle 16:53.
Notte e mattina:
- Spenta normalmente la notte (ultimo report 04/11 00:09).
- Riaccesa alle 09:10 di oggi.
Ora: POS IDLE connesso, GMI fe=3 (era 138). Resta throttled 0x50005, con sottotensione ADESSO dalle 09:32.
- **Ipotesi:** Probabilmente un intervento sul posto il 03/11 verso mezzogiorno: il reboot con uptime 67 e' fuori dall'orario del timer. La causa dello stop del 31/10 non e' nota.
- **Proposta:** Nessuna azione su questa voce. Alimentatore in CG-005, TID in CG-006. Se possibile, recuperare dal tecnico cosa ha trovato.

<a id="cg-001"></a>

### CG-001 · Aggiornamento firmware GMI: rollout beta 4.20.94-4.20.98 pulito, voce chiusa

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-10-30 → 2026-11-10
- **Macchine:** 26087, 33326, 24338, 28418, 23718
- **Prove:** 13/11, rollout beta in tre passi, nessun gmi_flash_failed:
- 203 + fw 4.20.96 tra le 11:19 e le 12:04;
- 204 + 4.20.97 tra le 13:15 e le 14:10;
- 205 + 4.20.98 tra le 15:29 e le 16:16.
Macchine: 33326, 28418, 23718 e 24338 (11223344 fino a 204/4.20.97).
RDY loggato durante i flash, ogni volta seguito dal fw_change entro 2-5 minuti:
- 33326 alle 11:25 e alle 15:32;
- 28418 alle 11:31 e alle 15:41;
- 23718 alle 11:46 e alle 13:29.
33326: app_down alle 15:32, fw 4.20.98 alle 15:46, avviso chiuso alle 16:17.
- **Ipotesi:** La corruzione del 10/11 sulla 26087 era un disturbo occasionale. I RDY sono la fase normale del flash.
- **Proposta:** Chiusa. Non segnalare il RDY durante un flash pianificato. Riaprire se compare un gmi_flash_failed.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-007"></a>

### CG-007 · 36842 e 32996 di nuovo in vendita

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-01 → 2026-11-12
- **Macchine:** 36842, 32996
- **Prove:** 36842:
- ora tramogge 1,1,0, schermata 70;
- 12/11: 17 transazioni, 9 approvate (5 cash, carte approvate);
- riavvii fuori orario alle 11:41 (uptime 135) e alle 12:35 (uptime 66), probabile intervento.
32996: 6 transazioni, 5 approvate (12/11 16:40-19:08).
La 23718 passa in CG-014.
- **Ipotesi:** Intervento sul posto il 12/11 verso mezzogiorno (tramoggia e parametri POS).
- **Proposta:** Chiusa. Se possibile, farsi dire dal tecnico cosa ha sistemato sulla 36842.

<a id="cg-008"></a>

### CG-008 · Branch riportato 'parma' ma servizio gitpuller@beta su 3 macchine Aprilia

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-01 → 2026-11-01
- **Macchine:** 26087, 29597, 29598
- **Prove:** Il 02/11 dalle 16:35 e' stato applicato il provisioning GIT_BRANCH. Oggi 26087, 29597 e 29598 riportano branch 'beta', servizio gitpuller@beta, git_commit ea89cae e SLIM-4.20.179. Il branch riportato e il servizio coincidono.
- **Ipotesi:** Disallineamento sistemato dal provisioning del branch.
- **Proposta:** Nessuna azione.

<a id="cg-010"></a>

### CG-010 · 37008: stabile dal 05/11, resta accesa la notte; throttled 0x80000

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-03 → 2026-11-05
- **Macchine:** 37008
- **Prove:** Uptime 371178 s (~103 h): nessun reboot dal 05/11 circa alle 02:50.
27 vendite cash tra l'08/11 11:10 e le 20:43.
Throttled ancora 0x80000 (limite termico soft dal boot, nessuna sottotensione), CPU a 50,5 °C.
Centro ancora null.
- **Ipotesi:** Riavvio isolato, non ripetuto. La macchina e' alimentata 24 h. Il bit termico e' probabilmente dovuto al funzionamento continuo.
- **Proposta:** Chiusa.
Resta da chiedere dove si trova (CG-011) e da controllare la ventilazione se la temperatura sale.
POS in CG-003, contatori seriali in CG-016.

<a id="cg-012"></a>

### CG-012 · Codice 31: nessun caso dal 27/11, voce chiusa

- **Area:** pos · **Gravita':** low · **Visto:** 2026-11-04 → 2026-11-27
- **Macchine:** 24254, 28418, 33957, 24866, 29597, 23718, 58888999, 33089, 25356, 24349
- **Prove:** 28, 29 e 30/11: nessun codice 31 in flotta.
Ieri solo rifiuti della banca:
- codice 04 sulla 33957 (15:55);
- codice 37 su 28418 (15:54) e 24338 (16:00), macchine di banco con TID di prova, seguiti da carte approvate.
- **Ipotesi:** Il caso del 27/11 era un rifiuto della banca isolato.
- **Proposta:** Chiusa. Riaprire se il codice 31 ricompare.
- **Gia' noto:** POS: altri errori

<a id="cg-013"></a>

### CG-013 · Beta Aprilia e 37008 passate a mod12: ora allineate a 187

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-05 → 2026-11-05
- **Macchine:** 26087, 29597, 29598, 37008
- **Prove:** Il 05/11 version_change 185->187:
- 37008 alle 16:01;
- 26087 alle 17:30;
- 29598 alle 17:45;
- 29597 alle 17:53.
Ora tutte le 15 mod12 hanno commit 23eb98c, SLIM-4.20.187 e fw 4.20.90.
- **Ipotesi:** Il merge di 187 su mod12 ha riallineato repo e release.
- **Proposta:** Nessuna azione. Resta utile un avviso dashboard per app_version incoerente col commit.

<a id="cg-015"></a>

### CG-015 · 33957 (Carpi): stabile, 27 vendite su 31, voce chiusa

- **Area:** hardware · **Gravita':** low · **Visto:** 2026-11-05 → 2026-11-16
- **Macchine:** 33957
- **Prove:** 20/11: 31 transazioni tra le 10:01 e le 19:55, 27 approvate (8 carte), 4 annullate.
Nessun evento seriale; fe 3, ore 1.
Oggi riaccensione normale alle 09:00 (uptime 125), POS IDLE.
- **Ipotesi:** Lo spegnimento del 19/11 era esterno.
- **Proposta:** Chiusa. Resta consigliato il test linea 8.4: l'ultimo, del 05/11, era DISTURBATA.
- **Gia' noto:** Seriale assente al mattino; aggiornamento firmware GMI (linea disturbata)

<a id="cg-017"></a>

### CG-017 · 33957 (Carpi): vendite e carte riprese

- **Area:** hardware · **Gravita':** low · **Visto:** 2026-11-07 → 2026-11-09
- **Macchine:** 33957
- **Prove:** 11/11: 10 transazioni tra le 11:19 e le 20:17, 8 approvate (4 carte). Unici errori: 2 codice 90 alle 12:42 (in CG-012).
Aggiornata a 199 e fw 4.20.93 senza problemi. Oggi reboot alle 09:00, POS IDLE.
- **Ipotesi:** Il calo di vendite era legato al traffico del sito o ai problemi POS gia' rientrati.
- **Proposta:** Chiusa. Linea DISTURBATA in CG-015.

<a id="cg-021"></a>

### CG-021 · Installazione Tiburtino Guidonia: tutte e 7 in vendita, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-12 → 2026-11-14
- **Macchine:** 33089, 25254, 25355, 25356, 25357, 33090, 33180
- **Prove:** Oggi tutte online (SLIM-4.20.200, fw 4.20.93), riaccese tra le 06:51 (25356) e le 08:54 (33090).
Vendite 24 h, tutte approvate:
- 33090: 22;
- 33180: 18;
- 25254: 9;
- 33089: 9;
- 25356: 9 (6 con carta);
- 25355: 6;
- 25357: 5.
25254: 'Connessione persa get_advanced_config' alle 07:47, rientrato alle 08:02.
- **Ipotesi:** Installazione assestata. Le poche vendite dei giorni scorsi su 25356 e 25357 erano dovute al traffico.
- **Proposta:** Chiusa. Resta consigliato il test linea 8.4. Tramogge della 33180 in CG-014.
- **Gia' noto:** Profilo display auto / golden SD; GMI 'muta' / NCG senza bootloader

<a id="cg-023"></a>

### CG-023 · 36842 (Parma): niente piu' riavvii a meta' giornata, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-12 → 2026-11-13
- **Macchine:** 36842
- **Prove:** 14 e 15/11 senza riavvii in giornata. Oggi solo la riaccensione normale alle 09:09 (uptime 135).
15/11: 36 transazioni, 32 approvate (8 con carta), 4 annullate. Throttled 0x0.
Ora tramogge 0,1,0 e schermata 72 (ieri 1,1,0): da tenere d'occhio.
- **Ipotesi:** I riavvii del 12 e del 13/11 erano interventi o interruzioni di corrente.
- **Proposta:** Chiusa. Se la tramoggia 1 resta a 0 nei prossimi giorni, far controllare dal campo.

<a id="cg-025"></a>

### CG-025 · Tornello di banco 37141 (ex 99999901): rinumerazione assestata, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-16 → 2026-11-30
- **Macchine:** 99999901, 37141
- **Prove:** 30/11: 19 transazioni, 17 approvate (12 cash, 7 carta), 2 annullate; nessun gate_short_change.
Reboot alle 10:23 (uptime 52) e alle 13:28.
POS IDLE, TID 75526881.
- **Ipotesi:** Rinumerazione riuscita; i riavvii sono lavoro di laboratorio.
- **Proposta:** Chiusa.
Errori seriali in CG-016, PI_IP in CG-037.
Dashboard: ripulire 99999901.
Maurizio: non emettere gate_short_change con missing=0.
- **Gia' noto:** MOD10 Tornello

<a id="cg-026"></a>

### CG-026 · 25254 (Tiburtino): spenta tutto il 18/11, di nuovo in vendita, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-18 → 2026-11-18
- **Macchine:** 25254
- **Prove:** 19/11: 1 vendita cash approvata alle 20:43, ultimo report alle 21:04.
Oggi: riaccensione normale alle 07:46 (uptime 146), POS IDLE, throttled 0x0, schermata 70, tramogge 1,1,0.
- **Ipotesi:** Spegnimento a monte per un giorno intero il 18/11. Causa non nota.
- **Proposta:** Chiusa. Se il tecnico lo sa, annotare cosa e' successo il 18/11.

<a id="cg-027"></a>

### CG-027 · Nuove macchine: 16234 vende regolarmente; 36804 e 36805 di nuovo online (seguite in CG-018), voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-18 → 2026-11-20
- **Macchine:** 16234, 36804, 36805
- **Prove:** 16234: 15 vendite su 15 (14 cash, 1 carta) tra le 10:29 e le 20:46 del 26/11; accesa oggi alle 07:05.
36804 e 36805 online dal 25/11: 36804 14 vendite su 15; la 36805 si e' riaccesa alle 22:54 e alle 09:03.
- **Ipotesi:** Installazione della 16234 riuscita. 36804 e 36805 restano macchine di banco.
- **Proposta:** Chiusa. 36804/36805 in CG-018 (destinazione), POS in CG-003, TID in CG-006.

<a id="cg-028"></a>

### CG-028 · Aprilia: riavvii simultanei del 20/11 non ripetuti, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-18 → 2026-11-20
- **Macchine:** 26087, 29597, 29598, 24866
- **Prove:** 21 e 22/11: nessun riavvio in giornata sulle quattro.
Vendite del 22/11:
- 26087: 24 su 26;
- 29597: 23 su 27;
- 29598: 17 su 17;
- 24866: 24 su 30.
Oggi accensioni singole: 24866 alle 05:41, 29598 alle 06:46, 29597 alle 06:53, 26087 alle 07:30.
- **Ipotesi:** Stacchi di alimentazione a monte del 19-20/11, non guasti delle macchine.
- **Proposta:** Chiusa. Riaprire se si ripetono riavvii simultanei in giornata.

<a id="cg-031"></a>

### CG-031 · 33957 (Carpi): carte regolari per il secondo giorno, voce chiusa

- **Area:** pos · **Gravita':** low · **Visto:** 2026-11-21 → 2026-11-22
- **Macchine:** 33957
- **Prove:** 23/11:
- 11 transazioni, 10 approvate (7 carta, 4 cash), 1 annullata;
- card_activity ok 6, ko 0;
- nessun codice 90.
Oggi riaccensione alle 09:00, POS IDLE.
- **Ipotesi:** Il codice 90 del 21/11 era transitorio.
- **Proposta:** Chiusa. Riaprire se ricompare il codice 90. I riavvii del 23/11 sono in CG-032.
- **Gia' noto:** POS: altri errori

<a id="cg-032"></a>

### CG-032 · 33957 (Carpi): secondo giorno senza riavvii, 56 vendite su 60, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-23 → 2026-11-27
- **Macchine:** 33957
- **Prove:** 29/11:
- 60 transazioni tra le 11:08 e le 20:05;
- 56 approvate (49 cash, 11 carta), 3 annullate, 1 'nessuna carta';
- nessun riavvio in giornata.
Oggi: accensione normale alle 09:00 (avvio_app, 10 s), POS IDLE.
- **Ipotesi:** I riavvii del 27/11 erano un intervento o uno stacco di corrente sul posto.
- **Proposta:** Chiusa. Riaprire se ricompaiono riavvii a meta' giornata.
- **Gia' noto:** Seriale assente al mattino; golden SD

<a id="cg-033"></a>

### CG-033 · 33089 (fw 4.20.101): errore 101 seguito da riavvio della GMI, non ripetuto, voce chiusa

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-11-29 → 2026-11-29
- **Macchine:** 33089
- **Prove:** Dal 30/11 al 03/12 nessun payout_error ne' avvio_gmi sulla 33089.
Ieri 3 vendite approvate (2 cash, 1 carta). Oggi accensione normale alle 07:58 (avvio_app, 10 s); tramogge 1,1,0, schermata 70, throttled 0x0.
- **Ipotesi:** Episodio isolato del 29/11.
- **Proposta:** Chiusa. Riaprire se ricompare un errore 101 seguito da avvio_gmi.
- **Gia' noto:** Riavvii della GMI; Menu tecnico sordo dopo errore di erogazione (errore 101)

<a id="cg-034"></a>

### CG-034 · GMI muta all'accensione: 37115 e 28419 regolari fino al 07/12, voce chiusa

- **Area:** hardware · **Gravita':** low · **Visto:** 2026-11-29 → 2026-12-02
- **Macchine:** 37115, 28419
- **Prove:** 07/12: 37115 accesa alle 08:07 e 28419 alle 08:50 (avvio_app, 10 s), nessun gmi_mute.
Ieri: 37115 18 vendite su 19; 28419 3 carte annullate dal cliente.
- **Ipotesi:** Intervento sul posto a Udine il 02/12; causa non nota.
- **Proposta:** Chiusa. Riaprire se ricompare gmi_mute.
- **Gia' noto:** GMI 'muta' / errore 97

<a id="cg-035"></a>

### CG-035 · Parma: 32996, 28416 e 28417 tornate il 30/11 alle 14:44, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 32996, 28416, 28417
- **Prove:** 30/11 alle 14:44: reboot simultaneo delle tre (uptime 112).
In serata passate a 215 e fw 4.20.103.
Oggi accensioni normali: 28417 alle 08:33, 28416 alle 08:46, 32996 alle 09:04 (con serial_missing, CG-004).
- **Ipotesi:** Linea spenta a monte e riaccesa durante un intervento sul posto, probabilmente lo stesso del rifornimento monete (CG-014).
- **Proposta:** Chiusa. Riaprire se si ripetono mancate accensioni di gruppo.

<a id="cg-038"></a>

### CG-038 · Rollout 4.21.x: nessun flash fallito dal 03/12, voce chiusa

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-12-02 → 2026-12-03
- **Macchine:** 24338, 28418, 37008, 37111, 37112, 24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 33957, 36842
- **Prove:** Dal 04 al 06/12 nessun gmi_flash_failed ne' gmi_flash_attempt_failed.
Beta (24338, 28418, 37008, 37111, 37112) stabile su SLIM-4.21.02 e fw 4.21.01.
Parma e 33957 su 4.21.01, accensioni regolari (seriale BG03E in CG-004).
I reboot_storm di 28416, 28417 e 32996 del 05/12 sono dovuti all'intervento di Parma, non al rollout.
- **Ipotesi:** Rollout riuscito.
- **Proposta:** Chiusa.
Maurizio: aggiornare la scheda con 4.21.x e NIGHT_SHUTDOWN.
Disallineamento branch/release in CG-040.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-043"></a>

### CG-043 · Aprilia: 29597 e 29598 regolari per il terzo giorno, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-08 → 2026-12-08
- **Macchine:** 29597, 29598
- **Prove:** 10/12: nessun riavvio in giornata.
- 29597: 4 vendite su 4;
- 29598: 3 su 3.
Oggi accensioni normali: 29598 alle 06:46, 29597 alle 06:53.
La 29597 resta 0x50000 (CG-005).
- **Ipotesi:** L'08/12 c'erano state interruzioni di corrente o di linea ad Aprilia, non ripetute.
- **Proposta:** Chiusa. Riaprire se si ripetono accensioni tardive o riavvii in giornata.
