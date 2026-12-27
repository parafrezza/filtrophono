# Alimentazione e carica

## Una porta esterna per alimentare e caricare

Usare [Adafruit PowerBoost 1000C #2465](https://www.adafruit.com/product/2465), con gestione del carico, e [pacco protetto #353](https://www.adafruit.com/product/353) 1S da 3,7 V nominali, 6600 mAh. La [FAQ del produttore](https://learn.adafruit.com/adafruit-powerboost-1000c-load-share-usb-charge-boost/faq) richiede la batteria collegata anche con USB presente. Verificare [i nomi dei pin](https://learn.adafruit.com/adafruit-powerboost-1000c-load-share-usb-charge-boost/pinouts) sul modulo.

```text
alimentatore 5 V / 2 A → Micro-B 1000C ↔ JST-PH pacco protetto
                         5V → J1.1 SYS ┬→ Seed3 VIN 39
                         GND→ J1.2     ├→ D1 1N5819 (banda verso XIAO) → XIAO 5V
                         EN → J1.3     └→ J3.1 → filtro pre
                              └→ J2.1 → interruttore → J2.2 GND
```

| Micro-B | Interruttore | Risultato previsto con pacco inserito |
|---|---|---|
| Assente | Aperto ON | Batteria → boost → sistema |
| Presente | Aperto ON | USB alimenta il carico e ricarica nei limiti disponibili |
| Presente | Chiuso OFF | Boost spento, carica consentita |
| Assente | Chiuso OFF | Boost spento, resta assorbimento residuo |

Esporre un solo ingresso di alimentazione. La Micro-B porta energia al micro via VIN. Per i dati ci sono il ponte radio e le USB-C di servizio. Una porta unica anche per la programmazione richiederebbe un progetto USB separato con gestione VBUS e corrente disponibile. Non collegare in parallelo i VBUS. Per programmare estrarre a freddo il modulo interessato e alimentarlo dalla propria USB, evitando alimentazioni parassite sui GPIO a box spenta. Lasciare liberi i pad BAT dello XIAO. Non usare il 3V3 della Daisy per la radio.

## Dimensionamento da validare

SYS circa 5–5,2 V. Sul banco puntare a ≤0,7 A continui e <1 A di picco sul boost, con margine da confermare anche a batteria bassa. A 0,7 A, 3,2 V di cella e rendimento ipotizzato 85% servono 1,34 A dal pacco. Non promettere carica piena a 1 A durante l'uso. Il percorso di ingresso del modulo ha un limite di circa 1,8 A. Se cade la tensione in TX, ridurre i picchi o ridimensionare l'alimentatore interno.

Esempio di autonomia con 80% di energia nominale utilizzabile e rendimento 85%: 3,7 × 6,6 × 0,8 × 0,85 / (5,2 × 0,4) ≈ 8 ore a 400 mA medi. Misurare separatamente DSP, radio, pre e corrente OFF. C1 220 µF/10 V vicino alla distribuzione e C2 100 nF sul ramo XIAO. Verificare spunto e caduta su D1.

## Collaudo e sicurezza

1. Prima prova con 1000C scollegato e 5 V da banco limitati in corrente su J1.1/2. Verificare polarità ed eventuali corti senza moduli. Togliere la sorgente da banco prima di inserire il boost.
2. Usare solo pacco assemblato protetto, polarità JST verificata al tester, fine carica 4,2 V, carica consentita ≥1 A e scarica continua ≥2 A. Niente celle sciolte in parallelo. Fissare e isolare pacco e cavi, lontani da viti e regolatori. Non usare pacchi deformati o danneggiati.
3. Il #353 non ha termistore integrato. Il caricatore può scaldare molto e la sua protezione termica sorveglia il chip. Fare prove sorvegliate su piano non infiammabile, controllando separatamente temperatura di pacco e modulo nei limiti dei produttori. Prima di chiudere il box valutare un caricatore con NTC sulla cella per uso incustodito.
4. Misurare SYS e VX con oscilloscopio durante inserzione/rimozione USB, TX e avvio. Verificare assenza di reset e confrontare FFT a ingresso terminato per batteria, USB e carica. Se la carica sporca l'audio, registrare a batteria e rivedere il layout. OFF interrompe immediatamente il DSP. Silenziare l'amplificatore prima dello spegnimento.
