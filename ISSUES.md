# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 27/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 24350 refused di nuovo stamattina dopo tentativi carta il 26/12; 37008 refused da ~234 h

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-27
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416, 21786, 34600, 34601
- **Prove:** 24350, 26/12:
- 5 tentativi carta tra le 15:30 e le 19:58, nessuno approvato (3 annullati; 'nessuna carta' alle 18:13 e alle 19:35);
- 5 vendite cash;
- avviso get_advanced_config aperto dalle 09:17 e chiuso alle 23:47.
24350, oggi:
- reboot alle 09:12;
- DISCONNECTED 'Connection refused', down_s 39455 a uptime 2888;
- avviso riaperto alle 09:17.
37008 (lab): refused, down_s 841555 (~234 h).
Nessun codice 90 senza nota, nessun money_mismatch.
- **Ipotesi:** 24350: i timeout 'nessuna carta' fanno pensare che il 26/12 il terminale a tratti accettasse il pagamento. Quindi e' intermittente (sessione fantasma, alimentazione o configurazione), non il Pi. Non confermato.
down_s sopravvive al boot del Pi.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350; controllare IP, porta ECR, cavo e alimentazione.
Lab: POS della 37008.
Maurizio:
- nascondere la carta a POS scollegato;
- azzerare down_s al boot.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): 32996 e 25158 anche oggi, recuperate al primo riavvio

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-27
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** Oggi:
- 32996 (BG03ER1N): not_enumerated ed 'ERRORE CRITICO SERIALE' alle 09:03; reboot alle 09:07 (uptime 55); serial_recovery alle 09:08; schermata 70;
- 25158 (BG03ES5F): not_enumerated alle 09:23; reboot alle 09:27 (uptime 55); serial_recovery alle 09:28.
Sul bus USB solo gli hub, l'ethernet e il touch ILITEK.
25158: avviso POS 'activate gia' in corso' alle 09:32, chiuso alle 09:47.
37116 (BG03ER0O): accensione regolare alle 08:54.
26/12: 32996 10 vendite su 11; 25158 20 su 23.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Su 32996 e 25158 compare a quasi ogni accensione. Non confermato.
- **Proposta:** Campo Parma, urgente: cavo AL05 sulla 32996, poi sulla 25158.
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio): riavvio anticipato, uhubctl, TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione: 37111 ADESSO anche ora; 24349 ADESSO alle 12:02 e poi spenta

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-27
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356, 77700011, 34602
- **Prove:** 37111 (uptime 747221 s), avvisi ADESSO (0x50005):
- 26/12 alle 16:32;
- 27/12 alle 00:17 (fino all'01:02), 05:47 e 07:32;
- nell'ultimo dato ancora 0x50005.
24349: ADESSO alle 13:02 del 26/12, poi ultimo report alle 13:40 (CG-029).
0x50000 nell'ultimo dato: 24338, 24349, 24350, 29597, 33089, 34602 (avviso di flotta su 6 macchine).
Offline con l'ultimo dato a 0x50005: 24254 e 23718.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente. Evidente sulla 37111, anche di notte a carico basso. Sulla 24349 la sottotensione precede lo spegnimento.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi:
1. 37111 (Udine), urgente;
2. 24349 (Parma), urgente;
3. 24338 in lab;
4. poi 24350, 33089, 34602 e 24254.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): trentaduesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-27
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 46053 min.
Le altre Aprilia oggi:
- 24866 accesa alle 05:42;
- 29598 alle 06:46;
- 29597 alle 06:54;
- 26087 alle 07:30.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-018"></a>

### CG-018 · Udine: 37116 riavviata alle 18:27 per il quarto giorno; 37113 alle 04:50; 37111 mai spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-09 → 2026-12-27
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 23718, 77700011, 24338
- **Prove:** Accensioni di oggi a Udine:
- 37115 alle 08:07;
- 37112 alle 08:33;
- 37119 alle 08:44;
- 37114 alle 08:48;
- 36804 alle 08:53;
- 37116 alle 08:54;
- 36805 alle 09:03.
37116: reboot alle 18:27 del 26/12 (uptime 136), quarto giorno di fila alle 18:2x.
37113: reboot alle 04:50 (uptime 126), quarto giorno; rete a tratti (CG-020); 35 vendite su 40 il 26/12.
37111: uptime 747221 s, mai spenta dal 18/12.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 23718 dal 18/11.
- **Ipotesi:** 37116: timer o carico sulla stessa linea alle 18:2x.
37113: timer o alimentazione propri.
37111: timer non attivo o alimentazione separata. Non confermato.
- **Proposta:** Udine:
- 37116: controllare timer e linea alle 18:2x;
- 37113: timer, router e SIM;
- 37111: alimentatore e timer.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati; gmi_hostlink

