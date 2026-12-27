# GrammoDSP · Nodo audio per grammofono

La revisione A0 serve a provare un ingresso mono per testina magnetica MM o piezo a contatto, equalizzare in tempo reale e ascoltare in doppio mono su un ingresso di linea. Il secondo canale resta accessibile per misure o una futura scheda stereo. In modalità riproduttore, il nodo potrà anche ricevere trigger per campioni locali.

```text
jack TS → carico MM/piezo + gain analogico → Seed3 ADC L → DSP → DAC L/R → linea
                                              ↑ SPI                  ↑
PC → USB → XIAO ⇄ ESP-NOW ⇄ XIAO interno ──────┘        encoder → preset DSP
USB Micro-B → PowerBoost 1000C ⇄ pacco 1S
                     └─ 5,2 V commutati → Seed3, radio e pre
```

## Documentazione di progetto

| Per decidere o costruire | Documento |
|---|---|
| Cosa ordinare e cosa aspettare | [Acquisti e disponibilità](hardware/acquisti.md) |
| Confronto Daisy, socket, pin e comandi | [Microcontrollori](hardware/microcontrollori.md) |
| Batteria, alimentazione USB, spegnimento e prove | [Alimentazione](hardware/alimentazione.md) |
| Impedenza, guadagno, protezioni e livelli | [Preamplificatore](hardware/preamp.md) |
| Montaggio su millefori e bozza KiCad | [Carrier A0](../hardware/carrier/README.md) |
| Elaborazione, curve e collaudo | [Firmware audio](software/audio.md) |
| Controllo dal PC, memoria e caricamento | [Protocollo](software/controllo.md) |

## Sequenza di lavoro

1. Provare encoder e collegamento radio su banco. Confermare tipo di trasduttore, ampiezza di picco, capacità del piezo e spazio nel box.
2. Quando arriva la Seed3, fare il loopback di linea con sorgente attenuata. Misurare fondo, clipping e latenza. Nessun ADC o DAC esterno da acquistare per A0.
3. Provare il pre separatamente a 5 V da banco. Confrontare entrambi i carichi, poi acquisire senza EQ. Aggiungere i filtri uno alla volta.
4. Integrare radio e batteria. Ripetere le misure con radio attiva e in carica prima di fissare il layout.
5. Aggiungere upload e trigger. Per sincronizzazione tra più nodi valutare in seguito Ethernet con PHY e PTP. Il tempo di consegna di un pacchetto radio varia.

Il progetto è in fase di progettazione. Stock, quote meccaniche e risultati misurati vanno riconfermati prima della produzione.
