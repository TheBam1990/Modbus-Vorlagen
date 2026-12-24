# TytanQ aREX / Arex TQ

Vorlage nach dem bereitgestellten Dokument **„TytanQ aREX – Modbus-Kommunikation“, Version 2.9 (Deutsch)**. Sie umfasst numerische Informations-, Grenzwert-, Temperatur-, Netz-, Energie- und Grundwellenregister. Reservebereiche und ASCII-Gerätebeschreibungen sind ausgelassen. Historienarrays sind in einzelne Register aufgeteilt. Die Vorlage ist herstellerdokumentiert; nicht jede Zeile wurde separat live getestet.

## Werkseinstellungen laut Dokument

- Modbus RTU, 19200 Baud, 8N1.
- Teilnehmeradresse **10**; jede Adresse auf dem Bus muss eindeutig sein.
- Messwerte: Funktion **03**. 32-Bit-Werte belegen zwei aufeinanderfolgende Register.

## Einheiten

Die Tabelle gibt mA als A und mV als V aus, jeweils mit Faktor 0,001. Energien in Wh/varh/VAh werden in kWh/kvarh/kVAh mit Faktor 0,001 ausgegeben. Frequenzen mit Auflösung 0,1 Hz verwenden Faktor 0,1. Vorzeichenbehaftete 32-Bit-Messwerte bleiben int32be.

## Alarm-/Statuswörter

Register 2 und 7 enthalten laut Dokument **aktiv-low** ausgewertete Zustandsbits: 1 = OK, 0 = Alarm/Fehler/Abweichung. Nicht pauschal jedes gesetzte Bit als Alarm interpretieren. Die Vorlage zeigt die Rohwörter; eine Beispielauswertung für Alarmbit 0 lautet `(x & 1) === 0 ? 1 : 0`.

Das Dokument enthält widersprüchliche Text-/Tabellenangaben zu einzelnen Test-/Resetbits. Deshalb werden hier **keine Test- oder Resetbefehle freigegeben**. Alle TSV-Zeilen sind ausschließlich lesend.

## Beispiele

| Protokolladresse | Messwert | Datentyp | Faktor | Ausgabe |
|---:|---|---|---:|---|
| 18 | Temperatur F1 | int16be | 1 | °C |
| 564 | Strom L1 | int32be | 0,001 | A |
| 566 | Spannung L1 | int32be | 0,001 | V |
| 584 | Summe Wirkleistung | int32be | 1 | W |
| 600 | Frequenz L1 | int32be | 0,1 | Hz |

## ioBroker-Import

1. Eigene Modbus-Instanz verwenden; Host/COM-Port und Teilnehmeradresse selbst eintragen.
2. **Alias-Adressen / „showAliases“ ausschalten.** Alle TSV-Adressen sind die Protokolladressen ab 0. Die Adresse 0 darf nicht nochmals um 1 vermindert werden.
3. Die TSV-Datei in die passende Registertabelle importieren: Holdingregister = Funktion 03, diskrete Eingänge = Funktion 02, Coils = Funktion 01.
4. Zunächst nur wenige passende Register pollen. Schreibfreigaben bleiben ausgeschaltet.

Beim TSV-Import in der Oberfläche auf die Anzahl der Zeilen achten. Unbekannte oder nicht zur Hardware passende Datenpunkte zunächst deaktivieren. Die Dateien enthalten keine privaten IP-Adressen und keine ioBroker-Instanznummer.

## Dateien

| Datei | Zeilen | Funktionscode | Nachweis |
|---|---:|---:|---|
| [holding-registers.tsv](./holding-registers.tsv) | 172 | 3 | Herstellerdokumentiert, Kommunikation V2.9; nicht jede Zeile live getestet |

Die maschinenlesbare Beschreibung steht in [geraet.json](./geraet.json).
