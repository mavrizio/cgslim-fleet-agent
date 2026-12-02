# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 02/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS DISCONNECTED: 24350/37008/37111/37112 in 'Connection refused' anche con la 215, Udine e banco in timeout get_advanced_config

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-02
- **Macchine:** 24350, 37008, 37111, 37112, 37119, 36804, 36805, 37114, 37113, 37115, 37116, 29597, 25254, 28416, 33089, 32996, 33326, 23718, 24338, 24866, 25158, 33957, 54124120, 36842, 24254, 28418, 21784, 29598, 32995, 26087, 99999901, 37108, 37109, 37110, 37117, 37118, 77700011, 24349
- **Prove:** Release 215, 'Connection refused':
- 24350: down_s 35729 con uptime 2890 (acceso alle 09:12); ieri 2 vendite cash, nessuna carta;
- 37008: down_s 90468 con uptime 90897, cioe' da subito dopo l'accensione del 01/12;
- 37111: down_s 142723; ieri 2 carte finite in 'nessuna carta' alle 15:47 e alle 15:48;
- 37112: down_s 37740.
24338: ultimo errore 'Connection refused', ma ora IDLE e connesso.
24349: IDLE, con errore 'nessuna risposta a get_advanced_config'.
Udine (36805, 37113, 37114, 37116), 36804 e 37119, tutte con SLIM-200: DISCONNECTED con timeout get_advanced_config. 37113: 1 timeout e 2 annullate su 3 tentativi carta.
Avviso pos_error su 10 macchine dalle 04:02.
Codice 90 su 37141 (15:11) e 16234 (16:58): release 200, cioe' il caso noto prima della 208.
- **Ipotesi:** Su 24350, 37008, 37111 e 37112 il POS rifiuta la connessione da ore anche dopo l'accensione: servizio ECR chiuso sul terminale, oppure IP sbagliato. Non e' un bug del Pi. Non confermato.
Udine: probabile sessione fantasma, con la release 200 senza la 208.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350; se resta 'refused', controllare IP e porta.
Campo/Lab Udine: spegnere e riaccendere i POS di 36805, 37113, 37114 e 37116.
Lab: POS di 37008, 37111 e 37112.
Maurizio: nascondere la carta con POS DISCONNECTED; merge della 208+ su mod5 e mod12.
Dashboard: escludere le macchine senza IP del POS.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-005"></a>

### CG-005 · Sottotensione del Raspberry: 24349 di nuovo in sottotensione ADESSO, 24254 ferma, 0x50000 su 33089, 24338 e 37119

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-02
- **Macchine:** 24349, 24254, 24350, 24338, 26087, 37119, 23718, 36804, 29597, 33089
- **Prove:** 24349:
- riaccesa il 01/12 verso le 16:21;
- avviso undervoltage_now (0x50005) il 01/12 alle 22:32, chiuso alle 22:47;
- ultimo report alle 00:48 con 0x50000.
0x50000 ora su 33089 (boot 07:57), 24338 e 37119 (boot 08:44).
24350: 0x0 dopo il boot delle 09:12.
24254: offline da 10053 min, ultimo report 0x50005.
- **Ipotesi:** Alimentatori o cavi del Pi deboli. Sulla 24349 la sottotensione si ripete subito dopo il rientro: l'alimentatore non e' stato cambiato. Non confermato.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 24349;
2. 24254;
3. 37119 (lab);
4. 33089;
5. 24338;
6. 24350.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-006"></a>

