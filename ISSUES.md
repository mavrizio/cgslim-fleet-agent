# Registro problemi flotta CGSLIM

Aggiornato dall'agente il 22/12/2026 10:02. Una voce per causa; MHD senza zeri. Generato: non modificare a mano.

## Aperti

<a id="cg-003"></a>

### CG-003 · POS: 24350 quattordicesimo giorno senza carte (refused); 37008 refused in lab da ~114 h

- **Area:** pos · **Gravita':** high · **Visto:** 2026-10-31 → 2026-12-22
- **Macchine:** 24350, 37008, 20451, 37109, 37119, 36804, 36805, 37114, 37115, 37116, 37141, 37113, 21784, 37111, 37112, 24338, 24349, 16234, 28416, 21786, 34600, 34601
- **Prove:** 24350, 21/12:
- 16 transazioni, 10 cash approvate;
- 6 carte: 4 annullate, 2 'nessuna carta' (15:16 e 20:27); nessuna approvata (last_ok null).
24350 oggi:
- reboot alle 09:11;
- DISCONNECTED 'Connection refused', down_s 39431 con uptime 2893;
- avviso get_advanced_config riaperto.
Il tecnico era a Parma il 21/12, ma il POS non risulta sistemato.
37008 (lab): refused, down_s 409081 (~114 h), 10 vendite cash.
37109: last_error 'nessuna risposta a get_advanced_config' ma IDLE connesso, 13 carte ok.
Nessun codice 90 senza nota.
- **Ipotesi:** 24350: il terminale rifiuta il TCP (sessione fantasma, guasto o configurazione). Non e' il Pi.
down_s sopravvive al boot.
- **Proposta:** Campo Parma: spegnere e riaccendere il POS della 24350; controllare IP, porta ECR, cavo e alimentazione.
Lab: POS della 37008.
Maurizio: nascondere la carta a POS scollegato; azzerare down_s al boot.
- **Gia' noto:** POS: collegamento col terminale (CG-003, SLIM-4.20.208); POS: get_advanced_config

<a id="cg-004"></a>

### CG-004 · Seriale GMI assente (BG03E): 32996 in 4 accensioni su 5 con recupero esaurito; 37116 e 25158 oggi, recuperate

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-22
- **Macchine:** 25158, 32996, 37116, 77700011, 24338
- **Prove:** 32996 (BG03ER1N), 21/12, durante le riaccensioni di linea (CG-054):
- 15:54: serial_missing, recuperata alle 15:59;
- 16:42: ok;
- 17:01 e 17:14: serial_missing, recuperata alle 17:19;
- 17:42: serial_missing;
- 17:44: serial_recovery_exhausted.
Ultimo report: adapter 'sconosciuto', mod 0, schermata 29.
37116 (BG03ER0O), 22/12: not_enumerated alle 08:54 (uptime 122), reboot alle 08:58, serial_recovery alle 08:59. Sul bus USB solo gli hub e l'ethernet.
25158 (BG03ES5F), 22/12: not_enumerated alle 09:23, reboot alle 09:27, recovery alle 09:28. Il cavo non e' stato cambiato nella visita del 21/12.
- **Ipotesi:** Lotto FT232R BG03E e/o chip alimentato a ritroso dalla GMI. Con accensioni ravvicinate la 32996 fallisce quasi sempre: il budget di 2 riavvii in 24 h non basta. Non confermato.
- **Proposta:** Campo Parma: cavo AL05 su 32996 e 25158 (in particolare la 32996).
Udine: sostituire il BG03ER0O della 37116.
Pi (prossimo rilascio): riavvio anticipato, uhubctl, TX della GMI in high-Z.
- **Gia' noto:** Seriale assente al mattino (serial_missing, not_enumerated)

<a id="cg-005"></a>

