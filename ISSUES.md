# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 09/12/2026 10:02. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 37109 e 24350 ancora senza carte approvate; 37109 con interruzione e riavvio stamattina; codici 90 su SLIM-200 (36805, 37114, 37113)

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-09
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416
- **Prove:** 08-09/12.
37109 (SLIM-200):
- 101 transazioni, 84 approvate, tutte cash;
- 17 carte: 7 'nessuna carta', 9 annullate, 1 interrupted (verso le 09:42 di oggi), 0 approvate (ultima approvata il 10/11);
- POS DISCONNECTED;
- avvisi get_advanced_config alle 23:32 e dalle 08:32 alle 09:02.
24350 (4.21.01):
- 16 transazioni: 10 cash ok, 6 carte (4 annullate, 2 'nessuna carta'), 0 approvate;
- 'Connection refused', down_s 39453 con uptime 2906 (ieri 39480/2893);
- avviso pos_error aperto alle 09:47.
37008 (lab): refused, down_s 5519, pari al riavvio dell'app delle 08:27 (4.21.10).
20451: offline.
Codici 90 senza nota (SLIM-200):
- 36805 alle 13:20;
- 37114 alle 15:10, approvata 5 s dopo;
- 37113 oggi alle 09:45, approvata alle 09:49.
28416: nessuna nuova perdita di collegamento; 4 carte con 0 approvate (3 'nessuna carta', 1 annullata).
29598: avviso 'get_advanced_config non riuscito (timeout)' dalle 16:17 alle 00:32.
- **Ipotesi:** 24350, 37008 e 20451: il terminale rifiuta il TCP (POS spento o sessione bloccata), non il Pi. 37109: il POS non risponde e la SLIM-200 offre la carta lo stesso. I codici 90 della 200 sono il caso noto 'il primo fallisce, il secondo va', corretto dalla 208. down_s della 24350: sembra contato da un istante verso le 23:00 della sera prima, conservato tra i riavvii. Non confermato.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350, controllare IP e porta ECR.
Udine: spegnere e riaccendere il POS della 37109.
Lab: POS di 37008 e 20451.
Maurizio:
- merge di 208+ su mod5;
- nascondere la carta quando il POS e' in errore;
- verificare da dove parte down_s dopo un riavvio.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): 32996 e 25158 anche stamattina, recuperate; 37116 pulita da 7 giorni

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-09
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** 09/12:
- 32996 (BG03ER1N): reboot alle 09:04 (uptime 113), serial_missing not_enumerated ed eccezione ttyUSB0; reboot alle 09:08 (uptime 50), serial_recovery alle 09:09;
- 25158 (BG03ES5F): reboot alle 09:22 (uptime 113), serial_missing; reboot alle 09:26 (uptime 55), recovery alle 09:27.
Nella diagnosi USB c'e' solo il touch ILITEK su 1-1.2, il FTDI non c'e'.
Vendite del 08/12: 32996 13 su 16, 25158 25 su 28.
Nessun recovery_exhausted.
37116 (BG03ER0O): accesa alle 08:53 senza errori, settimo giorno pulito.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Si presenta a ogni accensione. Non confermato.
- **Proposta:** Campo Parma: cavo AL05 su 32996 e 25158.
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio):
- riavvio anticipato;
- uhubctl;
- TX della GMI in high-Z;
- a recupero esaurito, avviso critico e reset della GMI.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione del Raspberry: 24349 11 episodi ieri, 37119 10 episodi e di nuovo stamattina; nuova 0x50000 sulla 25356

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-09
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356
- **Prove:** Orari locali, dagli avvisi.
24349, 11 episodi di ADESSO il 08/12: 10:32, 11:47, 12:32, 13:17-14:47, 15:17-15:32, 16:02, 17:02, 18:32, 19:17-19:32, 20:32, 21:17. Ultimo dato 0x50000; 8 vendite su 8.
37119:
- 10 episodi il 08/12: 09:47, 10:32-13:17, 14:32-15:02, 15:32, 16:17-16:32, 18:02, 20:47, 21:17-21:32, 22:32, 23:47-00:32;
- nessun riavvio a meta' giornata;
- oggi accesa alle 08:45, ADESSO dalle 09:02 alle 09:32, ora 0x50000;
- 17 vendite su 17.
25356: 0x50000 per tutto ieri e di nuovo dopo l'accensione delle 06:51 (uptime 75).
37111: 0x50000 con uptime 579216 (~6,7 giorni).
24350: 0x50000 (uptime 2906).
20451 (0x50000) e 24254 (0x50005): offline.
- **Ipotesi:** Alimentatori o cavi del Pi insufficienti su 37119 e 24349. 25356 e 37111 danno sottotensione in esercizio o all'avvio, da tenere d'occhio. Non confermato.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 37119 (Udine), urgente;
2. 24349 (Parma);
3. 24254;
4. 37111 e 25356, da tenere d'occhio;
5. 24338 e 20451 (lab).
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): quattordicesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-09
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 20133 min.
Aprilia accese oggi: 24866 alle 05:42, 29598 alle 06:46, 29597 alle 06:53, 26087 alle 07:30.
Vendite del 08/12:
- 26087: 16 su 17;
- 29598: 13 su 13;
- 24866: 9 su 9;
- 29597: 7 su 7.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 di nuovo offline dalle 20:53; 37113 a buchi e offline dalle 09:10; DNS a meta' mattina anche ad Aprilia

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-09
- **Macchine:** 21784, 37113, 33957, 24349, 29597, 29598
- **Prove:** 21784, 08/12:
- accesa verso le 10:07; reboot segnalato alle 11:45 (uptime 5867) insieme a update_failed DNS;
- update_failed porta 443 alle 12:12, 15:10 e 20:38, DNS alle 17:31, tutti rientrati;
- avviso 'aggiornamenti falliti' alle 12:17;
- buco dalle 16:25 alle 17:32;
- ultimo report alle 20:53, oggi offline da 786 min.
37113:
- offline 13:59-18:02, 19:40-20:02, 19:58-22:47 e 23:39-04:52;
- update_failed alle 22:46 (2), 23:39, 04:52, 07:31 e 09:10;
- ultimo report alle 09:10.
29597 e 29598: update_failed DNS, rientrati (CG-043).
33957: DNS alle 16:41, rientrato.
- **Ipotesi:** Connettivita' LTE instabile (SIM, router o antenna) su 21784 e 37113. 21784 e 29597 sono rientrate nello stesso minuto (11:45) da siti diversi: forse un problema DNS/operatore comune. Non confermato.
- **Proposta:** Campo Tiburtino: SIM, antenna e router della 21784; verificare se e' accesa.
Udine: router e SIM della 37113.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): non ancora accesa alle 10:00 (timer verso le 10:25), 11 episodi di sottotensione ieri

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-09
- **Macchine:** 24349
- **Prove:** 08/12:
- reboot alle 10:26 (uptime 133), sesto giorno alla stessa ora;
- avvio_app, sblocco in 10 s;
- 8 vendite su 8 tra le 11:22 e le 20:08 (2 carte);
- 11 episodi di sottotensione ADESSO tra le 10:32 e le 21:17;
- ultimo report alle 22:46.
Oggi alle 10:00 offline da 674 min; le altre Parma accese tra le 08:26 e le 09:22.
Ultimo stato: mod 2, schermata 71, tramogge 1,0,0.
- **Ipotesi:** Timer impostato verso le 10:23, piu' alimentatore del Pi debole (CG-005). Non confermato.
- **Proposta:** Campo Parma:
1. orario del timer;
2. alimentatore e cavo del Pi;
3. tramoggia 2 e mod 2.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: codice 20 su tutte le carte (16 ieri), nessuna carta approvata dal 20/11

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-08
- **Macchine:** 21784
- **Prove:** 08/12: 16 carte in codice 20 'POS non configurato', alle 16:56-16:57 (6) e alle 19:18-19:20 (10); 1 annullata; 11 vendite cash approvate.
Ultima carta approvata il 20/11 (esito recuperato con H).
Ultimo dato: POS IDLE connesso, terminale 58127169, TID 75501208, senza elenco acquirer. Macchina offline dalle 20:53.
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer (nel payload manca la lista acquirer, presente sulle altre), forse per i cali di rete (CG-020) o per il doppio uso MDB/P95. Non confermato.
- **Proposta:** Hardware/POS: verificare configurazione e acquirer del terminale 58127169 e fare una carta di prova sul posto.
Maurizio: nascondere la carta dopo un codice 20.
- **Gia' noto:** POS: altri errori

