# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 03/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS DISCONNECTED: rientrati 37111, 37112 e Udine (tranne 37113); restano 24350 e 37008 in 'Connection refused'

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-03
- **Macchine:** 24350, 37008, 37113, 21784, 37111, 37112, 36805, 37114, 37115, 37116, 36804, 37119, 24338, 24349
- **Prove:** Ancora scollegati:
- 24350 (SLIM-4.21.01): DISCONNECTED, down_s 39498, 'Connection refused', nessun dato P95 mai letto. Ieri 1 sola carta, annullata alle 15:05; nessuna vendita.
- 37008 (4.21.01, lab): down_s 60929, 'refused'.
- 37113 (Udine, SLIM-200): DISCONNECTED con timeout get_advanced_config, avvisi pos_error tutta la notte.
- 21784: DISCONNECTED con timeout, ora offline.
Rientrati, IDLE e connessi:
- 37111: carta approvata con 'POS riattivato dopo codice 90';
- 37112: 2 carte ok;
- 36805, 37114, 37115, 37116, 36804 e 37119.
Codice 90 su release 200: 36805 alle 11:13, 37115 alle 12:05 e 12:19, 37119 alle 16:30. 37115 anche un 'Broken pipe' alle 12:05: ieri 0 carte ok su 5 ko.
- **Ipotesi:** Udine, 37111 e 37112 sono stati sistemati ieri (riaccensione e configurazione dei terminali, insieme al cambio TID).
Su 24350 e 37008 il terminale rifiuta la connessione TCP: servizio ECR spento o IP sbagliato, non un bug del Pi. Non confermato.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350; se resta 'refused', controllare IP e porta ECR.
Udine: spegnere e riaccendere il POS della 37113.
Lab: POS della 37008.
Maurizio: portare la 208+ su mod5 (Udine su 200 ha ancora codice 90 non ripresi).
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-005"></a>

### CG-005 · Sottotensione del Raspberry: 24338 in sottotensione ADESSO tutta la notte, 24349 tre volte ieri, 24254 ferma

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-03
- **Macchine:** 24349, 24254, 24338, 37119, 33089, 24350, 26087, 23718, 36804, 29597
- **Prove:** 24338 (lab):
- 11 avvisi undervoltage_now tra le 16:47 del 02/12 e le 07:32 del 03/12 (ora italiana);
- ora throttled 0x50005, uptime 1290198 s.
24349: undervoltage_now alle 16:17, 18:47 e 20:02 del 02/12; ultimo 0x50000.
37119 e 33089: 0x50000 ieri, 0x0 dopo il boot di oggi (08:44 e 07:58).
24350: 0x0.
24254: offline, ultimo dato 0x50005.
- **Ipotesi:** Alimentatori o cavi del Pi deboli su 24338, 24349 e 24254. Non confermato.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 24349;
2. 24254;
3. 24338 (lab);
4. 37119 e 33089 se 0x50000 ricompare.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): ottava mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-03
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 11493 min.
Le altre Aprilia accese stamattina: 24866 alle 05:42, 29598 alle 06:45, 29597 alle 06:53, 26087 alle 07:30.
Ieri vendite: 26087 11, 29598 9, 29597 1, 24866 1.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia, oggi:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 a singhiozzo tutto ieri e non accesa stamattina; DNS sulla 37113

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-03
- **Macchine:** 21784, 37113, 33090, 24349
- **Prove:** 21784, ieri:
- reboot alle 12:26 (uptime 15279);
- update_failed (DNS e porta 443) alle 12:26, 14:16, 15:12, 17:03, 18:13 (2) e 19:52, tutti rientrati;
- avvisi offline brevi nel pomeriggio;
- 7 vendite cash tra le 13:58 e le 14:02;
- ultimo report alle 19:52, POS DISCONNECTED con timeout get_advanced_config.
Stamattina alle 10:00 non e' accesa; le altre Tiburtino si sono accese tra le 06:51 e le 08:54. clock_skew 0.
37113: update_failed DNS alle 12:53, rientrato.
- **Ipotesi:** Rete mobile, SIM o router instabili sulla 21784; la mancata accensione puo' venire da alimentazione o timer. Non confermato.
- **Proposta:** Campo Tiburtino, oggi: alimentazione e timer della 21784, poi SIM, antenna e router.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): accesa ieri dalle 10:23 alle 22:46 con 4.21.01, sottotensione ripetuta, stamattina di nuovo spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-03
- **Macchine:** 24349
- **Prove:** 02/12:
- reboot alle 10:25 (uptime 127);
- aggiornata a 4.21.00 (12:05) e 4.21.01 (17:11), fw 4.21.01 alle 17:14, tutto riuscito;
- 2 vendite cash (15:00 e 16:34);
- avvisi undervoltage_now alle 16:17, 18:47 e 20:02 (ora italiana);
- ultimo report alle 22:46, insieme alle altre Parma con NIGHT_SHUTDOWN applicato.
Stamattina non accesa: offline da 674 min, mentre le altre Parma si sono accese tra le 08:26 e le 09:22.
Ultimo stato: mod 2, schermata 71, tramogge 1,0,0, throttled 0x50000.
- **Ipotesi:** Alimentatore del Pi debole. Inoltre la macchina non riceve il ciclo di accensione del mattino (timer o linea), come gia' prima di NIGHT_SHUTDOWN. Non confermato.
- **Proposta:** Campo Parma, oggi:
1. capire perche' non si accende (timer, interruttore, linea);
2. sostituire alimentatore e cavo del Pi;
3. controllare tramoggia 2 e mod 2;
4. fare una vendita di prova.
Maurizio: confermare come si riaccende il Pi dopo NIGHT_SHUTDOWN.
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

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente all'accensione, cavi BG03E: 32996 e 25158 ogni mattina, ieri anche la 37116

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-01 → 2026-12-03
- **Macchine:** 25158, 32996, 37116, 77700011
- **Prove:** 03/12, SLIM-4.21.01:
- 32996 (BG03ER1N): 09:04 serial_missing not_enumerated ed eccezione ttyUSB0; 09:08 reboot (uptime 50); 09:09 serial_recovery e sblocco in 10 s.
- 25158 (BG03ES5F): 09:22 serial_missing; 09:26 reboot (uptime 54); 09:27 serial_recovery.
Ieri alle 16:08 la 37116 (BG03ER0O, SLIM-200): serial_missing not_enumerated ed eccezione, poi reboot alle 16:09 e 16:13; oggi alle 08:53 accesa senza errore.
Sul bus USB solo hub, ethernet e ILITEK.
- **Ipotesi:** Lotto FT232R BG03E e/o alimentazione a ritroso dalla GMI. Non confermato.
- **Proposta:** Campo Parma: cavo AL05 sulla 25158 (prova di scambio).
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio): riavvio anticipato a 30-40 s, uhubctl, TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-006"></a>

