# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 05/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 24350 senza carte approvate ieri (7 annullate) e 'refused' oggi; 37008 e 37109 in timeout; codici 90 sulle SLIM-200

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-05
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37141, 37113, 21784, 37111, 37112, 37115, 37116, 24338, 24349
- **Prove:** 24350 (4.21.01), 04/12:
- 8 tentativi carta: 7 annullati e 1 timeout alle 13:50, 0 approvati; 5 vendite cash;
- avviso pos_error (timeout get_advanced_config) dalle 09:17 alle 23:32.
24350, oggi:
- dalle 09:12 DISCONNECTED 'Connection refused';
- down_s 39469 con uptime 2889. Ieri down_s era 39448: il contatore riparte ogni mattina da circa lo stesso valore, include la notte e non e' affidabile.
37008 (lab): 'refused', down_s 161120; 9 vendite cash.
37109 (rientrata stanotte): DISCONNECTED, timeout get_advanced_config dalle 01:17.
20451: offline dal 03/12 23:25.
Codici 90 senza nota di riattivazione, tutti su SLIM-200:
- 37114 alle 10:50;
- 36805 alle 11:44;
- 36804 alle 16:18, carta approvata 12 s dopo;
- 37141 alle 16:25.
37119: pos_error get_advanced_config dalle 14:32 alle 00:32; alle 18:29 "Operazione 'activate' gia' in corso", poi annullata. Ultima carta approvata alle 15:03.
- **Ipotesi:** Su 24350, 37008 e 20451 il terminale rifiuta il TCP (servizio ECR, IP/porta o POS spento): problema del terminale o della rete, non del Pi. Sulle SLIM-200 i codici 90 sono il comportamento noto 'il primo fallisce', corretto dalla 208. down_s calcolato da un istante salvato prima dello spegnimento. Non confermato.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350, controllare IP e porta ECR.
Lab: POS della 37008 e della 20451.
Udine o lab: configurare il POS della 37109.
Maurizio:
- merge di 208+ su mod5;
- down_s calcolato dal boot o con la notte esclusa.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-005"></a>