<a id="cg-041"></a>

### CG-041 · 25355 (Tiburtino, fw 4.20.93): transazione card_mdb del 04/12 su macchina solo POS, da verificare; quattro giorni puliti

- **Area:** pos · **Gravita':** high · **Visto:** 2026-12-04 → 2026-12-04
- **Macchine:** 25355
- **Prove:** 04/12: 6 transazioni, tutte approvate (cash 3, card_p95 2, card_mdb 1). MOD12, chl_mode 4, MDB agli indirizzi 10 e 60 init=false.
Nessuna card_mdb nei giorni dopo:
- 05/12: 15 transazioni;
- 06/12: 12;
- 07/12: 2;
- 08/12: 4 (3 cash approvate, 1 carta 'nessuna carta').
Mancano ancora importi ed extra.source della riga del 04/12.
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

### CG-014 · Tramogge: 33180 secondo giorno senza vendite (mod 2, tramogge 0,0,0); 24349 e il lab sulla 71

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-09
- **Macchine:** 24349, 24338, 37008, 33180, 20451
- **Prove:** 33180:
- mod 2, schermata 41, tramogge 0,0,0;
- chl_mode 0, pos-engine inactive;
- nessuna transazione nelle 24 h, secondo giorno di fila;
- accesa alle 08:12, regolare.
24349: ultimo dato mod 2, schermata 71, tramogge 1,0,0; 8 vendite su 8 il 08/12.
Lab: 37008 e 24338 sulla 71 con 1,0,0.
37141 (tornello): tramogge 1,0,0, nessun gate_short_change.
25254: sulla 70 per il secondo giorno.
- **Ipotesi:** 33180: macchina ferma o senza tramogge; la mod 2 forse non voluta. Non confermato.
- **Proposta:** Campo Tiburtino: 33180, verificare tramogge, mod 2 e motivo delle 0 vendite.
Campo Parma: tramoggia 2 della 24349.
Lab: tramogge di 37008 e 24338.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: ore crescono ancora su 24338 (95), 37008 (113), 28418 (99) e 37111 (190); 28418 fe 39, ne 54

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-09
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597
- **Prove:** Oggi, tra parentesi ieri:
- 24338 (fw 4.21.03): ore 95 (44);
- 37008 (4.21.03): fe 0, ore 113 (74); Pi brk 5;
- 28418 (4.21.03): fe 39 (29), ne 54 (34), ore 99 (62);
- 37111 (4.21.01): ore 190 (158);
- 37141: ore 15 (3);
- 29598: ne 225 a uptime 11060 (ieri 188 a 11016);
- 29597: fe 6, ne 2, ore 5, azzerati dal riavvio (ieri 19/4/45).
I riavvii dell'app per la 4.21.10 non azzerano i contatori GMI.
- **Ipotesi:** Gli ore crescono di ~30-50 al giorno con il tempo di accensione: causa nel carico o nell'interrupt UART lato GMI. Sulla 28418 la linea e' disturbata. Sulla 29598 gli ne nascono all'accensione. Non confermato.
- **Proposta:** Maurizio:
- origine degli ore lato GMI;
- contatori come delta giornaliero.
Lab: cavo e test 8.4 della 28418.
Campo Aprilia: test 8.4 su 29598 e 29597.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-018"></a>