<a id="cg-020"></a>

### CG-020 · Rete: 21784 di nuovo online ma senza DNS; 37113, 24350 e 24349 a tratti

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-27
- **Macchine:** 21784, 37113, 24349, 24350, 29597, 29598, 25355, 21786, 32995, 33957, 37141, 36805, 37115, 37116, 33089
- **Prove:** 21784:
- reboot alle 09:46 di oggi (uptime 80), dopo l'ultimo report del 24/12 alle 18:23;
- updater 'Could not resolve host' (failures 1);
- network null, dati GMI non ancora arrivati;
- device_key 'missing'.
37113: update_failed 'port 443 Couldn't connect' alle 11:54 (2), 13:08, 14:06, 15:05 e 22:39 del 26/12, alle 07:45 e alle 09:04 di oggi; 6 brevi offline tra le 10:47 e le 21:47.
24350: DNS alle 20:47 e alle 22:44.
24349: DNS alle 10:36 e alle 12:25, poi spenta alle 13:40 (CG-029).
33089: accesa alle 07:57, regolare.
L'avviso offline della 24349 del 26/12 si e' chiuso alle 10:02: la dashboard funziona.
- **Ipotesi:** 21784, 37113, 24350 e 24349: LTE o router instabili. Nessun guasto comune del server nelle 24 h.
- **Proposta:** Campo Tiburtino: router e SIM della 21784.
Campo Udine: router e SIM della 37113.
Campo Parma: router e SIM di 24350 e 24349.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): spenta dalle 13:40 del 26/12 dopo una sottotensione ADESSO, non riaccesa stamattina

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-27
- **Macchine:** 24349
- **Prove:** 26/12:
- 9 transazioni, 8 approvate, ultima alle 13:30;
- DNS fallito alle 10:36 e alle 12:25;
- sottotensione ADESSO (0x50005) alle 13:02;
- ultimo report alle 13:40.
Oggi alle 10:00: offline da 1219 min. Ieri si era accesa alle 09:46.
Ultimo dato: 0x50000, schermata 70, tramogge 1,1,0.
- **Ipotesi:** Spegnimento a meta' giornata dopo la sottotensione: alimentatore del Pi che cede o linea staccata. Non confermato.
- **Proposta:** Campo Parma, oggi:
- verificare se la macchina e' accesa;
- cambiare alimentatore e cavo del Pi;
- controllare router e SIM.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: altri 6 codice 20 il 24/12, nessuna carta approvata dal 20/11

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-24
- **Macchine:** 21784
- **Prove:** 24/12: 20 transazioni.
- 14 cash approvate (fino alle 14:38);
- 6 carte 'POS non configurato (codice 20)', alle 13:51 (2) e alle 13:52 (4).
card_activity ok 0, ko 8.
POS IDLE connesso, terminale 58127169, TID 75501208, senza elenco acquirer.
Ultima carta approvata il 20/11. Macchina offline dalle 18:23 (CG-020).
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer. Non confermato.
- **Proposta:** Hardware/POS: riconfigurare l'acquirer del 58127169 e fare una carta di prova.
Maurizio: nascondere la carta dopo un codice 20.
- **Gia' noto:** POS: altri errori

<a id="cg-041"></a>

### CG-041 · Righe card_mdb su macchine POS senza MDB: 29597 e 29598 il 24/12, oltre a 25355 (04/12) e 37111 (15/12)

