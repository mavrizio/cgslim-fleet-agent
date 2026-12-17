# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 17/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 24350 nono giorno senza carte approvate (get_advanced_config in timeout, ora refused); 37008 refused in lab

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-17
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416, 21786, 34600, 34601
- **Prove:** Orari locali.
24350 (SLIM-4.21.15) il 16/12:
- avvisi get_advanced_config in timeout tra le 09:17 e le 12:32, tra le 12:47 e le 14:47 e tra le 15:02 e le 23:32;
- 3 transazioni: 1 cash approvata e 2 carte annullate (tra le 14:15 e le 15:55);
- nessuna carta approvata.
24350 oggi:
- accesa alle 06:09, offline dalle 06:12, riaccesa alle 09:10;
- DISCONNECTED 'Connection refused', down_s 13274 con uptime 2889;
- avviso aperto dalle 09:17.
37008 (lab, SLIM-4.21.16): refused, down_s 57184, avviso dalle 18:17 del 16/12.
37119: avvisi get_advanced_config del 16/12 tutti rientrati, ora IDLE.
Carte approvate: 16234 3, 34601 1.
Nessun codice 90 senza nota nelle 24 h.
- **Ipotesi:** 24350: il terminale a tratti risponde (2 carte sono arrivate fino all'annullamento del cliente), ma per gran parte del tempo non risponde o rifiuta il TCP. Possibili cause: sessione fantasma o terminale che si riavvia. Non e' il Pi.
La doppia accensione di stamattina (06:09 e 09:10) fa pensare anche a un'alimentazione instabile. Non confermato.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350, controllare IP, porta ECR e alimentazione del terminale.
Lab: POS della 37008.
Maurizio:
- nascondere la carta quando il POS e' scollegato;
- azzerare down_s al boot.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): oggi 37116, 32996 e 25158; recupero ancora ~4-5 minuti dall'accensione

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-17
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** 17/12, tutte su SLIM-4.21.15, nessun serial_recovery_exhausted.
37116 (BG03ER0O):
- serial_missing not_enumerated ed eccezione ttyUSB0 alle 08:53 (uptime 122);
- reboot alle 08:57 (uptime 54), serial_recovery alle 08:58;
- sul bus USB solo i due hub e l'ethernet.
32996 (BG03ER1N):
- serial_missing alle 09:04 (uptime 112);
- reboot alle 09:08 (uptime 54), serial_recovery alle 09:09.
25158 (BG03ES5F):
- serial_missing alle 09:22 (uptime 109);
- reboot alle 09:26 (uptime 55), serial_recovery alle 09:27.
Su 32996 e 25158 sul bus solo l'ILITEK su 1-1.2.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Non confermato.
La 37116 conferma che il difetto segue il lotto BG03E anche fuori da Parma.
La 4.21.15 non contiene il riavvio anticipato.
- **Proposta:** Campo Parma: cavo AL05 su 32996 e 25158.
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio):
- riavvio anticipato;
- uhubctl;
- TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione: 37119 sette riavvii il 16/12; 24349 nove episodi ADESSO; 0x50000 su 6 macchine online

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-17
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356, 77700011, 34602
- **Prove:** Orari locali.
37119 il 16/12:
- riavvii del Pi alle 10:54, 13:50, 14:07, 14:13, 14:16, 14:18 e 15:46, con uptime 51-61 s (reboot_storm e app_restart_storm);
- sottotensione ADESSO tra le 13:47 e le 14:17;
- repo_healed stale_lock alle 10:55 e alle 14:08;
- solo 2 vendite cash.
37119 oggi: accesa alle 08:44 (uptime 125), throttled 0x0.
24349, sottotensione ADESSO il 16/12:
- 10:32, 13:02, 13:47, 14:17;
- tra le 15:47 e le 16:32;
- 17:32, 18:47, 20:17 e 21:17.
Ultimo dato della 24349: 0x50000.
24350: 0xd0000 dalle 14:17 del 16/12, oggi 0x50000.
0x50000 oggi sulle online: 24338, 24350, 29597, 33089, 34602 e 37111. 26087 ora a 0x0.
Offline con 0x50005/0x50000 nell'ultimo dato: 24254, 23718, 20451 e 77700011.
- **Ipotesi:** 37119: alimentatore o cavo del Pi insufficiente. I riavvii a raffica coincidono con l'avviso di sottotensione delle 13:47-14:17.
24349: alimentatore non cambiato, peggiorato (9 episodi contro i 3 del 15/12).
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi:
1. 37119 (Udine), urgente;
2. 24349 (Parma), urgente;
3. 24254 (Aprilia);
4. 29597 (Aprilia);
5. 24350 (Parma).
Da tenere d'occhio: 37111, 33089 e 34602.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): ventiduesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-17
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 31653 min.
Le altre Aprilia accese oggi:
- 24866 alle 05:42;
- 29598 alle 06:46;
- 29597 alle 06:53;
- 26087 alle 07:30.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-018"></a>

