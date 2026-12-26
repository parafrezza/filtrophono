# Documento Progettuale: Node Audio & Preamplificatore DSP per Grammofono (STM32H7)

## 1. Obiettivo del Progetto
Realizzare un nodo audio embedded basato su microcontrollore **STM32H7** in grado di svolgere due funzioni principali (singolarmente o combinate):
1. **Preamplificatore ed Equalizzatore DSP per Grammofono:** Acquisire il segnale da un grammofono modificato con pickup (magnetico MM o piezoelettrico/ceramico), applicare in tempo reale curve di equalizzazione digitali (RIAA o curve storiche 78 giri come Columbia, Decca, Victor) e filtri di pulizia (subsonic/rumble, passa-basso dinamico, de-click), restituendo un'uscita di linea pulita.
2. **Edge Audio Server / Trigger Node:** Ricevere comandi di rete per riprodurre tracce audio memorizzate localmente con determinismo temporale, bassa latenza e accensione istantanea.

---

## 2. Architettura Hardware

### 2.1 Scelta della Piattaforma: STM32H7
La serie **STM32H7** (Arm Cortex-M7 fino a 480–550 MHz con FPU a doppia precisione IEEE 754 e istruzioni DSP/SIMD) è stata scelta perché garantisce:
* Calcolo di filtri biquad IIR in **doppia precisione (64 bit)** senza errori di quantizzazione alle basse frequenze.
* Memoria **ITCM / DTCM** a zero wait-state per routine DSP deterministiche.
* Latenza complessiva ingresso-uscita inferiore al millisecondo.
* Nessun rischio di corruzione file system allo spegnimento improvviso (a differenza di una SBC Linux).

### 2.2 Catena del Segnale Audio (Preamplificatore DSP)
```text
[Pickup Grammofono]
       │
       ▼
[Stadio Analogico Piatto (Op-Amp)]  ──► Adattamento impedenza (47 kΩ MM / ≥1 MΩ Piezo) + guadagno lineare
       │
       ▼
[ADC Audio 24-bit / 96 kHz]         ──► Conversione Analogico/Digitale (es. integrato su Daisy o PCM1808)
       │ (I2S / SAI + DMA)
       ▼
[STM32H7 - Motore DSP]              ──► EQ RIAA / 78 giri + Filtro Subsonic + De-click/De-hiss
       │ (I2S / SAI + DMA)
       ▼
[DAC Audio 24-bit]                  ──► Conversione Digitale/Analogica (es. integrato su Daisy o PCM5102A)
       │
       ▼
[Uscita di Linea (~2 Vrms)]
```

> **Nota critica (Headroom):** Poiché il segnale viene digitalizzato *prima* della de-enfasi RIAA, la registrazione originale presenta i bassi attenuati (~$-20\text{ dB}$) e gli alti enfatizzati (~$+20\text{ dB}$). Lo stadio d'ingresso analogico deve mantenere un margine di *headroom* sufficiente affinché i picchi sulle alte frequenze non portino l'ADC in *clipping*.

### 2.3 Connettività di Rete (Modulo Opzionale)
La famiglia STM32H7 non integra radio Wi-Fi/BLE. Per l'integrazione in rete come nodo di media serving:
* **Wireless (Wi-Fi/BLE):** Affiancare un co-processore **ESP32-C3 / C6 / S3** via **UART** (per comandi leggeri/OSC/JSON) o **SPI** (per trasferimento file).
* **Cablata (massima affidabilità e sync):** Utilizzare il MAC Ethernet nativo dell'H7 abbinato a un PHY esterno (**LAN8742A** o **RTL8201**), con supporto hardware **IEEE 1588 (PTP)**.

---

## 3. Distinta Base (BOM) per Prototipo su Breadboard