### CG-005 · Sottotensione: 24349 ADESSO 10 volte il 21/12; 37111 una sola volta (09:02); 0x50000 su 7 online

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-01 → 2026-12-22
- **Macchine:** 37119, 24349, 24254, 24338, 33089, 20451, 24350, 26087, 23718, 36804, 29597, 25254, 37111, 25356, 77700011, 34602
- **Prove:** Orari locali.
24349, sottotensione ADESSO (0x50005) il 21/12 alle 12:02, 13:32, 15:32, 16:47, 17:17, 18:17, 19:02, 20:47, 21:32 e 22:17, ogni volta rientrata in 15-30 min. Tecnico al menu alle 12:21; le sottotensioni continuano dopo. Ultimo dato alle 22:56 con 0x50000.
37111: solo alle 09:02 di oggi (rientrata alle 09:17). Ora 0x50000, uptime 315676.
0x50000 sulle online: 24338, 24350, 26087 (ieri 0x0), 29597, 33089, 34602 e 37111.
Offline con 0x50005/0x50000: 24254, 23718 e 20451.
- **Ipotesi:** 24349 e 37111: alimentatore o cavo del Pi insufficiente. La visita del 21/12 alla 24349 non l'ha risolto.
- **Proposta:** Hardware/campo, alimentatore e cavo del Pi:
1. 24349 (Parma), urgente;
2. 37111 (Udine);
3. poi 24254, 29597, 24350 e 26087.
- **Gia' noto:** host.throttled 0x50000 (scheda campi); sottotensione sospettata nei flash GMI falliti

<a id="cg-009"></a>

### CG-009 · 24254 (Aprilia): ventisettesima mattina spenta

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-02 → 2026-12-22
- **Macchine:** 24254
- **Prove:** Ultimo report il 25/11 alle 10:26 (0x50005); offline da 38853 min.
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

### CG-018 · Udine: accensioni regolari, 37113 alle 05:42; 37111 sempre accesa

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-09 → 2026-12-22
- **Macchine:** 37113, 37119, 36804, 36805, 37114, 37115, 37116, 37111, 37112, 37008, 28418, 37108, 37109, 37110, 37117, 37118, 23718, 77700011, 24338
- **Prove:** Accensioni di oggi:
- 37113 alle 05:42 (uptime 127);
- 37115 alle 08:06;
- 37109 alle 08:19;
- 37112 alle 08:33;
- 37119 alle 08:44;
- 37114 alle 08:47;
- 36804 alle 08:52;
- 37116 alle 08:54 (seriale assente, CG-004);
- 36805 alle 09:03.
37111: uptime 315676 (accesa dal 18/12).
37113 offline a tratti (CG-020); 6 approvate su 10.
Ancora offline: 37108, 37110, 37117 e 37118 dal 20/11; 23718 dal 18/11.
- **Ipotesi:** 37113: timer o alimentazione propria diversi dalle altre, rete instabile.
37111: timer non attivo o alimentazione separata. Non confermato.
- **Proposta:** Udine:
- 37113: timer, router e SIM;
- 37111: alimentatore e timer;
- 37116: cavo (CG-004);
- 36804: tramoggia monete (CG-014).
- **Gia' noto:** golden SD (CG-<seriale>); Aggiornamenti bloccati; gmi_hostlink

<a id="cg-020"></a>

### CG-020 · Rete: DNS di gitlab-dev irraggiungibile da tutta la flotta il 21/12 14:17-15:14; 21784 e 37113 offline a tratti

- **Area:** hardware · **Gravita':** high · **Visto:** 2026-11-11 → 2026-12-22
- **Macchine:** 21784, 37113, 24349, 29597, 29598, 25355, 21786, 32995, 33957, 37141, 36805, 37115, 37116
- **Prove:** 21/12, tra le 14:17 e le 15:14: 'Could not resolve host gitlab-dev.dedemapp.com' contemporaneo, tutto rientrato. Macchine:
- 24866 e 29597 (Aprilia);
- 37116 e 37115 (Udine);
- 25356, 25355 e 33180 (Tiburtino);
- 28419, 32995, 24349 e 36842 (Parma);
- 28418 e 33335 (lab).
Udine in serata, DNS ripetuti su 37115, 37116, 36805 e 37113 (21:11-23:44); alert updater_failing della 36805 chiuso alle 21:47.
21784:
- un solo boot (verso le 09:19);
- offline a tratti (ultimi report 12:33, 16:12, 17:46 e 19:59);
- 443 non raggiungibile alle 11:13, 13:59 e 18:57;
- oggi reboot alle 09:19, offline da 39 min alle 10:00.
37113: offline a tratti (10:21, 14:44, 16:49, 19:52, 23:27, 06:13, 07:14); 443 non raggiungibile alle 22:15, 22:54, 23:27, 07:14 e 08:46.
- **Ipotesi:** Il guasto delle 14:17-15:14 e' lato server/DNS (tutti i centri insieme), non le SIM.
21784 e 37113: LTE instabile. Ieri sulla 21784 nessun riavvio in giornata. Non confermato.
- **Proposta:** Maurizio:
- non contare nell'avviso updater i fallimenti DNS simultanei su piu' centri;
- verificare il DNS di gitlab-dev il 21/12 alle 14-15.
Campo: router e SIM di 21784 (Tiburtino) e 37113 (Udine).
- **Gia' noto:** Aggiornamenti bloccati (update_failed, rete/SIM)

