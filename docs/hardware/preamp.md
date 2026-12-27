# Ingresso mono e preamplificatore piatto

## Il selettore serve se cambiamo sorgente

La resistenza di carico influenza il segnale prima dell'ADC. Per una MM seguire il costruttore, ad esempio [AT95E](https://docs.audio-technica.com/eu/AT95E_Manual_10LAN_112301311_V1_V170720.pdf) specifica 47 kΩ. Contano anche induttanza e capacità totale di cavetto, ingresso e protezioni. Prevedere piazzole C0G vuote per la capacità mancante. Per una MC a bassa uscita occorre rivalutare rumore e guadagno.

Un piezo passivo si comporta in prima approssimazione come una sorgente in serie a una capacità. Con 10 nF e cavo trascurabile, f₋₃dB ≈ 1/(2πRC) passa da 339 Hz a 47 kΩ a 7,2 Hz a 2,2 MΩ. Con 1 nF anche 2,2 MΩ tagliano a 72 Hz. Misurare la capacità e valutare 10 MΩ o un buffer vicino al disco. Un piezo appoggiato al piatto misura vibrazioni meccaniche e risonanze. Partire in Flat, senza attribuirgli automaticamente la curva del disco. Un microfono electret o un'uscita attiva richiedono una verifica diversa.

## Schema di banco A0

Una schedina accanto al jack TS e alla manopola, cablaggi di retroazione di pochi millimetri. [OPA2320AID](https://www.ti.com/product/OPA2320) su adattatore SOIC-8, ingresso CMOS, alimentazione massima operativa 5,5 V. Controllare i transitori di SYS. Un canale crea il riferimento, l'altro amplifica.

```text
SYS → 22 Ω → VPRE → 47 µF || 100 nF a GND, vicini a U3 pin 8 (4 a GND)
VPRE → 10 k → nodo M → 10 k → GND, M → 10 µF → GND
U3B: 5=M, 6 unito a 7, 7=VREF ≈ VPRE/2

tip → 1 k → protezione → 1 µF film → IN+ (U3A pin 3)
IN+ → 2,2 M → VREF
IN+ → 47 k → polo A chiuso solo su MM → VREF
OUT (1) → 3,3 k → P1 0…10 k → IN− (2)
IN− → comune polo B → 330 Ω (MM) oppure 10 k (piezo) → VREF
OUT → 100 Ω → 10 µF (+ lato op-amp) → J3.3 IN_L
sleeve → GND, J3.2 → GND, J3.1 → SYS
```

S1 DPDT ON–ON. Collegare cursore di P1 a un estremo, orientare per aumentare Rf in senso orario. Il carico MM nominale al jack vale 1 kΩ + (2,2 MΩ ∥ 47 kΩ) ≈ 47,02 kΩ in banda. S1 commuta anche Rg. Silenziare prima di muoverlo e attendere l'assestamento del bias.

| Modo | Guadagno nominale 1 + (3300 + P1)/Rg | Esempio a 1 kHz |
|---|---|---|
| MM | 11–41,3× (21–32 dB) | 5 mV RMS → circa 55–207 mV RMS |
| Piezo | 1,33–2,33× (2,5–7,3 dB) | 100 mV RMS → 133–233 mV RMS |

Sono valori ideali al nodo, prima di tolleranze e perdite. La Seed3 specifica ingresso AC 3,6 Vpp e uscita 1 Vrms a fondo scala nel [datasheet](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf). Partire al minimo, mirare a picchi ≤−12 dBFS sulle prove più forti, verificare gli alti prima della de-enfasi. Se il piezo satura già al minimo, prevedere attenuazione ad alta impedenza prima dell'op-amp. Un trim DSP non recupera il clipping. Per 2 Vrms aggiungere dopo il DAC un driver con margine adeguato.

**Prima del piezo reale** dimensionare il limitatore sul picco misurato con sonda ad alta impedenza. Prevedere sul lato jack, dopo la serie, due rami di diodi a bassa perdita antiparalleli verso massa con soglia sopra il segnale utile. Verificare perdita, capacità, corrente impulsiva, tensione sui pin e comportamento a circuito spento. La sola resistenza non protegge da urti arbitrari. Per ora provare con generatore attenuato, poi fare sweep 10 Hz–20 kHz con sorgente equivalente. Controllare oscillazioni sull'op-amp a 20 MHz di GBW. Per il rumore MM confrontare in seguito un ingresso dedicato.

Portare l'eventuale massa del braccio a un morsetto vicino al jack. Non collegare VREF alla calza. Tenere corto il percorso ad alta impedenza e pulire il flussante. J4 va a un carico di linea ad alta impedenza con cavo corto, non a cuffie o altoparlanti. Verificare offset e transitori prima di collegare l'amplificatore.
