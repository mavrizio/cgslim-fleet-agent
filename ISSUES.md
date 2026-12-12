# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 12/12/2026 10:03. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 37109 di nuovo con carte approvate; 24350 'refused' quarto giorno; 34600 in errore 12 h; 21786 collegato con TID di prova

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-12
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416, 21786, 34600
- **Prove:** 11-12/12, orari locali.
37109 (SLIM-200):
- 50 transazioni, 47 approvate (42 cash, 8 card_p95);
- card_activity ok 5, ko 1 ('nessuna carta' alle 14:44);
- POS IDLE connesso, letto stamattina alle 08:18.
24350 (4.21.01):
- 3 carte tra le 19:14 e le 19:18, tutte fallite (2 'nessuna carta', 1 annullata);
- nessuna vendita cash;
- 'Connection refused', down_s 39488 con uptime 2919 (accesa alle 09:12): quarto giorno uguale;
- avviso pos_error di nuovo dalle 09:17.
37008 (lab): refused, down_s 264225 (~73 h), 7 vendite cash.
34600 (4.21.10 dalle 12:10):
- pos_error get_advanced_config dalle 11:32 fino a circa mezzanotte;
- 12 vendite, tutte cash, 0 carte;
- ora IDLE.
37119: timeout di get_advanced_config al ritorno (avviso dalle 14:47), poi offline.
21786: POS IDLE, terminale 58794643, 2 carte approvate tra le 10:01 e le 10:16, ma TID 97942484 (CG-006).
Codice 90 senza la nota di riattivazione, entrambi su SLIM-200:
- 37113 alle 16:40, seguito da 3 'nessuna carta';
- 37114 alle 20:04, poi codice 04 e carta approvata alle 20:05.
Nota 'riattivato dopo codice 90' su 37115 (17:13) e 37116 (13:34).
- **Ipotesi:** 24350, 37008 e 20451: terminale che rifiuta il TCP (spento o sessione bloccata), non il Pi.
37109: POS sbloccato, forse dall'intervento a Udine dell'11/12 o da un riavvio del terminale. Non confermato.
34600: POS che non rispondeva alla lettura iniziale, rientrato durante la notte.
Su SLIM-200 la riattivazione dopo il codice 90 c'e' solo a volte.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350, controllare IP e porta ECR.
Roma: controllare il POS della 34600 se l'errore si ripete.
21786: TID proprio (CG-006).
Lab: POS della 37008.
Maurizio:
- merge di 208+ su mod5;
- nascondere la carta quando il POS e' in errore;
- down_s: azzerarlo al boot o documentarlo;
- confermare da quale versione c'e' la nota 'riattivato dopo codice 90'.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): 32996 e 25158 anche stamattina, recuperate; 37116 pulita da 10 giorni

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-12
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** 12/12:
- 32996 (BG03ER1N): alle 09:04 serial_missing not_enumerated ed eccezione ttyUSB0 (uptime 113); reboot alle 09:08 (uptime 55), serial_recovery alle 09:09;
- 25158 (BG03ES5F): alle 09:22 stessa sequenza (uptime 113); reboot alle 09:26 (uptime 54), serial_recovery alle 09:27.
Sul bus USB c'e' solo il touch ILITEK su 1-1.2.
Nessun recovery_exhausted.
Vendite dell'11/12: 32996 2 su 2 cash, 25158 3 su 3.
37116 (BG03ER0O): accesa alle 08:53 senza errori, decimo giorno pulito.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Si presenta alla prima accensione del mattino. Non confermato.
- **Proposta:** Campo Parma: cavo AL05 su 32996 e 25158.
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio):
- riavvio anticipato;
- uhubctl;
- TX della GMI in high-Z;
- a recupero esaurito, avviso critico e reset della GMI.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione: 37119 tornata a 0x0 ma di nuovo offline; 24349 15 episodi ieri; 24350 ora 0x50000; 29597 quarto giorno

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-12
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356, 77700011
- **Prove:** Orari locali.
37119:
- riaccesa l'11/12 alle 14:40 e alle 14:41 (uptime 62 e 59);
- ultimo dato throttled 0x0 (prima 0x50005);
- offline dalle 15:02, non riaccesa stamattina (CG-018).
24349, 15 avvisi di sottotensione ADESSO l'11/12:
- 10:47, 11:17, 11:47-12:32, 13:02, 13:32, 14:02-14:32, 15:02, 15:32;
- 16:02, 17:32-18:02, 18:47, 19:32, 20:32, 22:17, 22:47.
Ultimo dato 0x50000, offline dalle 23:00.
24350: 0x50000 dopo l'accensione delle 09:12 (ieri 0x0).
29597: 0x50000 dopo l'accensione delle 06:53, quarto giorno.
37111: 0x50000 con uptime 838134 (~9,7 giorni).
Offline: 24254 (0x50005), 20451 (0x50000), 77700011 (lab, 0x50000).
- **Ipotesi:** 37119: alimentazione probabilmente sistemata ieri alle 14:40 (0x0), ma resta un altro problema (CG-018). Non confermato.
24349: alimentatore debole.
29597 e 24350: sottotensione all'avvio.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi in quest'ordine:
1. 24349 (Parma);
2. 24254 (Aprilia);
3. 29597 (Aprilia);
4. 24350 (Parma), se si ripete.
37119: farsi dire dal tecnico se ha cambiato l'alimentatore.
Da tenere d'occhio: 37111. Lab: 24338, 20451, 77700011.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): diciassettesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-12
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 24453 min.
Aprilia accese oggi:
- 24866 alle 05:42;
- 29598 alle 06:46;
- 29597 alle 06:53;
- 26087 alle 07:30.
Vendite dell'11/12:
- 29598: 11 su 11;
- 26087: 8 su 9;
- 29597: 8 su 8;
- 24866: 5 su 6.
- **Ipotesi:** Alimentatore o cavo del Pi insufficiente, oppure macchina staccata. Non confermato.
- **Proposta:** Campo Aprilia:
1. sostituire alimentatore e cavo del Pi;
2. controllare timer e linea;
3. fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-018"></a>