<a id="cg-029"></a>

### CG-029 · 24349 (Parma): vende (7 su 10 il 21/12), 10 sottotensioni dopo la visita del tecnico

- **Area:** campo · **Gravita':** high · **Visto:** 2026-11-19 → 2026-12-22
- **Macchine:** 24349
- **Prove:** 21/12:
- reboot alle 10:26 (uptime 131), avvio_app sbloccato in 11 s;
- menu tecnico alle 12:21-12:23;
- 10 transazioni tra le 11:28 e le 20:17: 7 approvate (7 carte, card_activity ok 4), 3 annullate;
- 10 sottotensioni ADESSO (CG-005).
Ultimo report alle 22:56. Oggi alle 10:00 offline: di solito si accende verso le 10:25.
- **Ipotesi:** La macchina vende. L'alimentatore del Pi resta insufficiente.
- **Proposta:** Campo Parma: cambiare alimentatore e cavo del Pi; sistemare il timer (accensione alle 10:25).
- **Gia' noto:** collegata a CG-005

<a id="cg-030"></a>

### CG-030 · 21784: altri 6 codice 20 il 20/12, nessuna carta approvata dal 20/11

- **Area:** pos · **Gravita':** high · **Visto:** 2026-11-20 → 2026-12-20
- **Macchine:** 21784
- **Prove:** 20/12:
- 16 transazioni: 10 cash approvate e 6 carte 'POS non configurato (codice 20)' (2 alle 10:24, 4 alle 19:05);
- card_activity ok 0, ko 6.
POS IDLE connesso, terminale 58127169, TID 75501208, senza elenco acquirer.
Ultima carta approvata il 20/11.
- **Ipotesi:** Il terminale ha perso la configurazione dell'acquirer. Non confermato.
- **Proposta:** Hardware/POS: riconfigurare l'acquirer del 58127169 e fare una carta di prova.
Maurizio: nascondere la carta dopo un codice 20.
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

<a id="cg-054"></a>

### CG-054 · Parma: 28416, 28417 e 32996 spente e riaccese 5 volte insieme il 21/12 (15:54-17:42), offline dalle 18:00, non accese stamattina

- **Area:** campo · **Gravita':** high · **Visto:** 2026-12-21 → 2026-12-22
- **Macchine:** 28416, 32996, 28417
- **Prove:** 21/12, riaccensioni simultanee delle tre (uptime 108-126 s): 15:54, 16:42, 17:01, 17:14 e 17:42.
Alert reboot_storm e app_restart_storm su tutte e tre.
Tecnico:
- 28417: menu aperto alle 16:21, 16:42 e 17:21-17:27;
- 28417: avvio_gmi alle 16:20.
Vendite:
- 28416: 1 (17:01);
- 28417: 4 (17:26-18:05);
- 32996: 4 (16:00-17:26).
Ultimi report alle 17:59-18:00; oggi alle 10:00 offline da ~960 min.
Le altre di Parma accese tra le 08:26 (25157) e le 09:23 (25158).
Ultimo stato:
- 28416: schermata 72, tramogge 0,1,0;
- 32996: seriale assente, recupero esaurito (CG-004).
- **Ipotesi:** Intervento sulla linea o sul timer di queste tre: interruttore manovrato piu' volte con il tecnico presente. Dopo le 18:00 la linea e' rimasta spenta oppure il timer e' stato lasciato in un orario sbagliato. Non confermato.
- **Proposta:** Campo Parma, oggi:
- chiedere al tecnico cosa ha fatto ieri sulla linea;
- riaccendere e controllare il timer delle tre;
- verificare la tramoggia monete della 28416.
Ricontrollare nel pomeriggio.
- **Gia' noto:** Seriale assente al mattino (32996)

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

<a id="cg-012"></a>

### CG-012 · Codice 31 su tre POS di Udine il 21/12: 36805 (5), 37115 (3), 37113 (1)