### CG-018 · Udine: 37119 sette riavvii il 16/12; 37113 accesa di nuovo verso le 04:48 e offline dalle 08:24; 37116 seriale assente

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-09 → 2026-12-17
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** 37119:
- 16/12: 7 riavvii tra le 10:54 e le 15:46 (CG-005), 2 vendite;
- oggi accesa alle 08:44.
37113:
- reboot alle 04:52 con uptime 260 (accesa verso le 04:48, come ieri);
- offline a tratti il 16/12 (10:18, 12:01, 13:03, 15:35, 17:42, 20:55);
- ora offline dalle 08:24;
- 17 transazioni: 8 approvate, 8 'nessuna carta entro il tempo', 1 annullata.
37116: seriale assente alle 08:53, recuperata (CG-004).
37109: 24 vendite su 24.
Accensioni di oggi:
- 37115 alle 08:06;
- 37109 alle 08:18;
- 37112 alle 08:33;
- 37114 alle 08:48;
- 36804 alle 08:52;
- 36805 alle 09:03.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 33326 e 23718 dal 18/11.
- **Ipotesi:** 37119: riavvii dovuti all'alimentazione.
37113: qualcosa la riaccende verso le 04:50; rete instabile. Gli 8 'nessuna carta' sono probabilmente comportamento dei clienti, ma sono molti. Non confermato.
- **Proposta:** Udine:
- 37119: alimentatore (CG-005);
- 37113: timer, router e SIM;
- 37111: verifica money_mismatch (CG-048);
- 37116: cavo (CG-004).
Dashboard: centro alla 37109.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati (repo_healed); Pagamenti bloccati perche' la GMI non sente il Pi (gmi_hostlink)

<a id="cg-020"></a>