### CG-018 · 371xx/Udine/lab: 37109 con blocco e riavvio stamattina; 37113 accesa alle 04:48 per l'ottava mattina; 37119 senza riavvii in giornata

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-09 → 2026-12-09
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** 37109:
- accesa alle 08:18 (uptime 139);
- gmi_hostlink locked alle 09:21, unlocked alle 09:22, senza riavvio;
- carta interrupted verso le 09:42, poi reboot alle 09:44 (uptime 65);
- ora schermata 98; 101 transazioni, 84 cash approvate; centro null.
37113: reboot alle 04:52 (uptime 231, accesa verso le 04:48), ottava mattina; offline dalle 09:10.
37119: accesa alle 08:45, nessun riavvio in giornata il 08/12.
Udine accese tra le 08:06 (37115) e le 09:03 (36805).
Vendite del 08/12:
- 36805: 25 su 28;
- 37114: 18 su 19;
- 37112: 18 su 18;
- 37119: 17 su 17;
- 36804: 16 su 16;
- 37113: 11 su 18;
- 37111: 10 su 10;
- 37116: 8 su 8;
- 37115: 4 su 4.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 33326 e 23718 dal 18/11.
- **Ipotesi:** 37113: qualcosa la riaccende verso le 04:50. 37109: in esercizio in un sito non registrato, con POS che non risponde; il riavvio delle 09:44 dopo il pagamento interrotto puo' essere un intervento o uno spegnimento. Non confermato.
- **Proposta:** Udine:
- 37113: timer e linea;
- 37109: dove si trova, POS, e cosa e' successo alle 09:44;
- 37119: alimentatore (CG-005).
Dashboard: centro alla 37109.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati (repo_healed)