- **Area:** pos · **Gravita':** medium · **Visto:** 2026-11-04 → 2026-12-21
- **Macchine:** 24254, 28418, 33957, 24866, 29597, 23718, 58888999, 33089, 25356, 24349, 37113, 36805, 37115
- **Prove:** 21/12, 'rifiutata dalla banca (codice 31)':
- 36805 (58795441): 17:18, 17:19 (2), 19:40 (2); 10 approvate su 16;
- 37115 (58794839): 14:34 (2), 14:35; 5 approvate su 9;
- 37113 (58793281): 16:15; 6 approvate su 10.
In precedenza solo la 37113 (13/12 e 20/12).
Nessun codice 31 fuori Udine.
Acquirer elencati uguali alle altre macchine.
- **Ipotesi:** Tentativi a gruppi di 2-3 nello stesso minuto: probabilmente la stessa carta o lo stesso circuito non accettato dall'acquirer dei terminali di Udine. Le altre carte passano. Non confermato.
- **Proposta:** POS/acquirer: controllare nei giornali dei terminali 58795441, 58794839 e 58793281 carta e circuito dei codice 31, e se i TID di Udine hanno un circuito non abilitato.
- **Gia' noto:** POS: altri errori

<a id="cg-014"></a>

### CG-014 · Tramogge: 25355 a posto; 21784 sulla 72 e 36804 sulla 21 (monete a 0); 34601 ancora monete a 0

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-11-05 → 2026-12-22
- **Macchine:** 24349, 24338, 37008, 33180, 20451, 36842, 37112, 25158, 32996, 24866, 36804, 28417, 34601, 21784, 28416
- **Prove:** Oggi:
- 25355: schermata 70, tramogge 1,1,0 (ieri 71); 8 su 8 il 21/12;
- 21784 (MOD12): schermata 72, tramogge 0,1,0; 6 cash il 21/12;
- 36804 (MOD5): schermata 21, tramogge 0,1,0; 26 su 28;
- 34601 (MOD5): schermata 21, tramogge 0,1,0; 6 su 7;
- 28416: ultimo dato con 72 e 0,1,0 (CG-054);
- 33180: mod 2, schermata 40, tramogge 1,0,0, pos-engine inactive; 12 cash;
- 37008 (lab): 71 con 1,0,0.
33957: hopper 1 e 2 riempiti dal tecnico alle 10:38 del 21/12.
- **Ipotesi:** 21784, 36804, 34601 e 28416: tramoggia monete (primo valore) vuota o in errore.
25355: rifornita.
- **Proposta:** Tramoggia monete:
- Tiburtino: 21784;
- Udine: 36804;
- Roma: 34601;
- Parma: 28416.
Confermare che la mod 2 della 33180 e' voluta.
- **Gia' noto:** Schermata 72 'solo tessere' (MOD12); Banda 'LA MACCHINA NON DA' RESTO'

<a id="cg-016"></a>

### CG-016 · Errori seriali: ore in crescita su 37008 (209), 37111 (207), 34600 (146), 37141 (78); 29598 ne 216

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-11-06 → 2026-12-22
- **Macchine:** 28418, 29598, 37008, 24338, 37111, 37141, 21784, 20451, 29597, 37119, 34600, 33335
- **Prove:** Oggi, tra parentesi ieri:
- 37008: ore 209 (167);
- 37111: ore 207 (150);
- 34600: ore 146 (114);
- 37141: ore 78 (71).
Lab, uptime ~96000:
- 28418: fe 16, ne 4, ore 42 (test 8.4 del 18/12 KO);
- 24338: ore 39;
- 33335: fe 30, ore 34.
29598: ne 216 a uptime 11027 (ieri 180 a 11082).
- **Ipotesi:** Gli ore crescono sulle macchine accese a lungo, con ritmo diverso per GMI.
29598: rumore che cresce ogni mattina. Non confermato.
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

### CG-022 · gmi_hostlink: avvii regolari; pi_tx_gap alto su 36842 (21,8 s), 21784 (24,7 s), 25356 (13,2 s)