- **Area:** pos · **Gravita':** high · **Visto:** 2026-12-04 → 2026-12-24
- **Macchine:** 25355, 29597, 29598
- **Prove:** 24/12, Aprilia, entrambe con SLIM-4.21.15, fw 4.21.03, chl_mode 4 e nessun lettore MDB nel payload:
- 29597: 14 transazioni approvate (10 cash, 3 card_p95, 1 card_mdb);
- 29598: 21 transazioni, 20 approvate (15 cash, 5 card_p95, 1 card_mdb).
Nessun money_mismatch in flotta.
Precedenti: 25355 il 04/12 (fw 4.20.93); 37111 il 15/12 con money_mismatch {gmi 100, trx null} (CG-048).
Nei dati mancano importi ed extra.source delle righe.
- **Ipotesi:** Con fw 4.21.03 e SLIM 4.21.15 un credito dalla GMI senza pagamento dovrebbe dare money_mismatch, e qui non c'e'. Quindi le righe potrebbero avere importo uguale a un pagamento P95, oppure venire da un percorso cashless della GMI non coperto. Due casi nello stesso giorno nello stesso centro. Non confermato finche' non si leggono le righe.
- **Proposta:** Maurizio:
- leggere le righe card_mdb del 24/12 di 29597 e 29598 (extra.source, pagato, consegnato, ora) e confrontarle con le card_p95 vicine;
- poi quelle di 25355 (04/12).
Campo Aprilia: contatori e SPARK di 29597 e 29598 se source = gmi.
- **Gia' noto:** Credito sbagliato dalla GMI: money_mismatch (riga card_mdb con source gmi su chl_mode 3/4)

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

### CG-014 · Tramogge: 72 su 24350, 28416, 25357, ora anche 25158 e 24866 (monete a 0); 33090 sulla 71

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-27
- **Macchine:** 24349, 24338, 37008, 33180, 20451, 36842, 37112, 25158, 32996, 24866, 36804, 28417, 34601, 21784, 28416, 24350, 25357, 33090
- **Prove:** Ultimo dato:
- 24350: schermata 72, tramogge 0,1,0, quinto giorno;
- 28416: 72, 0,1,0, quarto giorno; errore 101 il 26/12 alle 17:35 (CG-033). Il 26/12 4 vendite su 15 (7 annullate);
- 25357: 72, 0,1,0, terzo giorno;
- 25158: 72, 0,1,0, nuova (il 26/12 20 vendite su 23, ultima approvata alle 19:10);
- 24866: 72, 0,1,0 (il 26/12 3 vendite);
- 33090: 71, 1,0,0, terzo giorno;
- 33180: mod 2, schermata 40, pos-engine inactive;
- lab: 37008 sulla 71, 24338 sulla 170.
- **Ipotesi:** Tramoggia monete vuota o in errore. Sulla 28416 il 101 conferma un problema dell'hopper 3. Sulla 25158 probabilmente esaurita dalle vendite del 26/12. 33090: tessere esaurite.
- **Proposta:** Campo Parma: tramoggia monete di 24350, 28416 e 25158.
Campo Aprilia: tramoggia monete della 24866.
Campo Tiburtino:
- tramoggia monete della 25357;
- tessere della 33090.
Confermare che la mod 2 della 33180 e' voluta.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: 29598 ne 338; ore in crescita su 37008 (426), 37111 (411), 24338 (219), 28418 (183), 37141 (126)

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-27
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597, 37119, 34600, 33335, 37109
- **Prove:** 29598: ne 338 a uptime 11025 (ieri 369).
ore, oggi (ieri):
- 37008: 426 (383);
- 37111: 411 (365);
- 24338: 219 (186);
- 37141: 126 (119).
28418: fe 96, ne 55, ore 183 (ieri 75, 37, 150); ultimo test 8.4 KO il 18/12.
- **Ipotesi:** Gli ore crescono di 30-45 al giorno sulle macchine accese da giorni. 29598: rumore ogni mattina. Non confermato.
- **Proposta:** Maurizio: contatori come delta giornaliero.
Lab: cavo della 28418.
Campo: test 8.4 su 29598, 37119 e 37111.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-019"></a>