### CG-006 · TID di prova 97942484 sulle 371xx, ora anche sulle macchine di Udine in vendita (36805, 37113, 37114, 37115)

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-30 → 2026-11-30
- **Macchine:** 23718, 24338, 28418, 11223344, 11223355, 1470000, 54124120, 58547455, 58555555, 58888999, 99900055, 99990008, 36805, 37108, 37110, 37111, 37112, 37113, 37114, 37115, 37117, 37118, 37119
- **Prove:** TID 97942484 su:
- 23718 e 36805;
- 37108, 37110, 37111, 37112, 37113, 37114, 37115, 37117, 37118 e 37119.
Da ieri pomeriggio 36805, 37113, 37114, 37115 e 37116 risultano a CITTA' FIERA UDINE.
Tornello 37141 (ex 99999901): TID 75526881.
Altri TID di prova: 24338 97942485, 28418 97942488.
Su 37109 e 37116 il TID non e' leggibile.
- **Ipotesi:** Con lo stesso TID su piu' terminali sono probabili rifiuti ed errori 48/90/STAN duplicato. Ora riguarda macchine con clienti veri.
- **Proposta:** Hardware/POS: TID distinti subito per le macchine di Udine, poi per le altre 371xx.
Maurizio: nascondere la carta con TID di prova.
- **Gia' noto:** POS: altri errori (errore 48, TID duplicato su 24338)

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): settima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-02
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 10053 min.
Le altre Aprilia si sono accese stamattina:
- 24866 alle 05:42;
- 29598 alle 06:46;
- 29597 alle 06:53;
- 26087 alle 07:30.
Ieri vendite: 26087 7, 24866 5, 29597 4, 29598 3.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia, oggi:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 a singhiozzo e spenta dalle 18:17, orologio ora a posto; DNS saltuari su 33090 e 24349

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-02
- **Macchine:** 21784, 24350, 32995, 28418, 24349, 37008, 54124120, 37113, 36842, 33090, 37141
- **Prove:** 21784:
- offline brevi ieri: ultimo report alle 09:52, 12:11, 12:57 e 16:11;
- update_failed 443 alle 11:36, 12:55, 15:02 e 17:47, tutti rientrati;
- ultimo report alle 18:17; stamattina alle 10:00 non e' accesa (le altre Tiburtino si sono accese tra le 06:52 e le 08:54);
- clock_skew ora 1 s (ieri -48278);
- ieri 1 sola vendita cash (11:33).
33090: update_failed DNS alle 17:55, rientrato.
24349: update_failed DNS al boot delle 17:09, poi aggiornata alle 17:28.
- **Ipotesi:** Rete mobile, SIM o router instabili sulla 21784; la mancata accensione di oggi puo' essere alimentazione o timer. Non confermato.
- **Proposta:** Hardware: SIM, antenna e router della 21784.
Campo Tiburtino: alimentazione e timer della 21784, oggi.
Maurizio: escludere dall'avviso i fallimenti di massa.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): rientrata il 01/12 pomeriggio con 215/fw 103, ma stamattina non si e' accesa

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-02
- **Macchine:** 24349
- **Prove:** 01/12:
- boot verso le 16:21 (reboot alle 17:09 con uptime 2900), altro reboot alle 17:14;
- 17:28 version_change 199->215; 17:31 fw_change 4.20.93->4.20.103, entrambi riusciti;
- 1 vendita cash alle 22:13;
- sottotensione ADESSO alle 22:32.
Ultimo report alle 00:48: mod 2, schermata 71, tramogge 1,0,0, POS IDLE ma errore get_advanced_config. Offline da 551 min.
Le altre Parma si sono accese tra le 08:26 e le 09:22.
- **Ipotesi:** Accesa a mano durante l'intervento di ieri. L'alimentatore del Pi e' ancora debole, e timer o linea non la riaccendono al mattino. Non confermato.
- **Proposta:** Campo Parma, oggi:
1. capire perche' non si accende (timer, interruttore, linea);
2. sostituire alimentatore e cavo del Pi;
3. controllare tramoggia 2 e mod 2;
4. fare una vendita di prova.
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

<a id="cg-034"></a>

### CG-034 · GMI muta all'accensione: 37115 ferma per il terzo giorno; 28419 partita regolare oggi

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-29 → 2026-12-02
- **Macchine:** 37115, 28419
- **Prove:** 37115:
- 01/12 alle 15:05 reboot (uptime 137), alle 15:06 gmi_mute;
- 02/12 alle 08:16 reboot, alle 08:17 gmi_mute (probes 5);
- ora mod 0, schermata 29, pi_uart brk 50, frame 7;
- nessuna transazione nelle 24 h.
28419:
- 02/12 alle 08:50 accensione normale (avvio_app, 10 s); schermata 70, tramogge 1,1,0;
- ieri menu tecnico alle 15:28 e alle 15:37.
- **Ipotesi:** Sulla 37115 la GMI non parte, o non e' alimentata, e tiene la linea RX bassa (break). Il riavvio del Pi non basta. La 28419 forse e' stata sistemata ieri pomeriggio. Non confermato.
- **Proposta:** Campo/Lab Udine (37115), oggi:
1. alimentazione e LED della GMI;
2. cavo e connettore seriale;
3. spegnere e riaccendere la GMI.
Campo Parma: chiedere cosa e' stato fatto sulla 28419 ieri.
Maurizio: verificare se la GMI si blocca al boot quando la linea RX e' tenuta bassa.
- **Gia' noto:** GMI 'muta' / errore 97

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente all'accensione, cavi BG03E: 32996 e 25158 ogni mattina, recovery ok

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-01 → 2026-12-02
- **Macchine:** 25158, 32996, 77700011, 37116
- **Prove:** 02/12, SLIM-4.20.215:
- 32996 (BG03ER1N): 09:03 serial_missing not_enumerated ed eccezione ttyUSB0; 09:07 reboot (uptime 51); 09:08 serial_recovery e sblocco avvio_app in 10 s; 2 vendite cash alle 09:56.
- 25158 (BG03ES5F): 09:22 serial_missing ed eccezione; 09:26 reboot (uptime 50); 09:27 serial_recovery.
Sul bus USB in entrambi i casi solo hub, ethernet e ILITEK.
37116 (BG03ER0O): accesa alle 08:53 senza serial_missing.
- **Ipotesi:** Lotto FT232R BG03E e/o alimentazione a ritroso dalla GMI. Non confermato. Il recovery funziona ogni giorno, ma costa circa 5 minuti all'accensione.
- **Proposta:** Campo Parma: cavo AL05 sulla 25158 (prova di scambio).
Lab: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio): riavvio anticipato a 30-40 s, uhubctl, TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-014"></a>

