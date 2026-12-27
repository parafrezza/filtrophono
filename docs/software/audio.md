# Firmware audio sulla Seed3

Prima build C++ con [libDaisy](https://github.com/electro-smith/libDaisy) e DaisySP opzionale. Fissare una revisione che supporti Seed3, registrare commit e toolchain nelle misure. Iniziare a 48 kHz, blocchi da 32 frame (0,667 ms di audio). Misurare il ritardo end-to-end con impulso e oscilloscopio includendo codec, buffering e filtri. Valutare 96 kHz dopo aver misurato carico e margine. Non garantire latenza sotto 1 ms.

## Percorso

1. Loopback IN_L → OUT_L/R con attenuazione iniziale e rampa di avvio. Misurare picco e RMS prima di qualsiasi correzione, contare saturazioni. Ignorare IN_R in mono.
2. Filtro rumble opzionale passa-alto del secondo ordine, partenza 25 Hz. Preset iniziali 1 Flat, 2 RIAA, 3 Columbia, 4 Decca, 5 Victor. Le ultime tre sono posizioni riservate. Abilitarle solo dopo aver identificato epoca, supporto e parametri, segnalando altrimenti preset indisponibile. In bypass escludere l'EQ e conservare la protezione di uscita.
3. Per RIAA usare le costanti 3180, 318 e 75 µs, normalizzare a 1 kHz. Progettare i biquad in doppia precisione, verificare risposta discreta e stabilità alla frequenza scelta. Confrontare float e double al banco. Riservare margine per l'enfasi dei bassi. Aggiungere passa-basso regolabile, poi valutare de-click e de-hiss separatamente per il ritardo introdotto.
4. Trim DSP remoto, misuratore finale, limitazione di emergenza e invio stereo. Non attribuire al trim il controllo della sensibilità dell'ADC.

## Tempo reale e prove

La callback non attende SPI, flash o allocazioni. Preparare i coefficienti fuori callback, verificare valori finiti e poli interni al cerchio unitario, scambiare i due banchi al confine del blocco con crossfade di 20 ms. Buffer DMA in SRAM accessibile al controller, regione MPU non cacheabile oppure manutenzione cache allineata. Tenere separati buffer DMA e memoria di lavoro del DSP.

Confrontare sweep digitale con risposta di riferimento (obiettivo ±0,5 dB da 30 Hz a 15 kHz per la sola EQ). Ripetere in analogico con gain minimo e massimo. Annotare latenza, peggior tempo di callback, clipping, rumore a 50/100 Hz, eventuali spurie del boost e dropout durante 30 minuti di upload e cambi preset. Rendere esplicita la memoria riservata al de-click prima di calcolare lo spazio disponibile.