### CG-020 · Rete: 21784 a buchi e nessuna transazione il 16/12; 37113 update_failed continui

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-17
- **Macchine:** 21784, 37113, 24349, 29597, 29598, 25355, 21786, 32995, 33957, 37141
- **Prove:** 21784 il 16/12:
- reboot alle 10:01 (uptime 1471);
- update_failed (DNS e 443) alle 10:01, 11:06, 12:21, 12:35, 13:49, 14:50 e 19:40, tutti rientrati;
- offline a tratti (13:49, 16:01, 18:45);
- ultimo report alle 19:40;
- nessuna transazione nelle 24 h.
21784 oggi: reboot alle 09:52 (uptime 605, accesa verso le 09:42), update_failed DNS alle 09:52, rientrato.
37113: update_failed rientrati alle 06:30 (due), 07:09, 07:36 e 08:09.
33957: update_failed DNS alle 14:39, rientrato.
- **Ipotesi:** 21784 e 37113: LTE instabile (SIM, router o antenna).
21784: si accende tardi (verso le 09:40-10:00).
- **Proposta:** Campo Tiburtino: SIM, antenna e router della 21784; verificare accensione e timer.
Udine: router e SIM della 37113.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): nove episodi di sottotensione il 16/12; non ancora accesa alle 10:00 (orario solito 10:25)

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-17
- **Macchine:** 24349
- **Prove:** 16/12:
- reboot alle 10:25 (uptime 125);
- SLIM-4.21.15 alle 14:41;
- 6 vendite su 7 (3 carte) tra le 12:19 e le 18:07;
- 9 avvisi di sottotensione ADESSO tra le 10:32 e le 21:17;
- ultimo report alle 22:45 con 0x50000, tramogge 1,1,0.
Oggi alle 10:00 offline da 674 min.
- **Ipotesi:** Alimentatore non cambiato, in peggioramento. Timer verso le 10:25.
- **Proposta:** Campo Parma:
1. cambiare alimentatore e cavo del Pi (urgente);
2. sistemare l'orario del timer.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: nessuna carta approvata dal 20/11; nessuna transazione il 16/12

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-17
- **Macchine:** 21784
- **Prove:** card_activity di oggi: ok 0, ko 0.
Ultimo ko: 'POS non configurato (codice 20)' verso le 17:35 del 15/12.
Nessuna transazione nelle 24 h.
POS IDLE connesso. Terminale 58127169, TID 75501208, ancora senza elenco acquirer.
SLIM-4.21.15. Ultima carta approvata il 20/11.
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer. Non confermato.
Il giorno senza vendite dipende probabilmente dalla rete a buchi e dall'accensione tardiva (CG-020).
- **Proposta:** Hardware/POS: riconfigurare l'acquirer del 58127169 e fare una carta di prova.
Maurizio:
- nascondere la carta dopo un codice 20;
- capire perche' card_activity e transazioni non coincidevano il 15/12.
- **Gia' noto:** POS: altri errori

<a id="cg-048"></a>

### CG-048 · 37111 (Udine): money_mismatch del 15/12, credito GMI di 1 EUR senza pagamento approvato; nessun nuovo caso, verifica ancora da fare

- **Area:** firmware · **Gravita':** high · **Visto:** 2026-12-15 → 2026-12-15
- **Macchine:** 37111
- **Prove:** 15/12 alle 15:48: money_mismatch {gmi 100, seq 313, trx null, approved null}.
Il 15/12 la 37111 aveva una riga card_mdb pur essendo chl_mode 4, senza MDB.
Nelle 24 h:
- nessun nuovo money_mismatch in flotta;
- 37111 con 2 carte P95 (1 approvata alle 16:32, 1 annullata).
SLIM-4.21.15 dalle 14:43 del 16/12, fw 4.21.03.
Linea:
- lato Pi brk 118 e frame 43 invariati;
- lato GMI ore 109 (ieri 71);
- throttled 0x50000.
- **Ipotesi:** Credito di 1 EUR dalla GMI senza un pagamento POS approvato: e' il pattern del caso 33089.
Con il fw 4.21.03 la riga senza checksum dovrebbe essere rifiutata. Restano due possibilita':
- una riga corrotta che ha passato il controllo;
- un percorso di credito cashless lato GMI non coperto.
Non confermato.
- **Proposta:** Maurizio:
- log del Pi e trace TLK della 37111 tra le 15:47 e le 15:48 del 15/12 (seq 313);
- riga card_mdb: extra.source, importo, consegnato.
Campo Udine: contatori e SPARK della 37111.
Lab: test linea 8.4 e cavo della 37111.
- **Gia' noto:** Credito sbagliato dalla GMI: money_mismatch (GMI 4.20.101 + SLIM-4.20.212)

<a id="cg-001"></a>

