# Moduli e comandi

## Perché Seed3 da 65 MB

| Modulo | Conseguenza per questa box |
|---|---|
| [Seed3](https://docs.daisy.audio/hardware/Seed3/) | Due file da 20 a passo 2,54 mm, interasse 15,24 mm. Codec stereo, USB-C, Cortex-M7 a 480 MHz, flash 8 MB. La variante con SDRAM lascia spazio a registrazione, campioni e confronti tra filtri. La versione da 1 MB è sensata per soli biquad. |
| [Seed2 DFM](https://daisy.audio/products/daisy-seed2-dfm) | I/O differenziali interessanti per una scheda dedicata. Anche l'impronta PTH del [pacchetto KiCad](https://daisy.nyc3.cdn.digitaloceanspaces.com/libraries/DaisyKiCad-main.zip) usa contatti a 1,27 mm. Richiede adattatore e revisione analogica. |
| [Patch Submodule](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/patch-sm/ES_Patch_SM_datasheet_v1.0.5.pdf) | Socket 2×5 comodi ma distribuiti sulla carrier. Livelli Eurorack, CV/gate e alimentazioni ±12 V per lo stadio analogico complicano la batteria. |

La [guida alle schede](https://docs.daisy.audio/hardware/) distingue gli impieghi. La disponibilità è nella [lista acquisti](acquisti.md). Evitare sostituzioni automatiche in ordine.

## Collegamenti vincolanti A0

Vista dall'alto con entrambe le USB in alto. Numerazione fisica Seed3 da 1 in alto a sinistra a 20 in basso a sinistra, poi da 21 a 40 risalendo a destra. [Datasheet, pp. 5–12](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf) e [CSV ufficiale](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Seed3_pinout.csv).

| Seed3 fisico / nome | Collegamento |
|---|---|
| 7 D6 | READY da XIAO D1 GPIO2, R2 10 kΩ a massa |
| 8 D7 | CS attivo basso verso D0 GPIO1, R1 10 kΩ a 3V3D |
| 9 D8, 10 D9, 11 D10 | SPI1 SCK, MISO, MOSI ↔ XIAO D8 GPIO7, D9 GPIO8, D10 GPIO9 |
| 14 D13, 15 D14 | USART1 TX, RX di riserva su J7 |
| 16, 17 / 18, 19 | IN L,R da J3 / OUT L,R su J4 |
| 20 AGND, 40 DGND | Collegare entrambi esternamente al piano comune, massa prima di VIN |
| 21 3V3A, 22 A0 | J6 per comando ausiliario 0–3,3 V, lasciato libero |
| 23 D16, 24 D17, 25 D18 | J5 fasi A, B e pulsante attivo basso |
| 38 3V3D, 39 VIN | Uscita solo per pull-up / ingresso SYS |

Logica a 3,3 V. Non unire le uscite 3V3 dei moduli. Usare due [XIAO ESP32-S3 standard](https://statics3.seeedstudio.com/fusion/opl/datasheet/113991114.pdf) con antenne collegate prima di trasmettere. Portare l'antenna interna lontano dal jack, fuori dal metallo o dietro plastica. Verificare [quote del lotto XIAO](https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf) con i pin inseriti negli zoccoli prima di saldare.

## Pannello

- **Gain** con [Bourns PTV09A-4020F-B103](https://www.bourns.com/pdfs/PTV09.pdf), lineare da 10 kΩ, arresti a circa 280°. Il potenziometro è sulla schedina del pre e regola il guadagno prima della conversione. Posizione fisica sempre valida, lettura remota assente. Un [encoder assoluto AS5600](https://wiki.seeedstudio.com/Grove-12-bit-Magnetic-Rotary-Position-Sensor-AS5600/) richiederebbe albero con battute aggiunte e uno stadio a guadagno programmabile per ottenere lo stesso effetto. J6 permette in futuro un secondo potenziometro per il trim DSP.
- **Curve** con PEC11R-4215K-S0024 incrementale. Comune e secondo contatto del pulsante a massa, pull-up interni su A/B/SW. Campionare a 2 kHz, scartare transizioni Gray impossibili, contare un ciclo completo per scatto dopo verifica al banco. Debounce pulsante 20 ms. Scatto per cambiare curva, pressione per bypass EQ, pressione lunga per salvare. I 24 scatti si ripetono a ogni giro. Per conoscere il preset senza PC usare il LED utente con 1–5 lampeggi al cambio. Per scritte fisse sulla manopola servirebbe un selettore assoluto.