### CG-005 · Sottotensione del Raspberry: 24349 sei episodi ieri; 33089 e 37119 a 0x50000 dopo il boot

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-05
- **Macchine:** 24349, 24254, 24338, 37119, 33089, 20451, 24350, 26087, 23718, 36804, 29597
- **Prove:** 24349, 04/12: undervoltage_now (0xd0005) alle 13:32, 14:32, 18:02-19:02, 19:32-19:47, 21:02-21:47 e 22:32 (ora italiana); ultimo dato 0xd0000.
33089: 0x50000 dopo il boot delle 07:57, secondo giorno di fila.
37119: 0x50000 oggi (ieri sera 0x0).
24338 (lab): 0x50000, uptime 1463075 s.
20451: offline, ultimo dato 0x50000.
24254: offline, ultimo dato 0x50005.
- **Ipotesi:** Alimentatori o cavi del Pi deboli su 24349, 24254 e 24338. 33089 e 37119 hanno sottotensione all'avvio ripetuta. Non confermato.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 24349;
2. 24254;
3. 24338 (lab);
4. 20451 prima del campo;
5. 33089;
6. 37119 se 0x50000 continua.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): decima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-05
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 14373 min.
Le altre Aprilia accese stamattina: 24866 alle 05:42, 29598 alle 06:45, 29597 alle 06:53, 26087 alle 07:30.
Ieri vendite: 26087 9/9, 29597 8/8, 24866 6/6, 29598 3/4.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 oggi trasmette subito, ieri 2 ore muta; 37113 a singhiozzo con porta 443 irraggiungibile

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-05
- **Macchine:** 21784, 37113, 33090, 24349
- **Prove:** 21784, 04/12:
- primo report alle 11:37 con uptime 7934 s: il Pi era acceso dalle ~09:25 ma muto per oltre 2 ore;
- buchi di report dalle 14:42 e dalle 18:21;
- ultimo report alle 19:47;
- update_failed (DNS e porta 443) alle 11:37, 14:12 e 17:01, tutti rientrati;
- 2 vendite cash (11:15, 14:12).
21784, oggi: reboot alle 09:15 (uptime 360) con report subito; update_failed DNS rientrato. Ultimo report alle 09:25, RSSI -61.
37113:
- ultimi report prima dei buchi alle 18:30, 20:49, 22:25, 23:43, 05:36 e 08:43;
- update_failed (porta 443 o DNS) alle 16:32, 18:08, 22:25, 23:04, 23:24, 07:36, 08:03 e 08:43; RSSI -70.
33957: un DNS fallito alle 16:09, rientrato.
- **Ipotesi:** Connettivita' LTE instabile (SIM, router o antenna) su 21784 e 37113. La macchina e' accesa ma non raggiunge internet, e per la 21784 la 'mancata accensione' era mancanza di rete. Non confermato.
- **Proposta:** Campo Tiburtino: SIM, antenna e router della 21784.
Udine: router e SIM della 37113.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): si accende alle 10:25 da due giorni (forse timer), sottotensione ripetuta, oggi ancora spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-05
- **Macchine:** 24349
- **Prove:** 04/12:
- reboot alle 10:25 (uptime 136), come il 03/12 (10:25, uptime 133);
- gmi_hostlink avvio_app, sblocco in 11 s;
- 5 transazioni tra le 13:26 e le 16:51: 4 approvate (2 carta, 3 cash), 1 annullata;
- sottotensione ADESSO in 6 episodi tra le 13:32 e le 22:32;
- ultimo report alle 22:58.
Oggi alle 10:00 offline da 661 min; le altre Parma accese tra le 08:26 e le 09:22.
Ultimo stato: mod 2, schermata 71, tramogge 1,0,0.
- **Ipotesi:** Due accensioni alla stessa ora con uptime di ~2 minuti indicano un timer impostato verso le 10:23 piu' che un'accensione a mano. A questo si aggiunge l'alimentatore del Pi debole. Non confermato: va verificato se oggi riparte verso le 10:25.
- **Proposta:** Campo Parma:
1. controllare l'orario del timer della 24349;
2. sostituire alimentatore e cavo del Pi;
3. tramoggia 2 e mod 2;
4. vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: codice 20 su tutte le carte, nessuna carta approvata dal 20/11

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-11-30
- **Macchine:** 21784
- **Prove:** 30/11:
- 2 carte in codice 20 'POS non configurato' alle 18:10;
- 1 vendita cash alle 16:37.
Ultima carta approvata il 20/11.
Ora POS IDLE e connesso, terminale 58127169, TID 75501208, MDB init.
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer, forse per i cali di rete (CG-020) o per il doppio uso MDB/P95. Non confermato.
- **Proposta:** Hardware/POS: verificare configurazione e acquirer del terminale 58127169 e fare una carta di prova sul posto.
Maurizio: nascondere la carta dopo un codice 20.
- **Gia' noto:** POS: altri errori

<a id="cg-041"></a>

### CG-041 · 25355 (Tiburtino, fw 4.20.93): transazione card_mdb su una macchina solo POS, possibile credito sbagliato

- **Area:** pos · **Gravita':** high · **Visto:** 2026-12-04 → 2026-12-04
- **Macchine:** 25355
- **Prove:** 04/12, transazioni della 25355 tra le 13:10 e le 18:40: 6, tutte approvate (cash 3, card_p95 2, card_mdb 1).
La macchina e' in MOD12 con chl_mode 4 (POS P95). I lettori MDB agli indirizzi 10 e 60 risultano init=false. Ha fw 4.20.93 e SLIM-4.20.200, quindi niente controllo del checksum e niente evento money_mismatch.
Nei dati mancano ora, importi ed extra.source della riga.
Stesso centro della 33089 (caso del 21/11).
- **Ipotesi:** Possibile ripetizione del caso 33089: comando di credito della GMI letto senza checksum, registrato come pagamento MDB con source gmi. Non confermato finche' non si legge la riga.
- **Proposta:** Maurizio, oggi:
- leggere la riga card_mdb della 25355 (extra.source, pagato, consegnato) e la carta P95 vicina;
- se source = gmi, quantificare il danno e controllare le altre macchine mod5 con fw <= 4.20.100;
- portare 4.20.101+/SLIM-212+ su mod5.
Campo Tiburtino: contatori e SPARK della 25355.
- **Gia' noto:** Credito sbagliato dalla GMI: money_mismatch (riga card_mdb con source gmi su chl_mode 3/4)

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente all'accensione, cavi BG03E: 32996 e 25158 ogni mattina, 37116 pulita da 3 giorni

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-01 → 2026-12-05
- **Macchine:** 25158, 32996, 37116, 77700011
- **Prove:** 05/12, SLIM-4.21.01:
- 32996 (BG03ER1N): 09:03 serial_missing not_enumerated ed eccezione ttyUSB0; reboot alle 09:07 (uptime 55); 09:08 serial_recovery e sblocco in 10 s.
- 25158 (BG03ES5F): 09:22 serial_missing ed eccezione; reboot alle 09:26 (uptime 55); 09:27 serial_recovery.
Sul bus USB solo hub, ethernet e ILITEK.
37116 (BG03ER0O): accesa alle 08:52 senza errore, terzo giorno pulito.
Ieri 25158 con 8 vendite su 8 e 32996 con 4 su 4.
- **Ipotesi:** Lotto FT232R BG03E e/o alimentazione a ritroso dalla GMI. Non confermato.
- **Proposta:** Campo Parma: cavo AL05 sulla 25158 (prova di scambio).
Udine: sostituire comunque il BG03ER0O della 37116.
Pi (prossimo rilascio): riavvio anticipato a 30-40 s, uhubctl, TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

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

