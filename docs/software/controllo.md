# Ponte di controllo e memoria · specifica v1

PC via seriale USB CDC → XIAO da tavolo → [ESP-NOW](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/network/esp_now.html) unicast → XIAO nella box → [SPI](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_slave.html) → STM32H7. Risposte in senso inverso. L'H7 non ha radio. UART J7 resta disponibile per debug.

## Contratto PC

Un oggetto JSON per riga. Esempi di contratto, non firmware eseguibile.

```json
{"id":1,"op":"status"}
{"id":2,"op":"set","preset":"riaa","hp_hz":25,"lp_hz":12000,"trim_db":-3}
{"id":3,"op":"curve","slot":3,"turnover_hz":400,"rolloff_db_10k":-10}
{"id":4,"op":"save","slot":3}
{"id":5,"op":"memory"}
{"id":6,"op":"begin","target":"sample_ram","bytes":384000,"crc32":"12345678"}
{"id":7,"op":"chunk","offset":0,"data_b64":"AAAAAA=="}
{"id":8,"op":"commit"}
{"id":9,"op":"trigger","slot":0}
```

- Risposta applicativa con stesso id, ok, revisione e dati o errore. Esempio: `{"id":2,"ok":true,"rev":7,"preset":"riaa"}`. Status include bypass, picchi pre/post, contatore clip, fs e blocco. L'ultimo comando valido, locale o remoto, prevale. Il potenziometro resta indipendente.
- Limiti iniziali HP 10–150 Hz, LP 2–20 kHz e sotto 0,45 fs, trim −24…+6 dB. Rifiutare NaN, slot invalidi e preset non inizializzati. I valori di curva nell'esempio sono sperimentali. Definire convenzione di normalizzazione e verificare la risposta prima di assegnare un nome storico. Modifiche in RAM, scrittura esplicita solo su save.
- Memory restituisce per ogni area capacità, riservato, libero e massimo blocco contiguo in byte. Calcolare dal linker e dall'allocatore. Con PCM16 stereo a 48 kHz servono 192000 B/s. 64 MiB dedicati darebbero al massimo 349,5 s. Gli 8 MB di flash sono condivisi con eventuale codice e dati. Non promettere persistenza per i campioni in RAM.

## Trasporto proposto

Due peer MAC fissi sullo stesso canale Wi-Fi, PMK e LMK casuali da 16 byte ciascuna provisionate sui due XIAO, fuori dal repository. Abilitare cifratura unicast e scartare gli altri peer, senza login sul PC. Callback radio limitate all'accodamento. ACK applicativo dopo applicazione da parte di H7, timeout iniziale 150 ms, tre ritentativi, stessa sequenza. Memorizzare l'ultima risposta per evitare doppi trigger, nuova sessione a ogni riavvio.

H7 master SPI1 mode 0 a 1 MHz iniziale, CS GPIO. XIAO slave alza READY quando una transazione è armata, lo abbassa al completamento. H7 interroga fuori dalla callback ogni 2 ms se READY alto, anche con NOP per leggere richieste. Se il peer è spento, l'audio continua. Una risposta può partire nel frame successivo.

Frame SPI fisso 240 byte, little endian, allineato a 4. Stesso frame su ESP-NOW entro 250 byte. Header di 16 byte (versione u8, tipo u8, lunghezza u16, sessione u32, id u32, offset u32), payload fino a 220 byte con padding zero, CRC32 IEEE finale sui primi 236 byte. Tipi 0 NOP, 1 richiesta JSON, 2 risposta JSON, 3 dati binari. Il ponte decodifica base64 prima di inoltrare i chunk. Un solo comando in volo.

Begin riserva un'area temporanea limitata allo slot RAM 0 e verifica dimensioni, allineamento e spazio. Chunk da massimo 220 byte con offset atteso, risposta con prossimo offset. Commit controlla lunghezza e CRC dell'intero PCM prima dello scambio atomico. Su errore o timeout mantenere il vecchio campione. Trigger parte al blocco successivo. Per preset persistenti riservare due settori separati con versione e CRC, soltanto dopo verifica della mappa flash e delle routine eseguite da memoria esterna. Interrompere l'audio durante erase se necessario. Niente indirizzi arbitrari o firmware via radio in A0.

Collaudare perdita ACK, pacchetto duplicato, CRC errato, esaurimento RAM, riavvio di un solo peer e interruzione durante save. Verificare che un trasferimento non blocchi l'encoder.