### CG-014 · Tramogge: 24350 e 28417 tornate sulla 70 dopo l'intervento a Parma; ora sulla 71 24349 e 24866; 33180 e 24349 in mod 2

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-02
- **Macchine:** 24350, 25158, 32996, 36842, 28416, 28417, 24866, 37008, 33180, 33090, 29597, 25356, 28419, 23718, 24349
- **Prove:** Sulla 70 con tramogge 1,1,0: 24350 (ieri 71, HPS1 0 0 alle 09:12, poi 1 1 0) e 28417 (ieri 71).
Ieri a Parma:
- menu tecnico su 28417 dalle 16:14 alle 16:28, con avvio_gmi alle 16:21;
- riavvii della 24350 alle 16:23 e alle 17:23, con avvio_gmi alle 17:25.
Sulla 71 con tramogge 1,0,0:
- 24349 (mod 2, dopo il rientro di ieri);
- 24866 Aprilia (mod 12), che ieri ha fatto 5 vendite;
- 24338 (lab).
37008 (lab): schermata 73, tramogge 0,0,0.
33180: ancora mod 2, schermata 40, pos-engine inactive; ieri 9 vendite cash su 9.
- **Ipotesi:** Ieri pomeriggio un tecnico ha rifornito o sistemato la seconda tramoggia di 24350 e 28417. Su 24349 e 24866 la seconda tramoggia e' vuota o assente, quindi niente tessere/gettoni. La mod 2 della 24349 potrebbe venire dalla configurazione rimasta. Non confermato.
- **Proposta:** Campo Parma: tramoggia 2 e modalita' della 24349 (dovrebbe essere mod 12?).
Campo Aprilia: tramoggia 2 della 24866.
Campo Tiburtino: chiedere se la mod 2 della 33180 e' voluta.
Lab: tramogge della 37008.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: 37141 fermi a fe 9390 / ne 13838 (nessun aumento in 24 h); 28418 in crescita; 29598 ne all'accensione

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-02
- **Macchine:** 28418, 29598, 37008, 24338, 54124120, 23718, 33326, 24866, 37119, 99999901, 37111, 37141
- **Prove:** 37141: fe 9390, ne 13838, ore 50, con uptime 161553 s. Ieri stessi fe e ne a uptime 74752: nessun errore nuovo in 24 h. Ieri 37 vendite su 40.
28418: fe 39, ne 19, ore 45 (ieri 7, 3, 14); test 8.4 KO del 24/11.
29598: ne 226 a uptime 11050 s (ieri 190 a 11024).
ore in aumento sulle macchine accese a lungo:
- 37111: 75 (ieri 26);
- 24338: 55 (ieri 24);
- 37008: 55.
- **Ipotesi:** Sulla 37141 gli errori sono venuti tutti in un unico episodio (banco o cablaggio toccato), non sono continui. Sulla 28418 la linea e' disturbata. Non confermato.
Gli ore che crescono con fe=0 su GMI 4.20.103 possono essere un effetto del nuovo firmware. Da verificare.
- **Proposta:** Lab:
- 37141: test 8.4, cavo e masse;
- 28418: colore della GMI, test 8.4 con un altro cavo.
Campo Aprilia: test 8.4 sulla 29598.
Maurizio:
- contatori come delta giornaliero;
- verificare se gli ore crescono con fw 103.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi; gmi_flash_attempt_failed dalla 211)