### CG-014 · Tramogge: sulla 71 28416, 24349 (Parma) e 24866 (Aprilia), ora anche 37008; 33180 sempre in mod 2

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-05
- **Macchine:** 28416, 24349, 24866, 24338, 37008, 33180, 24350, 28417, 20451
- **Prove:** Sulla 71 con tramogge 1,0,0:
- 28416, terzo giorno, 1 vendita cash ieri;
- 24866, 6 vendite cash;
- 24349 (ultimo dato, mod 2);
- 24338 (lab);
- 37008 (lab, prima 73 con 0,0,0), 9 vendite cash.
24350 e 28417 sulla 70 con 1,1,0.
33180: mod 2, schermata 40, pos-engine inactive, tramogge 1,0,0; 8 vendite cash ieri.
20451 offline (tramogge svuotate apposta il 03/12).
- **Ipotesi:** Tramoggia 2 vuota o che non risponde su 28416, 24349 e 24866. Non confermato.
- **Proposta:** Campo Parma: tramoggia 2 di 28416 e 24349.
Campo Aprilia: tramoggia 2 della 24866.
Campo Tiburtino: chiedere se la mod 2 della 33180 e' voluta.
Lab: tramogge 37008.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: ore che crescono con fe=0 su 37008 e 24338; 28418 fe 69; 37111 brk/frame lato Pi; 29598 ne all'accensione

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-05
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 20451
- **Prove:** ore con fe=0 (fw 4.21.01):
- 37008: 122 (ieri 84), uptime 349712;
- 24338: 105 (ieri 70).
37111: ore 24 dopo il riavvio della GMI delle 15:19 (ieri 64); sul Pi pi_uart brk 117, frame 43.
28418: fe 69, ne 16, ore 53 (ieri 44, 6, 22) a uptime 160629; test 8.4 KO del 24/11.
29598: ne 265 a uptime 11024 (ieri 226).
37141: ore 25.
20451: offline (fe 25, ore 21).
- **Ipotesi:** Gli ore con fe=0 crescono col tempo di accensione sul fw 4.21.x: effetto del firmware o del carico, non della linea. Su 37111 brk e frame sono probabilmente dovuti al riavvio della GMI. Sulla 28418 la linea e' disturbata in modo crescente. Non confermato.
- **Proposta:** Maurizio:
- origine degli ore sul fw 4.21;
- contatori come delta giornaliero;
- verificare se il reset della GMI genera brk sul Pi.
Lab: cavo e test 8.4 della 28418.
Campo Aprilia: test 8.4 sulla 29598.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-018"></a>

