# Kries IKI-50

Vorlagen nach dem bereitgestellten **Modbus-Anhang für IKI-50**, Stand **24.10.2022, 13:33:48 UTC**. Die Hauptvorlage enthält Kernmesswerte für Feld 1/Feld 2 und Motorzustände; sie ist kein vollständiger Export der 41-seitigen Parameter- und Ereignishistorie. Feld 2 sowie einzelne Statusadressen nur verwenden, wenn die konkrete Gerätevariante diese unterstützt.

## Werkseinstellungen laut Modbus-Anhang

- RS485, Modbus RTU, **Adresse 50**, **19200 Baud, 8E1**.
- Maximal **60 Register gleichzeitig**, höchstens **10 Abfragen pro Sekunde**. Deshalb maximalen Block auf 60 begrenzen und langsam starten; bei vielen Statusadressen einen ausreichend langen Pollzyklus wählen.
- Big-Endian; 32-Bit-Floats laut Dokument „AB CD“, nur vollständig in zwei Registern lesen. Die Float-Alternative ist in dieser Startvorlage bewusst nicht enthalten.

## Adressierung und Tabellen

Die gedruckten IKI-Adressen sind die tatsächlichen Protokolladressen: z. B. **2007** direkt als Adresse 2007 verwenden, nicht als 42008. Numerische Messwerte mit Funktion **03** (laut Dokument auch 04 möglich). Bool-Statuswerte mit **02**; das Dokument erlaubt auch **01**. Deshalb gibt es eine separate `coils-alternative.tsv`. Für Statuswerte entweder die diskrete Tabelle oder die Coil-Alternative importieren, nicht beide. Das TSV-Feld type bleibt dabei für den Tabellenimport auf uint16be; der Adapter liest diese Kategorien aufgrund Funktion 01/02 als einzelne boolesche Werte und nicht als 16-Bit-Holdingregister. Motorbefehle sind nicht enthalten.

| Protokolladresse | Inhalt | Umrechnung |
|---:|---|---|
| 0 | Strom L1 Feld 1 | 1 A je Rohwerteinheit |
| 11 | Frequenz Feld 1 | Rohwert × 0,01 Hz |
| 12 | Spannung L1 Feld 1 | Rohwert × 0,1 kV |
| 18 | cos φ L1 Feld 1 | int16 × 0,01 |
| 221 / 223 / 225 | P / Q / S Feld 1 | kW / kvar / kVA |
| 2006 | Kurzschlussrichtung zur Sammelschiene | bool |
| 2007 | Kurzschlussrichtung von Sammelschiene weg | bool |
| 2008 | Kurzschlussrichtung unbekannt | bool |
| 6000 / 6001 | Motorzustand 1 / 2 | Zustandswort, kein Schaltbefehl |

Bei gerichteten Strömen, P/Q und cos φ ist die vorzeichenbehaftete Interpretation gewählt. Das Gerät arbeitet laut Dokument im Verbraucherzählpfeilsystem; Stromrichtung entsprechend der jeweiligen Registerbeschreibung auswerten. Ungültige Werte können als 0x7FFF bzw. 0xFFFF erscheinen und müssen in einer nachgelagerten Qualitätsauswertung berücksichtigt werden; nicht als gültige Messung weiterreichen.

Quelle zusätzlich: [Hersteller-Produktseite](https://www.te.com/en/product-CAT-IKI-50.html). Die konkrete Firmware gegen den zur eigenen Variante gehörenden Modbus-Anhang prüfen.

## ioBroker-Import

1. Eigene Modbus-Instanz verwenden; Host/COM-Port und Teilnehmeradresse selbst eintragen.
2. **Alias-Adressen / „showAliases“ ausschalten.** Alle TSV-Adressen sind die Protokolladressen ab 0. Die Adresse 0 darf nicht nochmals um 1 vermindert werden.
3. Die TSV-Datei in die passende Registertabelle importieren: Holdingregister = Funktion 03, diskrete Eingänge = Funktion 02, Coils = Funktion 01.
4. Zunächst nur wenige passende Register pollen. Schreibfreigaben bleiben ausgeschaltet.

Beim TSV-Import in der Oberfläche auf die Anzahl der Zeilen achten. Unbekannte oder nicht zur Hardware passende Datenpunkte zunächst deaktivieren. Die Dateien enthalten keine privaten IP-Adressen und keine ioBroker-Instanznummer.

## Dateien

| Datei | Zeilen | Funktionscode | Nachweis |
|---|---:|---:|---|
| [holding-registers.tsv](./holding-registers.tsv) | 49 | 3 | Herstellerdokumentiert; Kernmesswerte und Motorzustände |
| [discrete-inputs.tsv](./discrete-inputs.tsv) | 126 | 2 | Herstellerdokumentiert; bool-Adressen |
| [coils-alternative.tsv](./coils-alternative.tsv) | 126 | 1 | Alternative zu discrete-inputs.tsv, nicht zusätzlich importieren |

Die maschinenlesbare Beschreibung steht in [geraet.json](./geraet.json).