<a id="cg-018"></a>

### CG-018 · 371xx/36804/36805: 37113 riaccesa di nuovo alle 04:50; vendite Udine regolari; 37008 ora resta accesa

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-09 → 2026-12-02
- **Macchine:** 37108, 37109, 37110, 37111, 37112, 37113, 37114, 37115, 37116, 37117, 37118, 37119, 36804, 36805, 77700011, 23718, 28418, 33326, 54124120, CG-4F2F67B8, 24338, 37008, 99999901
- **Prove:** 37113:
- offline dalle 23:39, reboot alle 04:50 (uptime 140), come nei giorni scorsi;
- nessun update_failed nelle 24 h;
- ieri 4 vendite su 7 (2 annullate, 1 'nessuna carta').
Vendite di ieri:
- 36805: 6 su 6;
- 37114: 6 su 6;
- 37112: 4 su 4;
- 37111: 3 su 5;
- 37119: 3 su 3;
- 36804: 3 su 3;
- 37116: 2 su 2.
37008: uptime 90897 s, accesa dal 01/12 verso le 08:45 e rimasta accesa la notte.
Offline:
- 37108, 37109, 37110, 37117 e 37118 dal 20/11;
- 33326 e 23718 dal 18/11.
- **Ipotesi:** 37113: qualcosa la riaccende ogni mattina verso le 04:50 (timer diverso o stacco). Non confermato.
- **Proposta:** Lab/campo Udine:
- 37113: timer e SIM;
- confermare quali 371xx sono gia' a Udine.
Dashboard: togliere i vecchi ID.
- **Gia' noto:** golden SD (CG-<seriale>); RDY durante il flash = CG-001

<a id="cg-019"></a>

### CG-019 · ST-Link fallisce con 'unknown state when halt was requested' al primo tentativo: 5 GMI Tiburtino su 7, fino a 6 ore di installazione

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-10 → 2026-11-12
- **Macchine:** 58547455, 54124120, 1470000, 33089, 25254, 25355, 25356, 25357
- **Prove:** 12/11, GMI NCG 4.09 senza bootloader:
- 33089: falliti alle 10:30 (probe), 10:31 (erase_app), 10:48, 11:00 e 12:17 (probe); riuscito alle 16:35 ('legacy full', 3,19 V).
- 25355: falliti alle 14:28/14:29, 16:08/16:09 e 17:24 (probe ed erase_app); riuscito alle 17:35 (legacy full).
- 25254: falliti alle 11:51 (probe) e 11:52 (erase_app); RDY alle 11:53 e fw 4.20.93 via seriale alle 11:54.
- 25357: fallito alle 13:02, riuscito alle 13:06.
- 25356: fallito alle 14:05, riuscito alle 14:06.
- 33090: nessun ST-Link; fw da 4.09 a 4.20.92 alle 15:38.
Tutte ora a 4.20.93, bootloader V2.
- **Ipotesi:** L'halt fallisce su queste GMI col firmware NCG 4.09 in esecuzione; un nuovo tentativo, o il reset, lo fa riuscire. Non e' una GMI guasta. Non confermato.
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

<a id="cg-036"></a>

### CG-036 · 28418: flash GMI 4.20.102 e 4.20.103 falliti al primo tentativo (byte 98048, handshake), poi riusciti

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 28418
- **Prove:** 30/11:
- 14:45: gmi_flash_attempt_failed attempt 0, CGT-4.20.102, addr 0x0801FF00 (offset 98048), 'CORRUZIONE DATI PERSISTENTE ... dopo 20 tentativi', con eccezione 'LOOP BOOTLOADER (RDY)';
- 14:48: fw_change 4.20.101->102 (avvio_gmi, sblocco 20 s);
- 18:59: attempt 0, CGT-4.20.103, 'Timeout Handshake con Bootloader';
- 20:01: avvio_gmi; 20:02: fw_change -> 4.20.103.
Nessun gmi_flash_failed ne' gmi_blocked.
Tutti gli altri flash 102/103 di ieri e di oggi sono riusciti al primo colpo: 24338, 37111, 37112, 37008, 8 Parma e 28419.
- **Ipotesi:** La linea disturbata della 28418 (test 8.4 KO, CG-016) ora colpisce anche il bootloader. Con un solo indirizzo non si puo' distinguere tra settore della flash e linea. Non confermato.
- **Proposta:** Maurizio: al prossimo flash confrontare l'indirizzo (byte 98048 ripetuto = settore).
Lab: colore della GMI e cambio cavo prima del prossimo aggiornamento.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-011"></a>