### CG-001 · Flash GMI: 26087 a 4.21.03 riuscito solo dopo 5 tentativi falliti a indirizzi diversi, loop RDY

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-10-30 → 2026-12-15
- **Macchine:** 26087
- **Prove:** 15/12, rollout SLIM-4.21.13 sulla 26087 (fw da 4.20.93 a 4.21.03).
gmi_flash_attempt_failed, tutti 'CORRUZIONE DATI PERSISTENTE dopo 20 tentativi':
- 11:42, attempt 0 a 0x08012200;
- 11:43, attempt 1 a 0x0800ED80;
- 11:44, attempt 2 a 0x08018880;
- 11:45, attempt 3 a 0x0801C780;
- 11:46, attempt 4 a 0x08019C80.
Alle 11:42 eccezione 'RILEVATO LOOP BOOTLOADER (RDY)'.
Alle 11:48 avvio_gmi; alle 11:49 fw_change a 4.21.03, sblocco in 10 s.
Nessun gmi_flash_failed finale.
Oggi: accesa alle 07:30, schermata 70, fe 5, ne 0, throttled 0x50000.
Gli altri 21 flash del rollout sono riusciti al primo tentativo.
La 26087 aveva gia' avuto una corruzione il 10/11.
- **Ipotesi:** Indirizzi diversi a ogni tentativo: linea seriale disturbata, non un settore della flash.
Ipotesi da verificare:
- GMI verde col MAX232;
- sottotensione del Pi durante il flash (0x50000).
Non confermato.
- **Proposta:** Maurizio: annotare il colore della GMI della 26087 e il fail_addrs.
Campo Aprilia:
- test linea 8.4;
- alimentatore del Pi (CG-005).
Richiudere se il prossimo flash passa al primo tentativo.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-006"></a>

### CG-006 · TID di prova 97942484 anche sulla nuova 21786; ancora su 20451 e sulle macchine offline

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-10-30 → 2026-12-11
- **Macchine:** 20451, 23718, 37108, 37110, 37117, 37118, 24338, 28418, 21786
- **Prove:** 21786 (nuova): terminale 58794643 con TID 97942484. Letto l'11/12 verso le 10:00; 2 carte approvate tra le 10:01 e le 10:16.
Ancora 97942484 nell'ultimo dato: 20451, 23718, 37108, 37110, 37117 e 37118 (offline).
Banco: 24338 97942485, 28418 97942488.
- **Ipotesi:** Le macchine nuove escono con il terminale di prova non riconfigurato.
- **Proposta:** Hardware/POS: TID propri per 21786, 20451, 37108, 37110, 37117 e 37118 prima che vadano in campo (21786 subito, se e' gia' installata).
- **Gia' noto:** POS: altri errori (errore 48, TID duplicato su 24338)

<a id="cg-014"></a>