### CG-018 · Udine: 37119 tornata 20 minuti con la GMI instabile, poi offline; 37109 di nuovo con carte; 37113 accesa alle 04:48 per l'undicesima mattina

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-09 → 2026-12-12
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 33326, 23718, 77700011, 24338
- **Prove:** 37119, 11/12:
- reboot alle 14:40 (uptime 62) e alle 14:41 (uptime 59);
- gmi_hostlink locked/unlocked alle 14:41/14:44, 14:45/14:48, 14:49/14:53, 14:55/14:56, poi locked alle 15:02 senza sblocco;
- ultimo dato: throttled 0x0, gmi_serial_counters null, Pi brk 52 e frame 11, tramogge 0,1,0, schermata 21;
- offline dalle 15:02, non accesa stamattina.
37112: tecnico alle 15:18-15:23 (svuotata la tramoggia 1).
Blocchi senza causa (SLIM-200): 36804 alle 13:51, 37114 alle 14:37, 37113 alle 17:42.
37113: reboot alle 04:55 (uptime 450, accesa verso le 04:48), undicesima mattina; report a buchi.
37109: 47 vendite su 50, carte ok.
Udine accese oggi:
- 37115 alle 08:06;
- 37109 alle 08:19;
- 37112 alle 08:33;
- 37114 alle 08:48;
- 36804 alle 08:52;
- 37116 alle 08:53;
- 36805 alle 09:03.
37111 non spenta (uptime ~9,7 giorni).
Vendite dell'11/12:
- 37109: 47 su 50;
- 36804: 15 su 17;
- 37111: 8 su 8;
- 37112: 8 su 8;
- 37113: 7 su 13;
- 37115: 6 su 6;
- 36805: 5 su 5;
- 37114: 3 su 5;
- 37116: 2 su 2.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 33326 e 23718 dal 18/11.
- **Ipotesi:** 37119: alimentazione probabilmente sistemata ieri, ma la GMI non comunica bene col Pi (blocchi ripetuti, contatori assenti). Forse cavo seriale, GMI o alimentazione della GMI. Lo spegnimento delle 15:02 puo' essere il tecnico che l'ha lasciata spenta. Non confermato.
37113: qualcosa la riaccende verso le 04:50.
- **Proposta:** Udine:
- 37119: chiedere al tecnico cosa ha fatto alle 14:40 e se l'ha lasciata spenta; controllare cavo seriale e GMI, fare il test 8.4;
- 37113: timer, router e SIM.
Dashboard: centro alla 37109.
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati (repo_healed); Pagamenti bloccati perche' la GMI non sente il Pi (gmi_hostlink)