### CG-011 · Dashboard: Udine assegnato a 36805 e 37113-37116, 21784 con chiave ok; centro ancora null su 15 macchine

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-11-30
- **Macchine:** 24338, 28418, 33326, 37008, 36804, 77700011, 37108, 37109, 37110, 37111, 37112, 37117, 37118, 37119, 37141
- **Prove:** Dal 29/11 pomeriggio centro 'CITTA' FIERA UDINE' su 36805, 37113, 37114, 37115 e 37116. 23718 ora ETNAPOLIS.
21784: centro Tiburtino e device_key ok (era 'missing').
Centro ancora null su:
- 24338, 28418, 33326, 37008, 36804, 77700011;
- 37108-37112, 37117-37119;
- 37141 (nuovo MHD del tornello).
'mismatch' su 33326 e 77700011; 'missing' solo sul Pi senza MHD.
- **Ipotesi:** Registro in corso di aggiornamento con le destinazioni.
- **Proposta:** Dashboard/Maurizio:
- assegnare il centro o marcare 'banco' le restanti, compreso 37141;
- escludere banco e lab da conteggio e avvisi;
- ripulire il vecchio ID 99999901 e il Pi senza MHD.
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

<a id="cg-033"></a>

### CG-033 · 33089 (fw 4.20.101): errore 101 seguito da riavvio della GMI, nessun nuovo caso

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-11-29
- **Macchine:** 33089
- **Prove:** 29/11 alle 17:27 e alle 17:38: payout_error 101, ognuno seguito da un avvio_gmi (gmi_boot_ago_s 36) senza reboot del Pi.
30/11: menu tecnico dalle 11:05 alle 11:06, poi 4 vendite cash approvate (11:08-11:10); nessun payout_error ne' avvio_gmi.
Oggi accensione normale alle 07:58, tramogge 1,1,0, schermata 70.
- **Ipotesi:** Watchdog della GMI nel percorso dell'errore 101, oppure spegnimento a mano. Non confermato.
- **Proposta:** Maurizio: log TLK della 33089 tra le 17:27 e le 17:30 del 29/11.
Campo Tiburtino: chiedere se qualcuno l'ha spenta.
Chiudere se non si ripete entro qualche giorno.
- **Gia' noto:** Riavvii della GMI; Menu tecnico sordo dopo errore di erogazione (errore 101)

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: con la 215 solo 'avvio_app' alle accensioni; 'avvio_gmi' ieri solo durante interventi o flash

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-12 → 2026-12-02
- **Macchine:** 29597, 36804, 37111, 24338, 37008, 33089, 33957, 28418, 37112, 36842, 29598, 77700011, 37118, 24349, 25158, 23718, 32996, 25157, 28419, 32995, 25356, 99999901, 26087, 25357, 28416, 28417, 24350
- **Prove:** Nessun 'linea' ne' 'pi_fermo' nelle 24 h.
'avvio_gmi' ieri:
- 28417 alle 16:21 (gmi_boot_ago_s 36), durante il menu tecnico, sblocco in 6 s;
- 24350 alle 17:25, 2 minuti dopo un reboot del Pi, sblocco in 11 s;
- 24349 alle 17:31, insieme al fw_change a 4.20.103.
Stamattina le Parma con la 215 hanno solo 'avvio_app' all'accensione, sblocco in 10-11 s.
- **Ipotesi:** Il classificatore funziona. Gli 'avvio_gmi' coincidono con interventi o flash.
- **Proposta:** Maurizio: classificare 'flash' se nei 60 s precedenti c'e' un flash o un fw_change.
Chiudere se per qualche giorno non compaiono blocchi fuori da accensioni, interventi o flash.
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

<a id="cg-035"></a>

### CG-035 · Parma: 32996, 28416 e 28417 tornate il 30/11 alle 14:44, voce chiusa

- **Area:** campo · **Gravita':** low · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 32996, 28416, 28417
- **Prove:** 30/11 alle 14:44: reboot simultaneo delle tre (uptime 112).
In serata passate a 215 e fw 4.20.103.
Oggi accensioni normali: 28417 alle 08:33, 28416 alle 08:46, 32996 alle 09:04 (con serial_missing, CG-004).
- **Ipotesi:** Linea spenta a monte e riaccesa durante un intervento sul posto, probabilmente lo stesso del rifornimento monete (CG-014).
- **Proposta:** Chiusa. Riaprire se si ripetono mancate accensioni di gruppo.