<a id="cg-019"></a>

### CG-019 · ST-Link fallisce con 'unknown state when halt was requested' al primo tentativo (Tiburtino); sulla 20451 riuscito al primo colpo

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-10 → 2026-12-03
- **Macchine:** 58547455, 54124120, 1470000, 33089, 25254, 25355, 25356, 25357, 20451
- **Prove:** 12/11, GMI NCG 4.09 senza bootloader:
- 33089: 5 fallimenti, riuscito alle 16:35;
- 25355: fallimenti tra le 14:28 e le 17:24, riuscito alle 17:35;
- 25254: fallito, poi flash via seriale;
- 25357 e 25356: riusciti al secondo tentativo.
03/12, 20451 (NCG 4.05, no_bootloader): gmi_mute alle 11:20; stlink_program legacy full con 4.20.100 riuscito alle 11:25 al primo tentativo (3,17 V, bootloader V2); fw_change 4.05 -> 4.20.100 alle 11:28.
- **Ipotesi:** L'halt fallisce su alcune GMI col firmware NCG 4.09 in esecuzione. Con la 4.05 della 20451 non e' successo. Non confermato.
- **Proposta:** Maurizio:
- connect-under-reset (reset_config srst) e un secondo tentativo automatico dopo 'unknown state';
- se dopo il fallimento la GMI risponde RDY, passare subito al flash seriale.
- **Gia' noto:** GMI 'muta' / NCG senza bootloader (menu 9.5 ST-Link)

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

<a id="cg-011"></a>

### CG-011 · Dashboard: centro assegnato a 36804, 37111, 37112, 37119 (Udine) e 37141 (Monza); restano 11 macchine senza centro

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-07
- **Macchine:** 24338, 28418, 33326, 37008, 77700011, 37108, 37109, 37110, 37117, 37118, 20451
- **Prove:** Oggi con centro:
- 36804, 37111, 37112, 37119: CITTA' FIERA UDINE;
- 37141: C.C. RONDO' DEI PINI MONZA.
Ancora centro null:
- 24338, 28418, 33326, 37008, 77700011;
- 37108, 37109, 37110, 37117, 37118;
- 20451.
'mismatch' resta sulla 33326 (offline); 'missing' sul Pi senza MHD.
- **Ipotesi:** Registro in corso di aggiornamento con le destinazioni.
- **Proposta:** Dashboard/Maurizio:
- assegnare il centro alla 37109, che vende, e marcare 'banco' le macchine di lab;
- escludere banco e lab da conteggio e avvisi;
- ripulire 99999901 e il Pi senza MHD.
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