### CG-018 · 371xx/Udine/lab: 37109 tornata online stanotte, 37113 riaccesa alle 04:50 (quarta mattina), giro sulle GMI ieri pomeriggio

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-09 → 2026-12-05
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** 37109: offline dal 20/11, tornata il 05/12 verso le 01:00.
- Reboot alle 01:08, 02:13 e 08:19 (uptime 137-143).
- 3 vendite cash tra le 02:14 e le 09:34.
- POS scollegato, centro null.
37113: offline dalle 23:43, reboot alle 04:50 (uptime 144), di nuovo offline dalle 08:43.
Udine accese tra le 08:07 e le 09:03.
Ieri dalle 12:04 alle 15:35, gmi_hostlink a turno: 37113, 37114, 36804, 37119 (piu' 2 reboot del Pi alle 14:08 e 14:12), 37116, 37112, 36805, 37111 e 37115.
Vendite di ieri:
- 37114: 22 su 23;
- 36804: 15 su 16;
- 37112: 10 su 10;
- 37113: 10 su 10;
- 37115: 8 su 8;
- 36805: 6 su 7;
- 37116: 5 su 5;
- 37119: 3 su 6;
- 37111: 3 su 3.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 33326 e 23718 dal 18/11.
- **Ipotesi:** Ieri un tecnico e' passato su tutte le macchine, una per volta. La 37109 e' stata riaccesa di notte, forse un'installazione. Qualcosa riaccende la 37113 verso le 04:50. Non confermato.
- **Proposta:** Udine:
- chiedere cosa e' stato fatto ieri tra le 12 e le 15:35;
- 37113: timer e linea;
- 37109: dove si trova e configurazione del POS.
Dashboard: togliere i vecchi ID.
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

### CG-011 · Dashboard: centro null su 16 macchine, nuova 20451

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-04
- **Macchine:** 24338, 28418, 33326, 37008, 36804, 77700011, 37108, 37109, 37110, 37111, 37112, 37117, 37118, 37119, 37141, 20451
- **Prove:** 03/12 alle 11:19: first_seen 20451 (hostname CG-7D135615), device_key_enrolled alle 11:20, centro null.
'mismatch' resta sulla 33326 (offline); 'missing' sul Pi senza MHD.
Centro ancora null su:
- 24338, 28418, 33326, 37008, 36804, 77700011;
- 37108-37112, 37117-37119;
- 37141 e 20451.
- **Ipotesi:** Registro in corso di aggiornamento con le destinazioni.
- **Proposta:** Dashboard/Maurizio:
- assegnare il centro o marcare 'banco' le restanti, 20451 compresa;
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

### CG-040 · Release piu' nuova del branch seguito: Parma 4.21.01 su mod12, 33957 4.21.01 e 20451 SLIM-210 su mod5

- **Area:** pi · **Gravita':** low · **Visto:** 2026-12-03 → 2026-12-04
- **Macchine:** 24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 36842, 33957, 20451
- **Prove:** Repo e release non coincidono:
- Parma: branch mod12, git_commit acdd916 (lo stesso delle Aprilia con SLIM-4.20.199), app 4.21.01 e fw 4.21.01;
- 33957: mod5, commit f9b4cf3 (lo stesso delle mod5 con SLIM-4.20.200), app 4.21.01;
- 20451: mod5, commit f9b4cf3, app SLIM-4.20.210 (dalla golden).
Nessun update_failed su queste macchine.
- **Ipotesi:** Il gitpuller non torna indietro di versione, quindi le macchine restano sulla release piu' nuova finche' il branch non la supera. E' il caso inverso di quello segnalato dalla scheda (repo avanti, release indietro). Non confermato che sia voluto.
- **Proposta:** Maurizio:
- confermare che e' voluto;
- fare presto il merge di 4.21.x su mod12/mod5 per riallineare;
- in dashboard, segnalare app_version diversa dalla release del commit.

## In osservazione

<a id="cg-034"></a>

### CG-034 · GMI muta all'accensione: 37115 e 28419 regolari per il terzo giorno

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-12-02
- **Macchine:** 37115, 28419
- **Prove:** 37115:
- oggi accesa alle 08:07, nessun gmi_mute;
- ieri 8 vendite su 8; blocco gmi_hostlink alle 15:34-15:35 durante il giro di Udine (CG-022).
28419: accesa alle 08:50 (avvio_app, 11 s), 3 vendite su 3 ieri.
- **Ipotesi:** Intervento sul posto a Udine il 02/12; causa non nota.
- **Proposta:** Chiudere se fino a lunedi' 07/12 non ricompare gmi_mute.
- **Gia' noto:** GMI 'muta' / errore 97

<a id="cg-036"></a>

### CG-036 · 28418: flash 4.21.x riusciti, ma errori di linea in aumento

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 28418
- **Prove:** 30/11: attempt 0 fallito su 4.20.102 (addr 0x0801FF00) e su 4.20.103 (handshake).
02/12 e 03/12: 4.21.0 e 4.21.01 riusciti al primo colpo.
Oggi: fe 69, ne 16, ore 53 (ieri 44, 6, 22), uptime 160629.
Ieri menu tecnico aperto alle 13:11-13:12.
- **Ipotesi:** Linea della 28418 disturbata in modo crescente: rischio per il prossimo flash. Non confermato.
- **Proposta:** Lab: cambiare il cavo, fare il test 8.4 e annotare il colore della GMI prima del prossimo aggiornamento.
Chiudere dopo un altro flash riuscito con fe stabile.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: ieri avvio_gmi e blocchi brevi in sequenza a Udine (intervento), nessun 'linea' ne' 'pi_fermo'

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-12 → 2026-12-04
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119
- **Prove:** Nessun 'linea' ne' 'pi_fermo' nelle 24 h.
04/12, avvio_gmi senza fw_change:
- 37112 alle 14:38 (gmi_boot_ago 42 s, sblocco in 20 s);
- 37111 alle 15:19 (gmi_boot_ago 34 s, sblocco in 13 s, last_rx '#FDT0 0 0 0 0 0').
Sulle SLIM-200 (senza causa) blocchi di 1-2 minuti in sequenza:
- 37113 12:04;
- 37114 13:55;
- 36804 14:04;
- 37119 14:06;
- 37116 14:17;
- 36805 14:57;
- 37115 15:34.
Oggi alle accensioni solo avvio_app, sblocco in 9-11 s. Fanno eccezione 33089 (34 s, pi_tx_gap 12,8) e 36842 (pi_tx_gap 17,1).
- **Ipotesi:** La sequenza a 10-20 minuti di distanza indica un tecnico che riavvia le GMI una per una; il classificatore funziona. Non confermato.
- **Proposta:** Udine: confermare l'intervento.
Maurizio: classificare 'flash' se c'e' un fw_change nei 60 s precedenti; chiarire la riga #FDT dopo il riavvio della GMI.
Chiudere se per qualche giorno non ci sono blocchi fuori da accensioni, interventi o flash.
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

<a id="cg-038"></a>

### CG-038 · Rollout 4.21.x: 4.21.02 su beta riuscito; Parma e 33957 spostate su mod12/mod5; NIGHT_SHUTDOWN regolare

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-12-02 → 2026-12-03
- **Macchine:** 24338, 28418, 37008, 37111, 37112, 24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 33957, 36842
- **Prove:** 03/12, SLIM-4.21.02 su beta:
- 37112 alle 12:38, 37111 alle 12:39, 37008 alle 13:05, 24338 alle 13:14;
- 28418 alle 13:16 da 4.21.00, con fw 4.21.01 alle 13:22.
Nessun flash fallito.
GIT_BRANCH applicato tra le 10:29 e le 10:43 su Parma (10 macchine) e 33957, con app_restart. Ora Parma su mod12 (commit acdd916), 33957 su mod5 (f9b4cf3), tutte ancora con release 4.21.01.
Parma: ultimi report tra le 22:47 e le 22:58, accese stamattina tra le 08:26 e le 09:22, tranne la 24349.
- **Ipotesi:** Rollout regolare. Le macchine di campo tolte dalla beta restano sulla 4.21.01 (vedi CG-040).
- **Proposta:** Maurizio:
- aggiornare la scheda di conoscenza con 4.21.x e NIGHT_SHUTDOWN;
- escludere da app_restart_storm i riavvii dovuti a config o aggiornamenti.
Chiudere dopo qualche giorno senza flash falliti.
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

<a id="cg-035"></a>

### CG-035 · Parma: 32996, 28416 e 28417 tornate il 30/11 alle 14:44, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 32996, 28416, 28417
- **Prove:** 30/11 alle 14:44: reboot simultaneo delle tre (uptime 112).
In serata passate a 215 e fw 4.20.103.
Oggi accensioni normali: 28417 alle 08:33, 28416 alle 08:46, 32996 alle 09:04 (con serial_missing, CG-004).
- **Ipotesi:** Linea spenta a monte e riaccesa durante un intervento sul posto, probabilmente lo stesso del rifornimento monete (CG-014).
- **Proposta:** Chiusa. Riaprire se si ripetono mancate accensioni di gruppo.