- **Area:** pi · **Gravita':** medium · **Visto:** 2026-11-12 → 2026-12-22
- **Macchine:** 37111, 37112, 37113, 37114, 36804, 36805, 37115, 37116, 37119, 33089, 33180, 24349, 37109, 33957, 34602, 34600, 34601, 36842, 32995, 28416, 25254, 21784, 29597, 25356, 24350, 33090, 24866
- **Prove:** Accensioni avvio_app di oggi sbloccate in 9-11 s con pi_tx_gap 5,0, tranne:
- 36842 alle 09:09: pi_tx_gap 21,8 s, app_uptime 38;
- 21784 alle 09:19: 24,7 s, app_uptime 41;
- 25356 alle 06:53: 13,2 s (ieri 14,6).
33090 oggi regolare (5,0).
avvio_gmi a meta' giornata il 21/12:
- con tecnico al menu: 25158 (13:33, 13:36), 36842 (15:14), 28417 (16:20);
- 37109 oggi alle 08:58 (menu alle 08:48);
- 29597 alle 20:16 dopo un errore di erogazione (CG-033);
- 25157 alle 11:10 senza menu.
Nessun 'linea' ne' 'pi_fermo'.
- **Ipotesi:** La protezione funziona. Il primo avvio dell'app a volte ritarda il primo #IAH di 13-25 s, su macchine diverse (25356 ricorrente). Non confermato.
- **Proposta:** Maurizio: capire cosa rallenta l'avvio dell'app (25356, 36842, 21784).
- **Gia' noto:** Pagamenti bloccati perche' la GMI non sente il Pi (evento gmi_hostlink)

<a id="cg-033"></a>

### CG-033 · GMI che si riavvia ~3 minuti dopo un errore di erogazione con monete non pagate: terzo caso in campo, 29597 il 21/12 alle 20:13-20:16

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-11-29 → 2026-12-21
- **Macchine:** 33089, 28416, 37119, 29597, 33335
- **Prove:** 29597 (Aprilia, fw 4.21.03), 21/12:
- 20:13: payout_error, cmd e 100, prod 1, sn3 105BB6; hpp due 1000, rem 1000, unp 1000; t0 paid 500;
- 20:16: avvio_gmi con gmi_boot_ago 36 s, app_uptime 21785, last_rx '#FDT0 0 0 0 0 0';
- 20:17: sblocco in 21 s.
Transazione delle 20:13 approvata. Oggi schermata 70, tramogge 1,1,0.
Casi precedenti:
- 28416 il 20/12 (18:14 -> 18:17, 101, sn3 129CE2);
- 33335 in lab il 17/12;
- 29597 il 15/12.
Nessun #TRCFLT ne' FAULT_REPORT.
- **Ipotesi:** Dopo un errore di erogazione con monete non pagate (unp > 0) la GMI si riavvia circa 3 minuti dopo: probabile watchdog nella gestione dell'errore. Succede anche con codice 100, non solo 101, e con tre hopper diversi: sembra firmware. Non confermato.
- **Proposta:** Maurizio:
- log del Pi della 29597 (21/12, 20:12-20:17) e della 28416 (20/12, 18:14-18:18);
- riprodurre sulla 33335 un errore 100/101 con unp > 0, registrando l'uscita della GMI.
Campo Aprilia: hopper della 29597.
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

### CG-045 · Cinecittadue: 34600 accesa da ~97 ore, quarta notte senza spegnimento

- **Area:** campo · **Gravita':** medium · **Visto:** 2026-12-09 → 2026-12-22
- **Macchine:** 34600, 34601, 34602
- **Prove:** 34600:
- uptime 347632 s alle 09:52 (accesa dal 18/12 verso le 09:20);
- 21/12: 12 su 12 (4 carte);
- ore 146 (ieri 114).
34601 accesa alle 07:12, tramogge 0,1,0. 34602 accesa alle 08:42, 0x50000.
- **Ipotesi:** NIGHT_SHUTDOWN non ha effetto sulla 34600, oppure il timer non toglie corrente. Non confermato.
- **Proposta:** Maurizio: verificare NIGHT_SHUTDOWN sulla 34600.
Roma: timer e alimentazione della 34600.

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

### CG-011 · Dashboard: il device della 33326 ora e' la 33335 (chiave non corrisponde, comandi pendenti); restano macchine senza centro