| Ruolo | Componente | Note tecniche | Prezzo stimato |
| :--- | :--- | :--- | :--- |
| **Cervello (Opzione 1 - Audio)** | **Electrosmith Daisy Seed** | STM32H750 + 64 MB SDRAM + 8 MB Flash + **Codec audio 24-bit/96kHz integrato** | **~45 €** |
| **Cervello (Opzione 2 - ST)** | **STM32H750B-DK** *(o Nucleo-H7)* | Discovery Kit all-in-one (codec WM8994, SDRAM, Ethernet, display) | **~133–140 €** *(+ IVA)* |
| **ADC Audio (solo se non usi Daisy)** | **Modulo Breakout PCM1808** | Stereo 24-bit / 96 kHz, ingresso single-ended → I2S | **~2,50 – 3,00 €** |
| **DAC Audio (solo se non usi Daisy)** | **Modulo Breakout PCM5102A** | Stereo 24-bit, uscita di linea 2.1 Vrms pulita, no I2C | **~3,20 – 5,00 €** |
| **Stadio d'ingresso (Preamp piatto)** | **Op-amp NE5532P o OPA2134PA** (DIP-8) | Doppio op-amp a basso rumore per adattare l'impedenza del pickup | **~1,00 – 4,00 €** |
| **Alimentazione Op-amp** | **2x Batterie 9V** o DC-DC isolato | Alimentazione duale pulita ($\pm 9\text{ V}$ o $\pm 12\text{ V}$) per evitare ronzii USB | **~5,00 – 10,00 €** |
| **Passivi** | Kit resistenze 1% + condensatori film/ceramici | $47\text{ k}\Omega$ (MM) o $\ge 1\text{ M}\Omega$ (piezo), $100\text{ nF}$ disaccoppiamento | **~5,00 – 8,00 €** |
| **Connettori** | 2x prese **RCA** + jack 3.5 mm | Ingresso pickup (con morsetto di massa GND) e uscita linea | **~3,00 – 5,00 €** |
| **Prototipazione** | Breadboard 830 punti + jumper corti | Cavi corti per minimizzare disturbi su audio e clock I2S | **~6,00 – 10,00 €** |

* **Totale stimato (setup con Daisy Seed):** ~65–75 €
* **Totale stimato (setup con Nucleo-H7 + moduli I2S):** ~55–70 €

---

## 4. Note Critiche di Implementazione

### 4.1 Hardware / Analogico
* **Eliminazione del ronzio (50 Hz):** Su breadboard, alimentare lo stadio op-amp inizialmente con **due batterie da 9V in serie** ($\pm 9\text{ V}$ con massa centrale) per eliminare i *ground loop* provenienti dalla porta USB del PC.
* **Schermatura e masse:** Collegare la massa del braccio/pickup in un unico punto (configurazione *star ground*) vicino allo stadio d'ingresso analogico.

### 4.2 Firmware (STM32H7)
* **Coerenza D-Cache e DMA:** Allocare i buffer DMA audio in regioni di memoria marcate come *non-cacheable* tramite la **MPU (Memory Protection Unit)**, oppure gestire esplicitamente le chiamate di `Clean` / `Invalidate` della D-Cache per evitare click, glitch o dati obsoleti.
* **Toolchain consigliata:**
  * Se si usa **Daisy Seed:** `libDaisy` + `DaisySP` (C++) tramite VS Code / PlatformIO.
  * Se si usa **Nucleo / Discovery:** `STM32CubeIDE` / `STM32CubeMX` (HAL/LL) oppure **Zephyr RTOS** / **FreeRTOS**.

---

## 5. Roadmap degli Esperimenti
- [ ] **Step 1 - Setup ambiente:** Configurare la toolchain e testare un semplice *audio pass-through* (ingresso → buffer DMA → uscita) senza elaborazione.
- [ ] **Step 2 - Stadio analogico:** Costruire su breadboard il preamplificatore piatto per il tipo di pickup scelto (MM o piezo) alimentato a batteria e verificare i livelli sull'ADC.
- [ ] **Step 3 - Filtri DSP:** Implementare i filtri biquad IIR a 64 bit per la curva RIAA e il filtro subsonic (20–30 Hz).
- [ ] **Step 4 - Curve selezionabili:** Aggiungere un selettore (pulsante o comando seriale/rete) per commutare al volo tra diverse curve storiche per 78 giri.
- [ ] **Step 5 - Integrazione Rete:** Collegare un ESP32 via UART/SPI (o usare la porta Ethernet) per il controllo remoto dei preset e il trigger di file audio da memoria locale.