<a id="cg-020"></a>

### CG-020 · Telemetria/rete: 21784 offline dalle 19:40; 32995 senza rete dalle 10:34 alle 20:17 circa; 37113 a buchi

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-12
- **Macchine:** 21784, 37113, 24349, 29597, 29598, 25355, 21786, 32995
- **Prove:** 21784:
- update_failed porta 443 alle 12:11 e alle 13:46, rientrati;
- avvisi offline con ultimo report alle 10:17, 12:26 e 13:46;
- offline dalle 19:40, non tornata alle 10:00 (859 min).
32995 (Parma):
- nessun report dalle 10:34 alle 20:17 circa;
- update_failed DNS alle 20:17 (fallimenti dalle 10:54 circa) e alle 22:04, rientrati;
- di nuovo offline alle 21:02;
- 0 vendite approvate (3 carte tra le 21:15 e le 22:32, annullate o scadute);
- oggi accesa alle 09:18.
37113:
- ultimi report prima dei buchi alle 09:30, 12:05, 13:08, 17:42, 20:41, 22:17, 06:52 e 07:42;
- update_failed tra l'11/12 alle 12:05 e il 12/12 alle 09:44, tutti rientrati;
- avviso updater_failing (4 di fila) alle 06:47.
- **Ipotesi:** Connettivita' LTE instabile (SIM, router o antenna) su 21784, 37113 e ora 32995. Non si sa se la 32995 abbia venduto mentre era senza rete: transazioni non arrivate o assenti. Non confermato.
- **Proposta:** Campo Tiburtino: SIM, antenna e router della 21784.
Udine: router e SIM della 37113.
Parma: router e SIM della 32995; chiedere se ieri vendeva.
Maurizio: escludere dall'avviso i fallimenti rientrati.
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): non ancora accesa alle 10:00, 15 episodi di sottotensione e nessuna vendita ieri

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-12
- **Macchine:** 24349
- **Prove:** 11/12:
- reboot alle 10:25 (uptime 138), nono giorno alla stessa ora;
- avvio_app con pi_tx_gap 19,3 s, sblocco in 10 s;
- nessuna transazione nelle 24 h (il 10/12 erano 4);
- 15 avvisi di sottotensione ADESSO tra le 10:47 e le 22:47;
- ultimo report alle 23:00.
Oggi alle 10:00 offline da 660 min; le altre Parma accese tra le 08:26 (25157) e le 09:26 (25158).
Ultimo stato: mod 2, schermata 71, tramogge 1,0,0, 0x50000.
- **Ipotesi:** Timer impostato verso le 10:25, piu' alimentatore del Pi debole (CG-005). Le zero vendite forse dipendono dalla mod 2 / schermata 71 o dal traffico. Non confermato.
- **Proposta:** Campo Parma:
1. alimentatore e cavo del Pi;
2. orario del timer;
3. tramoggia 2 e mod 2; fare una vendita di prova.
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: 10 codice 20 ieri, nessuna carta approvata dal 20/11; offline dalle 19:40

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-11
- **Macchine:** 21784
- **Prove:** 11/12: 15 transazioni tra le 14:49 e le 19:29.
- 5 cash approvate;
- 10 carte con 'POS non configurato (codice 20)': 3 alle 14:49, 4 alle 18:58, 2 alle 18:59, 1 alle 19:00.
card_activity ko 10, ok 0. Ultima carta approvata il 20/11.
POS IDLE, terminale 58127169, TID 75501208, ancora senza elenco acquirer; visto anche come MDB (indirizzo 10, init true).
Offline dalle 19:40 (CG-020).
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer: manca la lista acquirer, presente sulle altre. I clienti riprovano la carta piu' volte di fila. Non confermato.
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