### CG-019 · ST-Link: 'unknown state' ricomparso sulla 33335 in lab (V2J29S7)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-10 → 2026-12-17
- **Macchine:** 58547455, 54124120, 1470000, 33089, 25254, 25355, 25356, 25357, 20451, 34600, 34601, 34602, 21786, 33335
- **Prove:** 17/12 alle 11:11, 33335 (GMI NCG 4.09 no_bootloader, gmi_mute), ST-Link V2J29S7, 3,23 V, lettura 2,6 KiB/s:
- uno stlink_program bootloader ok;
- uno fallito allo step probe: 'target was in unknown state when halt was requested';
- gmi_flash_attempt_failed 'Timeout Handshake con Bootloader' (attempt 0);
- fw_change 4.09 -> 4.21.03 nello stesso minuto, poi 4.21.05 alle 11:31 e 4.21.06 alle 14:27.
Prima: 12/11 Tiburtino (vari fallimenti); 03/12, 09/12, 10/12 e 11/12 riusciti al primo tentativo.
- **Ipotesi:** Lo 'unknown state' torna con l'ST-Link V2J29S7 (lento anche l'11/12 sulla 21786). Possibile dipendenza dall'ST-Link o dalla GMI. Non confermato.
- **Proposta:** Maurizio: connect-under-reset (reset_config srst) e un secondo tentativo automatico dopo 'unknown state'.
Aggiornare o sostituire l'ST-Link V2J29S7.
- **Gia' noto:** GMI 'muta' / NCG senza bootloader (menu 9.5 ST-Link)

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: primo #IAH in ritardo sulla 36842 (22,0 s, sesta accensione); nuovi 33090 (15,8 s) e 21784 (12,6 s); 24350 regolare

- **Area:** pi · **Gravita':** medium · **Visto:** 2026-11-12 → 2026-12-27
- **Macchine:** 36842, 24350, 24349, 34602, 25356, 33090, 21784
- **Prove:** Oggi pi_tx_gap alto:
- 36842: 22,0 s alle 09:09 (app_uptime 38), last_rx con 'VLM 2', sesta accensione di fila;
- 33090: 15,8 s alle 08:54 (app_uptime 32), nuova;
- 21784: 12,6 s alle 09:46 (app_uptime 28), riaccensione senza DNS.
Sblocco in 9-10 s.
Regolari oggi (5,0-5,1 s): 24350 (ieri 24,7), 34602, 25356 e le altre.
24349 non si e' accesa.
Nessun 'linea' ne' 'pi_fermo' in flotta.
- **Ipotesi:** La protezione funziona.
Sulla 36842 il ritardo e' sistematico.
Su 24350 e 21784 il ritardo compare con la rete assente: possibile passo dell'avvio che aspetta la rete o il DNS. Non confermato.
- **Proposta:** Maurizio:
- confrontare il log di avvio della 36842 (09:09) con quello della 28416 (08:46, regolare);
- controllare se all'avvio c'e' una chiamata di rete o DNS bloccante prima del primo #IAH.
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

<a id="cg-033"></a>

### CG-033 · GMI che si riavvia ~3 minuti dopo un errore 101 con monete non pagate: ottavo caso, 28416 il 26/12 alle 17:35

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-12-26
- **Macchine:** 33089, 28416, 37119, 29597, 33335, 24866, 25254
- **Prove:** 26/12, 28416:
- 17:35: payout_error 101, prod 1, sn3 129CE2, due 100, paid 0, unp 100 (lvl 31, s1 02);
- 17:38: avvio_gmi (gmi_boot_ago 36 s, app_uptime 31993, last_rx '#FDT0 0 0 0 0 0');
- sblocco in 33 s.
Ora schermata 72, tramogge 0,1,0.
Casi precedenti:
- 25254 il 24/12;
- 28416 il 20 e il 22/12;
- 24866 il 22/12;
- 29597 il 15 e il 21/12;
- 33335 in lab il 17/12.
In tutto 8 casi su 5 hopper. Nessun #TRCFLT ne' FAULT_REPORT.
- **Ipotesi:** Dopo un errore di erogazione con unp > 0 la GMI si riavvia circa 3 minuti dopo: probabile watchdog nella gestione dell'errore o del recupero monete non pagate. Succede anche con unp 100 e paid 0. Sembra firmware. Non confermato.
- **Proposta:** Maurizio:
- log del Pi della 28416 tra le 17:33 e le 17:39 del 26/12, e della 25254 del 24/12: ultime righe della GMI prima del silenzio;
- riprodurre sulla 33335 un 101 con unp > 0.
- **Gia' noto:** Riavvii della GMI; Menu tecnico sordo dopo errore di erogazione (errore 101)

