# Carrier GrammoDSP A0

[Bozza KiCad](carrier.kicad_pcb) · [Tabella completa pad e reti](cablaggio.csv) · [Distinta](../../docs/hardware/acquisti.md)

Ingombro proposto 100 × 65 mm, due strati, quattro fori Ø3,2 mm a 4 mm dagli angoli. Vista componenti, USB in alto. I pad quadrati sono il pin 1, i numeri aumentano verso il basso sui connettori. Le coordinate CSV sono assolute nel disegno KiCad. Per la millefori usare i **nomi delle reti** per collegare tra loro i pad omonimi, adattando le posizioni alla griglia. Il trattino significa lasciare libero.

| Porta | Pin in ordine | Uso |
|---|---|---|
| J1 | SYS, GND, EN | Cavo corto verso PowerBoost 5V, GND, EN |
| J2 | EN, GND | Contatto chiuso per spegnere |
| J3 | SYS, GND, IN_L, IN_R | Pre esterno, pin 4 libero in mono |
| J4 | OUT_L, GND, OUT_R | Jack TRS tip, sleeve, ring |
| J5 | ENC_A, ENC_B, PUSH, GND | Encoder, comune e ritorno pulsante condivisi |
| J6 | VA3, AUX, GND | Potenziometro ADC opzionale |
| J7 | TX, RX, GND | Debug TTL 3,3 V |

Montare prima le femmine usando i moduli spenti come dima, poi rimuoverli. Verificare con il tester continuità, polarità D1 e C1, masse dei pin 20 e 40, assenza di corto SYS/GND. Collegare il pre vicino al jack con cavo schermato, il boost sul lato opposto. Batteria, boost e pre sono fissati al box, fuori dalla carrier. Evitare che la corrente impulsiva del boost percorra il ritorno del pickup.

**Stato** — posizionamento e reti logiche, senza piste, piani di rame, schema KiCad o DRC. Non mandare in produzione. I footprint sono segnaposto THT. Verificare accesso USB, ingombri reali, pad, diametri, serigrafie, antenna e fori con una stampa 1:1. Poi disegnare lo schema, allineare le impronte, aggiungere piano GND continuo, instradare con ritorni corti ed eseguire ERC/DRC. Per rigenerare da Python 3 usare `python3 hardware/carrier/genera.py` dalla radice. Sovrascrive PCB e CSV, salvare separatamente eventuali modifiche manuali.