### CG-042 · Tornello 37141 a Monza: 110 transazioni ieri, acceso ininterrottamente dal 07/12 alle 17:34

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-07 → 2026-12-09
- **Macchine:** 37141
- **Prove:** 08/12 tra le 10:18 e le 19:52:
- 110 transazioni, 107 approvate (87 cash, 23 card_p95);
- 2 annullate, 1 'nessuna carta';
- nessun codice 90 e nessun gate_short_change.
Uptime 145520 (~40 h): non spento la notte, nessun riavvio dal 07/12 alle 17:34.
Tramogge 1,0,0; ore 15.
Branch mod5, SLIM-4.20.200, fw 4.20.93.
- **Ipotesi:** Il tornello resta alimentato 24 h. Il riavvio del 07/12 era uno stacco o un intervento. Non confermato. Il branch mod5 per un tornello resta da confermare.
- **Proposta:** Maurizio:
- confermare produzione e branch (mod5 o mod10);
- aggiornare la scheda di conoscenza sul tornello.
Campo Monza: chiedere cosa e' successo il 07/12 alle 17:34.
- **Gia' noto:** MOD10 Tornello (scivolo a pagamento)

## In osservazione

<a id="cg-036"></a>

### CG-036 · 28418: flash 4.21.03 regge, ma linea ancora disturbata (fe 39, ne 54)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-09
- **Macchine:** 28418
- **Prove:** fe 39, ne 54, ore 99 (ieri 29/34/62).
Sulla 37008, stesso fw 4.21.03, fe 0 e ne 0.
Passaggio a SLIM-4.21.10 alle 08:33 senza flash della GMI e senza gmi_flash_attempt_failed.
Test 8.4 KO del 24/11.
- **Ipotesi:** Linea della 28418 disturbata; i flash per ora reggono. Non confermato.
- **Proposta:** Lab: cambiare il cavo, fare il test 8.4 e annotare il colore della GMI.
Chiudere quando fe e ne restano bassi dopo un flash.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-043"></a>

### CG-043 · Aprilia: 29597 accesa tardi l'08/12 (09:39, rete dalle 11:45), 29598 riavviata alle 14:10 e senza rete fino alle 16:12; oggi regolari

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-08 → 2026-12-08
- **Macchine:** 29597, 29598
- **Prove:** 29597:
- reboot segnalato l'08/12 alle 11:45 con uptime 7559, quindi accesa verso le 09:39 invece delle 06:53;
- update_failed DNS (3 fallimenti) e update_recovered alle 11:45;
- 7 vendite su 7;
- oggi accesa alle 06:53, throttled 0x0.
29598:
- reboot segnalato alle 16:12 con uptime 7305, quindi riavvio verso le 14:10 (era accesa dalle 06:46);
- ultimo report alle 14:03, update_failed DNS e due coppie gmi_hostlink lock/unlock alle 16:12;
- 13 vendite su 13;
- oggi accesa alle 06:46.
26087 e 24866 senza anomalie.
- **Ipotesi:** Interruzioni di corrente o di linea ad Aprilia, piu' rete LTE assente per circa 2 h dopo la ripartenza. Nei dati non ci sono segni di guasto delle macchine. Non confermato.
- **Proposta:** Campo Aprilia: chiedere se l'08/12 ci sono stati stacchi (mattina e verso le 14:10) e controllare i router.
Chiudere se non si ripete entro il 11/12.

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: secondo blocco senza riavvio sulla 37109 (09/12 alle 09:21, SLIM-200); le accensioni sono tutte avvio_app

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-12 → 2026-12-09
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119, 33089, 33180, 24349, 37109
- **Prove:** 09/12, 37109: locked alle 09:21, unlocked alle 09:22, senza reboot (SLIM-200, causa non disponibile); acceso alle 08:18. Gia' successo il 07/12 alle 10:03. POS della 37109 in errore get_advanced_config in quelle ore.
Accensioni con release >= 211: tutte avvio_app, sblocco in 9-11 s (36842 con pi_tx_gap 21,7 s).
Aprilia, 08/12: 29597 (11:45) e 29598 (16:12, due coppie lock/unlock) insieme ai reboot.
Nessun 'linea' ne' 'pi_fermo'.
- **Ipotesi:** La protezione funziona. Il blocco ripetuto solo sulla 37109, che ha il POS che non risponde, fa pensare a uno stallo del main loop della 200 durante le letture POS (come CG-039). Non confermato.
- **Proposta:** Osservazione prorogata al 12/12.
Maurizio:
- verificare se pos-engine o cashless_info sulla 200 possono bloccare il main loop per 20 s;
- la 208+/211 su mod5 darebbe la causa;
- classificare 'flash' se c'e' un fw_change nei 60 s precedenti.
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