<a id="cg-036"></a>

### CG-036 · 28418: test linea 8.4 KO anche oggi con cavo AL05ZNAP

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-18
- **Macchine:** 28418
- **Prove:** Test 8.4 alle 09:11 di oggi, KO, cavo AL05ZNAP, colore GMI non indicato (null):
- verso la GMI: n 24576, err 1, uart 3, b01 1, b10 2;
- dalla GMI: n 23552, lost 1.
Contatori: fe 205, ne 136, ore 345, uptime 1283648.
Nessun gmi_flash_attempt_failed. Precedente KO il 24/11.
- **Ipotesi:** Linea della 28418 disturbata nei due versi, con pochi errori. Il cavo AL05 non e' del lotto sospetto, quindi forse GMI o masse. Non confermato.
- **Proposta:** Lab: provare un altro cavo e un'altra GMI, annotare il colore della GMI (il campo color del test e' vuoto).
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

<a id="cg-049"></a>

### CG-049 · GMI che si riavvia senza errore 101: 5 casi ad Aprilia il 26/12 tra le 11:45 e le 12:34 (24866, 29598, 26087)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-12-17 → 2026-12-26
- **Macchine:** 26087, 24866, 25157, 21784, 29598
- **Prove:** 26/12, Aprilia, gmi_hostlink cause avvio_gmi senza riavvio del Pi:
- 24866 alle 11:45 (app_uptime 21805, boot_ago 33 s, sblocco 11 s) e alle 12:33 (boot_ago 39 s, sblocco 10 s);
- 29598 alle 12:17 (sblocco 11 s) e alle 12:24 (sblocco 6 s);
- 26087 alle 12:19 (sblocco 33 s).
last_rx '#FDT0 0 0 0 0 0' in 4 casi su 5.
Nessun payout_error, menu tecnico ne' FAULT_REPORT su queste macchine.
29597 (stesso centro) non coinvolta.
Vendite del 26/12 regolari: 29598 28 su 28, 26087 25 su 30.
Precedente: 21784 il 24/12.
- **Ipotesi:** Cinque riavvii della sola GMI in 50 minuti su tre macchine dello stesso centro, col Pi che resta acceso. Probabile causa comune: abbassamenti o disturbi sull'alimentazione della GMI (linea del centro), non un watchdog del firmware. Non confermato.
- **Proposta:** Campo Aprilia: chiedere se il 26/12 tra le 11:45 e le 12:35 ci sono stati cali di corrente o carichi accesi; misurare l'alimentazione della GMI.
Maurizio: log del Pi di 24866, 29598 e 26087 in quella finestra, per escludere un errore prima del silenzio.
- **Gia' noto:** Riavvii della GMI; Pagamenti bloccati perche' la GMI non sente il Pi (avvio_gmi)

<a id="cg-011"></a>

### CG-011 · Dashboard: 37113 con chiave regolare (tolta); 21784 'missing' alla riaccensione senza rete; macchine senza centro

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-27
- **Macchine:** 24338, 28418, 33335, 37008, 77700011, 37108, 37109, 37110, 37117, 37118, 20451, 21786, 21784
- **Prove:** 37113: device_key_status 'ok' per il secondo giorno, quindi tolta dalla voce.
21784: device_key_status 'missing' nel report delle 09:46 di oggi, a uptime 80 s, con DNS che non risolve e clock_skew null.
33335: non compare nei dati.
Centro null su 24338, 28418, 37008, 37108, 37110, 37117, 37118, 20451 e 21786.
- **Ipotesi:** La chiave risulta mancante nei report fatti con la rete assente (come la 37113).
- **Proposta:** Dashboard/Maurizio:
- confermare lo stato della 33335;
- centro a 21786;
- marcare 'banco' le macchine di lab;
- ripulire 99999901.
Se la 21784 torna 'ok' con la rete, toglierla.
- **Gia' noto:** Profilo display auto / golden SD

<a id="cg-037"></a>