### CG-006 · TID di prova: sostituiti su Udine e 371xx accese; resta 37113 (dato vecchio) e le macchine offline

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-10-30 → 2026-12-03
- **Macchine:** 37113, 23718, 37108, 37110, 37117, 37118, 24338, 28418
- **Prove:** Letti oggi, TID propri:
- 36805: 75621538;
- 37114: 92868603;
- 37115: 92819792;
- 37116: 92893798;
- 36804: 75526839;
- 37119: 75526893;
- 37111: 92819788;
- 37112: 92819793.
Ancora 97942484 nell'ultimo dato:
- 37113 (Udine), lettura del 10/11 e POS scollegato;
- 23718, 37108, 37110, 37117 e 37118, offline.
Banco: 24338 97942485, 28418 97942488.
- **Ipotesi:** Ieri i terminali sono stati riconfigurati con TID propri. Sulla 37113 non si sa se sia stato fatto, perche' il POS non risponde.
- **Proposta:** Udine: verificare il TID della 37113 al primo collegamento del POS.
Hardware/POS: TID propri per 37108, 37110, 37117 e 37118 prima che vadano in campo.
- **Gia' noto:** POS: altri errori (errore 48, TID duplicato su 24338)

<a id="cg-014"></a>

### CG-014 · Tramogge: 24866 tornata sulla 70, ora sulla 71 28416 (Parma) e 24349; 33180 sempre in mod 2

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-03
- **Macchine:** 28416, 24349, 24866, 24338, 37008, 33180, 24350, 28417
- **Prove:** Sulla 70 con tramogge 1,1,0: 24866 (ieri 71), 24350 e 28417.
Sulla 71 con 1,0,0:
- 28416, da stamattina (boot 08:46, last_rx 'SCN71 HPS1 0 0'); ieri sulla 70 nei flash di mezzogiorno, 3 vendite su 5;
- 24349 (ultimo dato, mod 2);
- 24338 (lab).
37008 (lab): schermata 73, tramogge 0,0,0.
33180: mod 2, schermata 40, pos-engine inactive; ieri 2 vendite cash.
- **Ipotesi:** Sulla 28416 la tramoggia 2 si e' vuotata ieri sera o non risponde. Sulla 24866 e' stata rifornita. Non confermato.
- **Proposta:** Campo Parma: tramoggia 2 di 28416 e 24349.
Campo Tiburtino: chiedere se la mod 2 della 33180 e' voluta.
Lab: tramogge della 37008.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: contatori azzerati dai flash 4.21; 29598 ancora ne all'accensione; ore che crescono con fe=0

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-03
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141
- **Prove:** 37141: dopo i reboot delle 18:56 e 19:04 fe 3, ne 0, ore 7. Ieri 21 vendite su 25.
29598: ne 179 a uptime 11020 s (ieri 226).
ore con fe=0 sulle macchine accese a lungo (fw 4.21.01, contatori ripartiti dal flash di ieri):
- 37008: 32 (uptime 177201);
- 37111: 26;
- 24338: 21.
28418: fe 8, ne 3.
- **Ipotesi:** Gli errori della 37141 erano un episodio. Gli ore che salgono con fe=0 sembrano legati al tempo di accensione e al firmware piu' che alla linea. Non confermato.
- **Proposta:** Campo Aprilia: test 8.4 sulla 29598.
Maurizio:
- contatori come delta giornaliero;
- verificare l'origine degli ore su fw 4.21.
Lab: test 8.4 e cavo della 28418.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata GMI verdi)