### CG-014 · Tramogge: 36842 sulla 72 per il secondo giorno; 37112 tramoggia 1 svuotata dal tecnico; 33180 senza riavvii in giornata

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-12
- **Macchine:** 24349, 24338, 37008, 33180, 20451, 36842, 37112
- **Prove:** 36842:
- ancora schermata 72, tramogge 0,1,0;
- 11/12: 3 transazioni tra le 18:31 e le 18:37, 2 approvate.
37112: il tecnico ha svuotato la tramoggia 1 tre volte (hopper_fund 'svuota' alle 15:21, 15:22 e 15:23, v 30000, 13550 e 1500), con warn [1]. Ora tramogge 1,1,0, 8 vendite su 8.
33180: nessun riavvio in giornata l'11/12, 6 vendite cash; ora mod 2, schermata 40, tramogge 1,0,0, chl_mode 0, pos-engine inactive; accesa alle 08:49.
24349: mod 2, schermata 71, tramogge 1,0,0.
Lab: 37008 e 24338 sulla 71 con 1,0,0.
- **Ipotesi:** 36842: tramoggia monete non disponibile (vuota, inceppata o con monete non pagate). Con fw >= 4.20.100 non e' il difetto breve.
37112: svuotamento per manutenzione o cambio monete. Non confermato.
- **Proposta:** Campo Parma: tramoggia monete della 36842; tramoggia 2 e mod 2 della 24349.
Udine: chiedere perche' e' stata svuotata la tramoggia 1 della 37112.
Tiburtino: confermare mod 2 della 33180.
Lab: tramogge di 37008 e 24338.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: ore ancora in crescita su 37111 (330), 37008 (233), 24338 (220), 28418 (175); 37119 senza contatori GMI

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-12
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597, 37119
- **Prove:** Oggi, tra parentesi ieri:
- 37111: ore 330 (283); lato Pi brk 117 e frame 43, invariati;
- 37008: ore 233 (193); lato Pi brk 5;
- 24338: ore 220 (178);
- 28418: fe 89 (71), ne 76 (66), ore 175 (148);
- 37141: ore 38 (33);
- 29598: ne 254 a uptime 11012 (ieri 197).
37119, ultimo dato delle 15:02 dell'11/12: gmi_serial_counters null, lato Pi brk 52 e frame 11.
- **Ipotesi:** Gli ore crescono di ~40-50 al giorno sulle macchine accese 24 h: causa lato GMI. Linea disturbata su 28418 e 29598. 37119: linea seriale o GMI in difficolta'. Non confermato.
- **Proposta:** Maurizio:
- origine degli ore lato GMI;
- contatori come delta giornaliero.
Lab: cavo e test 8.4 della 28418.
Campo: test 8.4 su 29598 e 37119.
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

### CG-045 · Cinecittadue Roma passata su beta (4.21.10 / fw 4.21.03); 34600 con POS in errore 12 h; 34602 senza vendite ieri

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-09 → 2026-12-12
- **Macchine:** 34600, 34601, 34602
- **Prove:** 11/12, provisioning GIT_BRANCH (orari locali di applicazione):
- 34601 alle 11:37;
- 34600 alle 12:04;
- 34602 alle 12:08.
Aggiornamenti:
- 34601: SLIM-4.21.10 alle 11:42, fw 4.21.03 alle 11:45;
- 34600: 12:10 e 12:14;
- 34602: 12:13 e 12:16.
Nessun flash fallito; avvio_gmi con sblocco in 10 s dopo ogni flash.
Menu tecnico: 34601 dalle 10:16 alle 10:36, 34602 alle 11:02.
Vendite dell'11/12:
- 34601: 18 su 18 (4 carte);
- 34600: 12 cash, POS in errore get_advanced_config dalle 11:32 a circa mezzanotte;
- 34602: nessuna transazione.
Oggi accese 34601 alle 07:12 (un solo avvio), 34602 alle 08:41, 34600 alle 09:18. Tutte con POS IDLE e tramogge 1,1,0.
Il SELF2000 compare ancora anche come MDB init true all'indirizzo 10.
- **Ipotesi:** Spostamento su beta voluto dallo sviluppo (provisioning). Installazione ormai a regime. 34602 senza vendite: forse traffico o lavori in corso. Non confermato.
- **Proposta:** Maurizio: confermare che Cinecittadue resta su beta.
Roma:
- POS della 34600 se l'errore si ripete;
- tramoggia della 34602 (moneta non pagata del 10/12) e una vendita di prova.
Tenere d'occhio righe card_mdb (doppio collegamento MDB+P95, CG-041).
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