### CG-037 · Tornello 37141: PI_IP non applicato, 'eth0 non gestita da NetworkManager'

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 37141
- **Prove:** 30/11 alle 13:28: pi_ip_failed, to 192.168.9.99, from null, error 'eth0 non gestita da NetworkManager'. Nello stesso minuto reboot e app_restart. SLIM-4.20.200.
- **Ipotesi:** Sull'immagine del tornello eth0 e' configurata fuori da NetworkManager (es. dhcpcd), quindi il cambio IP dalla dashboard non puo' funzionare. Non e' il caso 'indirizzo occupato' della scheda: non va segnalato al proprietario. Non confermato.
- **Proposta:** Maurizio: verificare la configurazione di rete dell'SD del tornello; gestire il caso nel Pi o mostrare l'errore chiaro in dashboard.
- **Gia' noto:** IP del Raspberry (PI_IP, SLIM-4.20.195)

## In osservazione

<a id="cg-032"></a>

### CG-032 · 33957 (Carpi): nessun riavvio il 26/12, ma nessuna vendita

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-23 → 2026-12-25
- **Macchine:** 33957
- **Prove:** 26/12:
- nessun riavvio in giornata;
- accesa fino alle 20:18;
- nessuna transazione (ultima carta approvata il 24/12).
Oggi accensione normale alle 09:00 (uptime 138), avvio_app in 10 s, POS IDLE, schermata 20, tramogge 1,1,0.
Il 26/12 zero vendite anche su Tiburtino, Cinecittadue, Porta di Roma e Monza.
- **Ipotesi:** I riavvii del 25/12 erano uno stacco o un intervento. L'assenza di vendite del 26/12 e' probabilmente la chiusura del centro per Santo Stefano.
- **Proposta:** Richiudere se oggi ci sono vendite e nessun riavvio.
Se oggi resta a zero, chiedere a Carpi.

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

<a id="cg-012"></a>

### CG-012 · Codice 31: tre giorni senza casi, voce chiusa

- **Area:** pos · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-23
- **Macchine:** 24254, 28418, 33957, 24866, 29597, 23718, 58888999, 33089, 25356, 24349, 37113, 36805, 37115
- **Prove:** Nessun codice 31 il 24, 25 e 26/12.
Il 26/12 l'unico rifiuto bancario e' un codice 04 sulla 26087 alle 14:35.
Ultimo caso: 24349 il 23/12 alle 11:39 (3 tentativi).
- **Ipotesi:** Rifiuti dell'acquirer su carte o circuiti specifici, non un guasto dei terminali.
- **Proposta:** Chiusa. Riaprire se ricompare a gruppi.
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

<a id="cg-024"></a>

### CG-024 · 33326 (lab): il device e' tornato come 33335 con GMI programmata, voce chiusa

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-11-16 → 2026-12-17
- **Macchine:** 33326, 33335
- **Prove:** Device 27192bb4: offline dal 18/11 alle 10:50, avviso chiuso alle 11:17 del 17/12.
Dal 17/12 alle 11:11 riporta MHD 33335:
- GMI NCG 4.09 programmata via ST-Link;
- fw 4.21.03 alle 11:11, 4.21.05 alle 11:31, 4.21.06 alle 14:27;
- SLIM-4.21.18, uptime ~22 h.
- **Ipotesi:** Il loop RDY e' stato risolto in lab con l'ST-Link; la GMI ora e' quella della 33335.
- **Proposta:** Chiusa. Chiave e comandi pendenti in CG-011, ST-Link in CG-019, errore 101 in CG-033.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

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

<a id="cg-045"></a>

### CG-045 · 34600 (Cinecittadue): spenta tre notti di fila, il timer toglie corrente al Pi; voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-09 → 2026-12-25
- **Macchine:** 34600, 34601, 34602
- **Prove:** Nota N2: NIGHT_SHUTDOWN_ENABLED disattivato apposta il 18/12; fino al 23/12 il Pi non si e' mai spento.
23/12 alle 14:32: reboot a meta' giornata.
Notti:
- 23-24/12: 00:05-06:16;
- 24-25/12: 23:55-06:16;
- 25-26/12: ultimo report alle 00:05, riaccesa alle 06:16 (uptime 126, avvio_app in 10 s).
34601 accesa alle 07:12, 34602 alle 08:41.
- **Ipotesi:** Il 23/12 sul posto e' stato sistemato il timer o il cablaggio dell'alimentatore del Pi. Non e' un problema di NIGHT_SHUTDOWN.
- **Proposta:** Chiusa.
Se possibile, chiedere a Cinecittadue cosa e' stato fatto il 23/12.
La riattivazione di NIGHT_SHUTDOWN sulla 34600 la decide Maurizio.