<a id="cg-018"></a>

### CG-018 · 371xx/Udine/lab: 37113 riaccesa ancora alle 04:50; riavvii di lavoro su 37119, 36804, 36805, 37114; 28418 offline dalle 14:43

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-09 → 2026-12-03
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** 37113:
- 7 vendite cash tra le 14:07 e le 23:12;
- offline dalle 23:45, reboot alle 04:50 (uptime 135) con repo_healed stale_lock;
- POS scollegato.
37112: repo_healed stale_lock alle 08:34.
37119: 6 reboot con uptime 51-61 s tra le 15:43 e le 16:35 (avviso reboot_storm); oggi accesa alle 08:44; ieri 5 vendite su 9.
Riavvii in giornata:
- 36805 alle 10:54 e 11:15;
- 36804 alle 14:07 e 14:20;
- 37114 alle 15:38.
Vendite di ieri:
- 36805: 8 su 14;
- 37114: 8 su 13;
- 37116: 4 su 7;
- 37111: 4 su 4;
- 36804: 3 su 6;
- 37112: 2 su 6.
28418: menu tecnico aperto alle 14:43, nessun report dopo.
Offline:
- 37108, 37109, 37110, 37117 e 37118 dal 20/11;
- 33326 e 23718 dal 18/11.
- **Ipotesi:** Ieri lavori sul posto a Udine e in lab (riconfigurazione dei POS e alimentazione); i riavvii a raffica sono quelli. 37113: qualcosa la riaccende ogni mattina verso le 04:50. Lo stale_lock viene da spegnimenti durante un git fetch. Non confermato.
- **Proposta:** Udine:
- 37113: timer e SIM;
- confermare quali 371xx sono a Udine.
Lab: dire se la 28418 e' stata spenta apposta.
Dashboard: togliere i vecchi ID.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati (repo_healed)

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

<a id="cg-011"></a>

### CG-011 · Dashboard: 77700011 chiave ri-registrata; centro ancora null su 15 macchine

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-03
- **Macchine:** 24338, 28418, 33326, 37008, 36804, 77700011, 37108, 37109, 37110, 37111, 37112, 37117, 37118, 37119, 37141
- **Prove:** 02/12 alle 10:17: device_key_enrolled sulla 77700011; l'avviso device_key_mismatch si e' chiuso, ora 'ok'.
'mismatch' resta sulla 33326 (offline); 'missing' sul Pi senza MHD.
Centro ancora null su:
- 24338, 28418, 33326, 37008, 36804, 77700011;
- 37108-37112, 37117-37119;
- 37141.
- **Ipotesi:** Registro in corso di aggiornamento con le destinazioni.
- **Proposta:** Dashboard/Maurizio:
- assegnare il centro o marcare 'banco' le restanti;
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

## In osservazione

<a id="cg-034"></a>

### CG-034 · GMI muta all'accensione: 37115 tornata il 02/12 alle 11:55, 28419 regolare

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-12-02
- **Macchine:** 37115, 28419
- **Prove:** 37115:
- gmi_back il 02/12 alle 11:55;
- riavvii del Pi alle 12:05, 12:21 e 15:05 (avviso reboot_storm), poi oggi alle 08:16 senza gmi_mute;
- ora mod 5, schermata 20, tramogge 1,1,0, fe 4;
- ieri 9 transazioni: 1 cash approvata (13:00) e carte fallite (CG-003).
28419: accensione regolare anche stamattina alle 08:50.
- **Ipotesi:** Intervento sul posto a Udine ieri verso mezzogiorno (alimentazione o cavo della GMI). La causa non e' nota.
- **Proposta:** Udine: farsi dire cosa e' stato fatto sulla 37115.
Chiudere se per qualche giorno non ricompare gmi_mute.
- **Gia' noto:** GMI 'muta' / errore 97