<a id="cg-022"></a>

### CG-022 · gmi_hostlink: 5 blocchi in 20 minuti sulla 37119; avvio_gmi solo nei flash di Cinecittadue; app lenta all'avvio su 36842 e 32995

- **Area:** pi · **Gravita':** medium · **Visto:** 2026-11-12 → 2026-12-12
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119, 33089, 33180, 24349, 37109, 33957, 34602, 34600, 34601, 36842, 32995
- **Prove:** 11-12/12.
37119 (SLIM-200, senza causa): blocchi alle 14:41, 14:45, 14:49, 14:55 e 15:02, sblocchi dopo 1-4 minuti; l'ultimo e' rimasto aperto.
Altri blocchi senza riavvio (SLIM-200):
- 36804 alle 13:51;
- 37114 alle 14:37;
- 37113 alle 17:42;
- 34602 alle 11:06 con menu aperto;
- 34601 alle 10:25, durante il menu.
avvio_gmi solo subito dopo i fw_change a 4.21.03, sblocco in 10 s: 34601 alle 11:45, 34600 alle 12:13, 34602 alle 12:16.
pi_tx_gap all'avvio:
- 32995: 25,0 s (app_uptime 41);
- 36842: 21,4 s (37);
- 24349: 19,3 s (ieri alle 10:25);
- 33089: 17,4 s;
- altre: 5,0 s.
Nessun 'linea' ne' 'pi_fermo'.
- **Ipotesi:** La protezione funziona: gli avvio_gmi sono i flash. La 37119 e' un caso diverso: GMI che perde il Pi a ripetizione, legata al guasto della macchina (CG-018).
L'avvio lento dell'app su alcune macchine forse dipende dalla SD o dal POS letto all'avvio. Non confermato.
- **Proposta:** Osservazione prolungata fino al 15/12 per la 37119.
Maurizio:
- capire l'avvio lento (pi_tx_gap > 20 s) su 32995, 36842 e 24349;
- la causa dei blocchi arrivera' con la 208+ su mod5.
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

<a id="cg-036"></a>

### CG-036 · 28418: nessun flash fallito, ma linea ancora disturbata (fe 89, ne 76)

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-12
- **Macchine:** 28418
- **Prove:** fe 89, ne 76, ore 175 (ieri 71, 66 e 148), uptime 765997.
Sulla 37008, stesso fw 4.21.03: fe 0 e ne 0.
Nessun gmi_flash_attempt_failed.
Test 8.4 KO del 24/11.
- **Ipotesi:** Linea della 28418 disturbata; i flash per ora reggono. Non confermato.
- **Proposta:** Lab: cambiare il cavo, fare il test 8.4 e annotare il colore della GMI.
Chiudere quando fe e ne restano bassi dopo un flash.
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (gmi_flash_failed, gmi_blocked, loop RDY)

<a id="cg-044"></a>

### CG-044 · Parma: secondo giorno senza riavvii di gruppo per 28416, 28417 e 32996

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-30 → 2026-12-09
- **Macchine:** 28416, 28417, 32996
- **Prove:** 11/12: nessun riavvio in giornata a Parma.
Oggi accensioni normali:
- 28417 alle 08:33;
- 28416 alle 08:46;
- 32996 alle 09:04, con serial_missing (CG-004).
Vendite dell'11/12:
- 28416: 4 su 5;
- 28417: 5 su 5;
- 32996: 2 su 2.
- **Ipotesi:** Le tre macchine sono sulla stessa linea o presa, staccata durante lavori o interventi. Non confermato.
- **Proposta:** Chiudere se non si ripete entro il 13/12.
Se possibile, chiedere a Parma cosa e' successo il 09/12 dalle 12:30 alle 12:45.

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