<a id="cg-050"></a>

### CG-050 · 37113: carte di nuovo approvate il 20/12, voce chiusa

- **Area:** pos · **Gravita':** low · **Visto:** 2026-12-16 → 2026-12-19
- **Macchine:** 37113
- **Prove:** 20/12: 10 carte; card_activity ok 2, ko 4, annullate 4. Ultima approvata verso le 17:28.
Gli errori sono 'nessuna carta' (15:59, 16:48, 18:19) e un codice 31 (CG-012).
POS IDLE connesso.
- **Ipotesi:** I fallimenti del 19/12 erano clienti, non il lettore.
- **Proposta:** Chiusa. Codice 31 in CG-012, rete in CG-020.
- **Gia' noto:** POS: altri errori

<a id="cg-051"></a>

### CG-051 · Udine: riavvio di gruppo del 18/12 alle 18:18 non ripetuto, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-18 → 2026-12-18
- **Macchine:** 36804, 36805, 37111, 37112, 37113, 37114, 37115, 37116, 37119
- **Prove:** 19/12 e notte: nessun riavvio di gruppo a Udine.
Unico riavvio in giornata: la 37113 da sola (boot verso le 17:55), seguito in CG-018.
Accensioni di oggi singole, tra le 08:06 e le 09:03.
- **Ipotesi:** Interruzione di corrente isolata il 18/12.
- **Proposta:** Chiusa. Riaprire se si ripetono riavvii di gruppo in giornata.

<a id="cg-052"></a>

### CG-052 · 37109: terzo giorno senza errori seriali, voce chiusa

- **Area:** hardware · **Gravita':** low · **Visto:** 2026-12-20 → 2026-12-20
- **Macchine:** 37109
- **Prove:** Oggi fe 4, ne 0, ore 1 a uptime 5604 (il 20/12 fe 15405).
Accesa alle 08:18.
22/12: 32 transazioni, 26 approvate.
- **Ipotesi:** Disturbo limitato al 20/12 mattina.
- **Proposta:** Chiusa. Centro della 37109 ancora null (CG-011).
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata)

<a id="cg-053"></a>

### CG-053 · Tornello 37141 (Monza): due giorni senza gate_short_change, 46 su 48, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-20 → 2026-12-20
- **Macchine:** 37141
- **Prove:** Unico caso il 20/12 alle 17:27 (missing 100).
21/12: 23 su 23.
22-23/12: 48 transazioni, 46 approvate (27 cash, 21 carta), 1 codice 04, 1 annullata.
Nessun gate_short_change. Schermata 160.
- **Ipotesi:** Caso isolato o hopper rifornito.
- **Proposta:** Chiusa. Riaprire al prossimo gate_short_change.
- **Gia' noto:** MOD10 Tornello (gate_short_change)

<a id="cg-054"></a>

### CG-054 · Parma: 28416, 28417 e 32996 riaccese dal tecnico il 22/12 e regolari stamattina, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-21 → 2026-12-22
- **Macchine:** 28416, 32996, 28417
- **Prove:** 22/12, riaccensioni:
- 10:50 tutte e tre insieme (uptime 108-125 s);
- 11:28 28417 e 32996;
- 11:57 tutte e tre.
Menu tecnico sulla 28416 dalle 11:58 alle 12:17.
Vendite del 22/12:
- 28416: 5 su 5;
- 28417: 8 su 9;
- 32996: nessuna (seriale assente, CG-004).
Ultimi report tra le 22:45 e le 23:46.
Accensioni di oggi:
- 28417 alle 08:33;
- 28416 alle 08:46, schermata 70, tramogge 1,1,0;
- 32996 alle 09:05.
- **Ipotesi:** Il 21/12 la linea o il timer erano stati lasciati spenti. Il tecnico li ha sistemati il 22/12 in tarda mattinata.
- **Proposta:** Chiusa. Riaprire se si ripetono mancate accensioni di gruppo. Seriale della 32996 in CG-004.
- **Gia' noto:** Seriale assente al mattino (32996)