<a id="cg-036"></a>

### CG-036 · 28418: flash 102/103 falliti al primo tentativo il 30/11; il 02/12 flash 4.21.0 riuscito, poi offline

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-11-30
- **Macchine:** 28418
- **Prove:** 30/11: attempt 0 fallito su CGT-4.20.102 (addr 0x0801FF00) e su 4.20.103 (handshake), poi riusciti.
02/12:
- menu tecnico dalle 10:35 alle 10:43;
- 4.21.00 alle 12:03 e fw 4.21.0 alle 12:07, riuscito al primo colpo (avvio_gmi, sblocco 10 s);
- menu tecnico aperto alle 14:43, ultimo report alle 14:43.
Non ha ricevuto la 4.21.01. Contatori GMI ora fe 8, ne 3, ore 2; test 8.4 KO del 24/11.
- **Ipotesi:** Linea della 28418 disturbata in modo intermittente: un flash su tre e' fallito. Non confermato.
- **Proposta:** Lab: al rientro controllare che arrivi la 4.21.01 e confrontare l'eventuale addr di fallimento.
Prima del prossimo aggiornamento cambiare il cavo e annotare il colore della GMI.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: ieri gli avvio_gmi coincidono con flash e menu tecnico, nessun 'linea' ne' 'pi_fermo'

- **Area:** pi · **Gravita':** low · **Visto:** 2026-11-12 → 2026-12-03
- **Macchine:** 24350, 37111, 37112, 28419, 36842
- **Prove:** Nessun 'linea' ne' 'pi_fermo' nelle 24 h.
Tutti gli avvio_gmi tra le 11:12 e le 17:29 sono a 0-3 minuti da un fw_change, con sblocco in 8-19 s. Fanno eccezione:
- 24350 alle 14:48, 2 minuti dopo il menu tecnico, sblocco in 6 s;
- 37112 alle 16:52, sblocco in 13 s, 7 minuti prima del version_change;
- 37111 alle 17:05, 3 minuti dopo il fw_change.
In tutti e tre last_rx '#FDT0 0 0 0 0 0'.
Accensioni di oggi: solo avvio_app, sblocco in 10-11 s.
- **Ipotesi:** Il classificatore funziona. Le GMI ripartite senza flash sono interventi sul posto o in lab.
- **Proposta:** Maurizio: classificare 'flash' se nei 60 s precedenti c'e' un fw_change; chiarire cosa segnala la riga #FDT dopo il riavvio della GMI.
Chiudere se per qualche giorno non compaiono blocchi fuori da accensioni, interventi o flash.
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

<a id="cg-038"></a>

### CG-038 · Rollout beta SLIM-4.21.00/4.21.01 con fw 4.21.0/4.21.01: tutti i flash riusciti; NIGHT_SHUTDOWN su Parma

- **Area:** firmware · **Gravita':** low · **Visto:** 2026-12-02 → 2026-12-02
- **Macchine:** 24338, 24349, 24350, 25157, 25158, 28416, 28417, 28418, 28419, 32995, 32996, 33957, 36842, 37008, 37111, 37112
- **Prove:** 02/12, 215 -> 4.21.00 tra le 11:08 (33957) e le 12:11 (36842), con fw 4.20.103 -> 4.21.0.
4.21.00 -> 4.21.01 tra le 16:59 e le 17:29, con fw 4.21.0 -> 4.21.01.
Macchine: Parma (24349, 24350, 25157, 25158, 28416, 28417, 28419, 32995, 32996, 36842), 33957, 37008, 37111, 37112 e 24338. 28418 solo fino a 4.21.00/4.21.0 (12:07).
Nessun gmi_flash_attempt_failed ne' gmi_flash_failed. Ogni flash e' seguito da un avvio_gmi con sblocco in 8-19 s.
Nella stessa mattina (10:15-11:03 ora italiana) applicati su Parma GIT_BRANCH, NIGHT_SHUTDOWN_TIME e NIGHT_SHUTDOWN_ENABLED, con molti app_restart. Ne sono nati gli avvisi app_restart_storm su 28416, 32996 e 25158.
Ultimi report delle Parma tra le 22:46 e le 22:57. Stamattina riaccese tra le 08:26 e le 09:22, tranne la 24349.
- **Ipotesi:** Rollout regolare. Gli app_restart_storm sono effetto degli interventi voluti (config e aggiornamenti), non di un guasto.
- **Proposta:** Maurizio:
- aggiornare la scheda di conoscenza con le versioni 4.21.x e con NIGHT_SHUTDOWN (cosa fa e come si riaccende la macchina il mattino);
- escludere da app_restart_storm e reboot_storm i riavvii dovuti a version_change, fw_change o config applicata.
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