- **Area:** dashboard · **Gravita':** low · **Visto:** 2026-11-04 → 2026-12-18
- **Macchine:** 24338, 28418, 33335, 37008, 77700011, 37108, 37109, 37110, 37117, 37118, 20451, 21786
- **Prove:** Device 27192bb4 (ex 33326, offline dal 18/11): dal 17/12 alle 11:11 riporta MHD 33335.
- device_key_mismatch alle 11:12, avviso ancora aperto;
- REBOOT e GIT_BRANCH pendenti dalle 11:23 e dalle 11:13 del 17/12;
- centro null, branch beta.
Centro null anche su 24338, 28418, 37008, 37108, 37109, 37110, 37117, 37118, 20451 e 21786.
- **Ipotesi:** In lab sulla 33326 e' stata montata o riprogrammata un'altra GMI (33335): la chiave fleet e' legata al vecchio MHD.
- **Proposta:** Dashboard/Maurizio:
- riallineare la chiave della 33335 e annullare REBOOT e GIT_BRANCH pendenti se non servono;
- ritirare la 33326;
- centro a 37109 e 21786;
- marcare 'banco' le macchine di lab;
- ripulire 99999901.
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

<a id="cg-049"></a>

### CG-049 · GMI che si riavvia da sola senza errore 101 (26087, 24866): nessun nuovo caso; 25157 il 21/12 alle 11:10 da chiarire

- **Area:** firmware · **Gravita':** medium · **Visto:** 2026-12-17 → 2026-12-21
- **Macchine:** 26087, 24866, 25157
- **Prove:** 26087 e 24866: nessun avvio_gmi il 20, il 21 e il 22/12 fino alle 10:00.
25157 (Parma), 21/12 alle 11:10:
- avvio_gmi, gmi_boot_ago 36 s, app_uptime 9962;
- sblocco in 6 s;
- nessun menu tecnico ne' errore di erogazione.
Quel giorno un tecnico era a Parma (menu su 24349 alle 12:21, 25158, 36842 e 28417), con riavvii della GMI su 25158 e 36842.
Vendite 21/12: 26087 1 su 3 (2 annullate); 24866 13 su 13.
- **Ipotesi:** 26087/24866: watchdog o calo di alimentazione della GMI.
25157: probabilmente legata all'intervento a Parma, non confermato.
- **Proposta:** Chiudere domani se 26087 e 24866 restano senza casi.
Chiedere al tecnico di Parma se ha toccato la 25157 verso le 11:10.
Maurizio: log della 26087 (17-18/12) e della 24866 (19/12 alle 16:11).
- **Gia' noto:** Riavvii della GMI; Pagamenti bloccati perche' la GMI non sente il Pi (avvio_gmi)

<a id="cg-052"></a>

### CG-052 · 37109: secondo giorno senza errori seriali (fe 2, ne 0)

- **Area:** hardware · **Gravita':** medium · **Visto:** 2026-12-20 → 2026-12-20
- **Macchine:** 37109
- **Prove:** Oggi fe 2, ne 0, ore 2 a uptime 2835 (ieri fe 4; il 20/12 fe 15405).
Oggi accesa alle 08:19; menu tecnico alle 08:48; avvio_gmi alle 08:58; reboot alle 09:08.
21/12: 56 transazioni, 55 approvate (14 carta).
POS: avviso get_advanced_config alle 09:32, ma IDLE connesso.
- **Ipotesi:** Disturbo limitato al 20/12 mattina. Gli interventi di oggi fanno pensare a un controllo sul posto. Non confermato.
- **Proposta:** Chiudere se resta pulita anche domani.
Campo: dire cosa e' stato fatto stamattina e dove si trova la macchina (centro null).
- **Gia' noto:** Aggiornamento firmware GMI che fallisce (linea disturbata); Credito sbagliato dalla GMI (#ERR-CRC)

<a id="cg-053"></a>

### CG-053 · Tornello 37141 (Monza): nessun nuovo gate_short_change, 23 su 23 il 21/12

- **Area:** campo · **Gravita':** low · **Visto:** 2026-12-20 → 2026-12-20
- **Macchine:** 37141
- **Prove:** Caso del 20/12 alle 17:27: gate_short_change {due 100, paid 0, missing 100}.
21/12: 23 transazioni approvate (21 cash, 2 carta), nessun gate_short_change.
Oggi schermata 160, tramogge 1,0,0.
- **Ipotesi:** Hopper rifornito o caso isolato; non si sa se c'e' stato un intervento.
- **Proposta:** Chiudere dopo altri 2 giorni senza gate_short_change. Campo Monza: confermare il rifornimento.
- **Gia' noto:** MOD10 Tornello (gate_short_change)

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