### CG-014 · Tramogge: Parma 36842, 25158 e 32996 ancora sulla 72; 33180 di nuovo in vendita

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-17
- **Macchine:** 24349, 24338, 37008, 33180, 20451, 36842, 37112, 25158, 32996, 24866, 36804
- **Prove:** 36842 (settimo giorno):
- oggi schermata 72, tramogge 0,1,0 (VLM 2 nell'ultima riga);
- 16/12: 4 approvate su 6 (4 carte), 2 annullate.
25158:
- oggi 72, tramogge 0,1,0;
- 16/12: 3 carte, tutte annullate, nessuna vendita.
32996:
- oggi 72, tramogge 0,1,0;
- 16/12: 3 carte approvate tra le 18:40 e le 18:48.
33180:
- mod 2, schermata 40, tramogge 1,0,0 (ieri 0,0,0);
- 14 cash approvate tra le 16:40 e le 18:42 del 16/12;
- pos-engine inactive, chl_mode 0.
36804: tramogge 1,1,0, 10 vendite su 10.
Lab: 37008 sulla 73 con 0,0,0; 24338 con 1,0,0.
- **Ipotesi:** 36842, 25158 e 32996: tramoggia monete vuota o in errore da giorni.
33180: tramoggia rifornita o sbloccata; vende di nuovo.
- **Proposta:** Campo Parma: tramoggia monete di 36842, 25158 e 32996.
Tiburtino: confermare che la mod 2 della 33180 e' voluta.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: contatori di 37008 e 24338 ripartiti dopo il fw 4.21.05; 28418 ore 317; 37111 ore 109; 29598 ne 261 ogni mattina

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-17
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597, 37119, 34600
- **Prove:** Oggi, tra parentesi ieri:
- 37008: ore 27 (403), dopo il flash 4.21.05 delle 18:06 del 16/12, cioe' circa 16 h; lato Pi brk 6, frame 1;
- 24338: ore 0 (394), dopo il flash delle 18:24;
- 28418: fe 184 (157), ne 128 (123), ore 317 (290);
- 37111: ore 109 (71), lato Pi brk 118 e frame 43 invariati;
- 37141: ore 37 (27);
- 34600: ore 65 (47).
29598: ne 261 a uptime 11020 (ieri 252), fe 6.
- **Ipotesi:** Gli ore crescono sulle macchine accese 24 h. Il ritmo e' diverso tra macchine con lo stesso fw: 37008 27 in 16 h, 24338 0. La causa sembra legata alla singola GMI o linea, non solo al firmware. Non confermato.
29598: circa 250 ne nelle prime 3 ore a ogni accensione.
- **Proposta:** Maurizio:
- confrontare 37008 e 24338 nei prossimi giorni, ora che partono entrambe da zero;
- contatori come delta giornaliero.
Lab: cavo e test 8.4 della 28418.
Campo: test 8.4 su 29598, 37119 e 37111.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: rollout 4.21.15 regolare; avvii lenti (pi_tx_gap 17-24 s) su 33090, 33089, 29597 e 36805

- **Area:** pi · **Gravita':** medium · **Visto:** 2026-11-12 → 2026-12-17
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119, 33089, 33180, 24349, 37109, 33957, 34602, 34600, 34601, 36842, 32995, 28416, 25254, 21784, 29597, 25356, 24350, 33090
- **Prove:** Rollout 4.21.15 (16/12, 14:38-14:52): blocchi avvio_app sbloccati in 9-11 s.
avvio_gmi solo dopo i flash 4.21.05:
- 37008 alle 18:05;
- 24338 alle 18:23;
entrambi sbloccati in 10 s.
Avvii lenti (pi_tx_gap):
- 33090 il 16/12 alle 11:32: 17,0 s, dopo un riavvio a meta' giornata (uptime 71);
- 29597 alle 14:40: 22,9 s (gmi_silence 20);
- 36805 alle 14:44: 24,3 s (gmi_silence 20);
- 33089 oggi alle 07:58: 17,0 s.
Nessun 'linea' ne' 'pi_fermo'.
- **Ipotesi:** La protezione funziona.
Il primo avvio dell'app a volte e' lento, anche al riavvio dell'app dopo l'aggiornamento. Non confermato.
- **Proposta:** Maurizio: avvio lento dell'app (33090, 33089, 29597, 36805, 24350, 21784, 25356).
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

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

<a id="cg-033"></a>

### CG-033 · GMI che si riavvia dopo l'errore 101: nuovo caso su 29597 (15/12 17:47-17:50), dopo 33089 e 28416

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-12-15
- **Macchine:** 33089, 28416, 37119, 29597
- **Prove:** 29597 (fw 4.21.03 dalle 11:47 del 15/12):
- payout_error alle 17:47: cmd e 101, prod 1, sn3 105BB6, due 500, paid 300, unp 200, lvl 30;
- alle 17:50 gmi_hostlink avvio_gmi: app_uptime 22003, gmi_boot_ago 36 s, last_rx '#FDT0 0 0 0 0 0';
- sblocco in 11 s.
Nessun reboot del Pi ne' menu tecnico in quel momento.
Nessun FAULT_REPORT o #TRCFLT nei dati.
Oggi la 29597 e' accesa (06:54), schermata 70, tramogge 1,1,0.
28416: nessun nuovo caso. 37119: il caso del 14/12 era durante l'intervento.
- **Ipotesi:** Dopo un'erogazione incompleta (errore 101) la GMI si riavvia da sola circa 3 minuti dopo: possibile watchdog in un loop di gestione dell'errore. Tre casi fuori dagli interventi (33089, 28416, 29597), anche col fw 4.21.03. Non confermato.
- **Proposta:** Maurizio:
- cercare #TRCFLT o FAULT_REPORT nei log del Pi della 29597 tra le 17:47 e le 17:51 del 15/12 (e 28416 il 13/12 alle 17:20);
- riprodurre al banco un errore 101 con monete non pagate (unp > 0).
Campo Aprilia: controllare la tramoggia monete della 29597.
- **Gia' noto:** Riavvii della GMI; Menu tecnico sordo dopo errore di erogazione (errore 101)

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

<a id="cg-041"></a>

### CG-041 · 25355 (Tiburtino): transazione card_mdb del 04/12 da verificare; ora su SLIM-4.21.11 e fw 4.21.03 (protetta)

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-12-04 → 2026-12-04
- **Macchine:** 25355
- **Prove:** 04/12: 6 transazioni approvate (cash 3, card_p95 2, card_mdb 1). MOD12, chl_mode 4, MDB agli indirizzi 10 e 60 init=false.
Nessuna card_mdb dopo. 14/12: 3 su 3 (1 cash, 2 card_p95).
Aggiornata il 14/12 a SLIM-4.21.11 (17:44) e fw 4.21.03 (17:47): ha il rifiuto delle righe senza checksum e money_mismatch.
Nessun money_mismatch in flotta.
Mancano ancora importi ed extra.source della riga del 04/12.
- **Ipotesi:** Possibile ripetizione del caso 33089. Il rischio per il futuro e' coperto dalle nuove versioni. Non confermato finche' non si legge la riga.
- **Proposta:** Maurizio: leggere la riga card_mdb del 04/12 (extra.source, pagato, consegnato).
Campo Tiburtino: contatori e SPARK della 25355 (il tecnico ha aperto il menu stamattina alle 09:48).
- **Gia' noto:** Credito sbagliato dalla GMI: money_mismatch (riga card_mdb con source gmi su chl_mode 3/4)

<a id="cg-045"></a>

### CG-045 · Cinecittadue: 34600 accesa solo alle 14:45 del 16/12 (10 vendite su 10), non accesa alle 10:00 di oggi

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-09 → 2026-12-17
- **Macchine:** 34600, 34601, 34602
- **Prove:** 34600:
- 16/12 reboot alle 14:46 (uptime 61, accesa verso le 14:45);
- SLIM-4.21.15 alle 14:52;
- 10 transazioni approvate tra le 17:28 e le 22:16 (2 carte);
- ultimo report alle 23:24;
- alle 10:00 offline da 636 min.
34601: accesa alle 07:12, 6 su 6.
34602: accesa alle 08:41, nessuna transazione nelle 24 h, 0x50000.
- **Ipotesi:** La 34600 funziona quando e' accesa, ma l'orario di accensione e' irregolare:
- 12/12 alle 09:18;
- 14/12 alle 23:39;
- 16/12 alle 14:45.
Possibile timer guasto, o accensione manuale. Non confermato.
- **Proposta:** Roma: verificare il timer e l'alimentazione della 34600.
- **Gia' noto:** GMI 'muta' / NCG senza bootloader (menu 9.5 ST-Link); Profilo display auto / golden SD

<a id="cg-046"></a>

### CG-046 · Nuova 21786: POS collegato ma con TID di prova 97942484; offline dalle 10:23 dell'11/12, senza centro

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-11 → 2026-12-11
- **Macchine:** 21786
- **Prove:** 11/12:
- 3 carte tra le 10:01 e le 10:16 (2 approvate, 1 annullata);
- POS IDLE connesso, terminale 58794643, TID 97942484;
- ultimo report alle 10:23 (offline da 1417 min): schermata 56, idle false, mod 4, tramogge 1,0,0, throttled 0x0.
Non riaccesa stamattina. Centro null, branch mod5, SLIM-200, fw 4.20.93.
- **Ipotesi:** Messa in servizio conclusa in lab e macchina spenta per il trasporto o l'installazione. Il POS e' stato collegato ma col terminale di prova. Non confermato.
- **Proposta:** Installatori: dire dove si trova la 21786 e quando verra' accesa; configurare un TID proprio (CG-006).
Dashboard: centro.
Maurizio: perche' mod 4 dopo il mode_change a 5.
- **Gia' noto:** GMI 'muta' / errore 97; POS: collegamento col terminale (CG-003)

<a id="cg-047"></a>

### CG-047 · 37119: GMI bloccata 82 minuti dopo l'aggiornamento a SLIM-4.21.11, primo flash a 4.21.03 fallito (handshake), prezzo VND1 a 0

- **Area:** pi · **Gravita':** medium · **Visto:** 2026-12-14 → 2026-12-14
- **Macchine:** 37119
- **Prove:** 14/12, orari locali.
- 11:09: reboot (uptime 126), gmi_hostlink locked senza causa (SLIM-200).
- 11:55: reboot forzato dalla dashboard; 12:01 SLIM-200 -> 4.21.11 con GMI ancora a 4.20.93.
- 12:01: lock con cause avvio_app (pi_tx_gap 7,8 s, last_rx '#CC2 0,0'); sblocco alle 13:23, duration_s 4900, un minuto dopo l'apertura del menu tecnico.
- 13:26: gmi_flash_attempt_failed, attempt 0, addr null, 'Timeout Handshake con Bootloader', CGT-4.21.03.bin.
- 13:27: payout_error 100 (addr 3).
- 13:29: avvio_gmi.
- 13:33: fw_change 4.20.93 -> 4.21.03.
- 15:11-15:12: VND1 da 0 a 10000 e poi a 100 (MOD5).
- avvio_gmi alle 13:36, 15:12 e 15:17; app_restart_storm (5 riavvii in 6 h).
Dopo: 11 vendite su 11; sottotensione ADESSO (CG-005).
- **Ipotesi:** Con prezzo VND1 a 0 la macchina non poteva vendere: probabile causa dei problemi dall'11/12, sistemata dal tecnico.
Il lock di 82 minuti con cause avvio_app non e' normale: dopo 3 #IAH la GMI dovrebbe sbloccarsi. Possibili cause:
- la GMI 4.20.93 non sentiva il Pi;
- sottotensione.
Il flash fallito al primo tentativo e riuscito dopo il riavvio dell'app e' in linea col problema noto. Non confermato.
- **Proposta:** Maurizio:
- log del Pi della 37119 tra le 12:01 e le 13:23: #IAH inviati e righe ricevute;
- capire perche' il flash e' partito solo alle 13:26.
Campo Udine: chiedere cosa e' stato fatto; alimentatore in CG-005.
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (gmi_hostlink); Aggiornamento firmware GMI che fallisce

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

<a id="cg-012"></a>

### CG-012 · Codice 31 di nuovo: 37113 alle 11:32 del 13/12

- **Area:** pos · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-13
- **Macchine:** 24254, 28418, 33957, 24866, 29597, 23718, 58888999, 33089, 25356, 24349, 37113
- **Prove:** 13/12 sulla 37113 (SLIM-200):
- 11:27 'nessuna carta entro il tempo; POS riattivato dopo codice 90';
- 11:31 'nessuna carta';
- 11:32 'rifiutata dalla banca (codice 31)'.
Nella stessa giornata la macchina ha avuto 17 approvate su 24, con carte approvate. Nessun altro codice 31 in flotta.
- **Ipotesi:** Rifiuto della banca su una singola carta, a ridosso della riattivazione del POS. Non confermato.
- **Proposta:** Osservare. Se si ripete sulla 37113, controllare il giornale del terminale 58793281.
- **Gia' noto:** POS: altri errori

<a id="cg-037"></a>

### CG-037 · Tornello 37141: PI_IP non applicato, 'eth0 non gestita da NetworkManager'

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 37141
- **Prove:** 30/11 alle 13:28: pi_ip_failed, to 192.168.9.99, from null, error 'eth0 non gestita da NetworkManager'. Nello stesso minuto reboot e app_restart. SLIM-4.20.200.
- **Ipotesi:** Sull'immagine del tornello eth0 e' configurata fuori da NetworkManager (es. dhcpcd), quindi il cambio IP dalla dashboard non puo' funzionare. Non e' il caso 'indirizzo occupato' della scheda: non va segnalato al proprietario. Non confermato.
- **Proposta:** Maurizio: verificare la configurazione di rete dell'SD del tornello; gestire il caso nel Pi o mostrare l'errore chiaro in dashboard.
- **Gia' noto:** IP del Raspberry (PI_IP, SLIM-4.20.195)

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

### CG-036 · 28418: nessun flash fallito, linea ancora disturbata (fe 96, ne 86)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-13
- **Macchine:** 28418
- **Prove:** fe 96, ne 86, ore 201 (ieri 89, 76 e 175), uptime 852252.
Sulla 37008, stesso fw 4.21.03: fe 0 e ne 0.
Nessun gmi_flash_attempt_failed. Test 8.4 KO del 24/11.
- **Ipotesi:** Linea della 28418 disturbata; i flash per ora reggono. Non confermato.
- **Proposta:** Lab: cambiare il cavo, fare il test 8.4 e annotare il colore della GMI.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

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

<a id="cg-040"></a>

### CG-040 · Release e branch: mod12 e mod5 allineati a SLIM-4.21.13, 34600 sbloccata; voce chiusa

- **Area:** pi · **Gravita':** low · **Visto:** 2026-12-03 → 2026-12-14
- **Macchine:** 24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 36842, 20451, 34600
- **Prove:** 15/12 tra le 11:38 e le 11:49: version_change a SLIM-4.21.13 su tutte le mod5 e mod12 online, compresa Parma (da 4.21.01) e Aprilia (da 4.20.199).
Oggi:
- mod12 tutte su f42ff77 / 4.21.13;
- mod5 su 8b9a94a / 4.21.13.
34600: 4.21.13 alle 13:18, git_commit 8b9a94a, updater skipped null.
Resta solo la 20451 (offline dal 03/12) su SLIM-210 con f9b4cf3.
- **Ipotesi:** Il merge su mod12 e mod5 ha riallineato repo e release; lo 'lavoro locale' della 34600 e' stato ripulito.
- **Proposta:** Chiusa. La 20451 si aggiornera' alla riaccensione.
Resta utile in dashboard un avviso per updater 'skipped'.
- **Gia' noto:** Aggiornamenti bloccati (lavoro locale)

<a id="cg-042"></a>

### CG-042 · Tornello 37141 (Monza): vendite riprese, 13 su 13, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-07 → 2026-12-13
- **Macchine:** 37141
- **Prove:** Dal 14/12 alle 14:47 al 15/12 alle 08:58: 13 transazioni approvate (12 cash, 1 carta). Nessun gate_short_change.
Aggiornata a SLIM-4.21.11 e fw 4.21.03 alle 17:43-17:45.
Schermata 160, POS IDLE, uptime ~7,7 giorni.
- **Ipotesi:** Il 13/12 senza vendite era dovuto al traffico o allo scivolo chiuso, non a un guasto.
- **Proposta:** Chiusa. Riaprire se torna un giorno intero senza vendite con la macchina accesa.
- **Gia' noto:** MOD10 Tornello (scivolo a pagamento)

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

<a id="cg-044"></a>

### CG-044 · Parma: terzo giorno senza riavvii di gruppo per 28416, 28417 e 32996, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-30 → 2026-12-09
- **Macchine:** 28416, 28417, 32996
- **Prove:** 12/12: nessun riavvio in giornata sulle tre.
Oggi accensioni normali:
- 28417 alle 08:33;
- 28416 alle 08:46;
- 32996 alle 09:04, con serial_missing (CG-004).
Vendite del 12/12:
- 28416: 9 su 10;
- 28417: 7 su 11;
- 32996: 6 su 10.
- **Ipotesi:** Stacchi della stessa linea durante lavori o interventi, non ripetuti.
- **Proposta:** Chiusa. Riaprire se si ripetono riavvii di gruppo in giornata.
