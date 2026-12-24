# RS485-Rauchmelder mit Temperatur und Luftfeuchte

Getestet wurde eine Variante aus [diesem AliExpress-Angebot](https://de.aliexpress.com/item/1005012523878171.html). Keine eindeutige Hersteller-/Firmwarekennung verfügbar. Nicht jede äußerlich gleiche Variante muss Temperatur und Feuchte liefern: Eine andere getestete Ausführung lieferte dort nur 0.

## Anschluss laut bereitgestellter Produktgrafik

| Farbe | Funktion |
|---|---|
| Rot | Versorgung +12–24 V DC |
| Grün | Versorgung Minus / V− |
| Gelb | RS485 A+ laut Produktgrafik |
| Blau | RS485 B− laut Produktgrafik |

Der Melder benötigt eine eigene passende DC-Versorgung; A/B versorgen ihn nicht. Bei der getesteten Kombination waren die A/B-Bezeichnungen am Gateway und Melder nicht konsistent: Kommunikation funktionierte nach Tausch ausschließlich der beiden Datenadern. Dies ist eine Beobachtung dieser Kombination, keine allgemeine Vorgabe zur Vertauschung. Versorgung dafür ausschalten; Plus/Minus niemals tauschen.

## Getestete Kommunikation

9600 Baud, 8N1, Geräteadresse 1, Funktion **03**. Bei einem RTU/TCP-Gateway den zum verwendeten Kanal gehörenden TCP-Port einstellen. **Kein fester Port wird durch den Melder vorgegeben.** Transparentes RTU über TCP und echte Modbus-TCP-Konvertierung nicht verwechseln. Pro Gateway-Kanal zunächst nur einen Client verwenden.

Startwerte für ioBroker: Poll 5000 ms, Timeout 2000 ms, Pause 300 ms, maximale Blockgröße 8. Große Leseanfragen und schnelle breite Scans führten zu Timeouts/verspäteten Antworten.

## Bestätigte Register

| Adresse ab 0 | Herstellerdarstellung | Bedeutung | Nachweis |
|---:|---:|---|---|
| 0 | 40001 | Rauch-Rohwert, Einheit ungeklärt | dokumentiert und verändert gelesen |
| 1 | 40002 | Temperatur, Faktor 0,01 °C | plausible veränderliche Livewerte; Skalierung nicht explizit herstellerbestätigt |
| 2 | 40003 | Relative Feuchte, Faktor 0,01 % rF | plausible veränderliche Livewerte; Skalierung nicht explizit herstellerbestätigt |
| 3 | 40004 | Alarmstatus 0/1 | Alarm 1 und Rückkehr 0 beobachtet |
| 6 | 40007 | Diagnose-Rohwert | im Test zusammen mit Alarm auf 1, danach 0; Bedeutung unbekannt |
| 102 | 40103 | Geräteadresse | dokumentiert und gelesen |
| 103 | 40104 | Baudratencode | gelesen: 3 bei Betrieb mit 9600 Baud |
| 107–109 | 40108–40110 | Rauch-/Temperatur-/Feuchtekorrektur | dokumentiert und gelesen; signed int16, Auflösung ungeklärt |
| 111 | 40112 | Alarmschwelle | gelesen: 1000 |
| 112 | 40113 | Diagnose-Rohwert | veränderte sich; Bedeutung unbekannt |
| 121 | 40122 | Alarm-/Summer-Rücksetzzeit laut Grafik | gelesen: 1, Zeiteinheit unbestätigt |

Die beiden Diagnosewerte sind keine sicher identifizierten weiteren Sensoren. Bei einem Alarmtest waren Rauch-Rohwert >1000 und Alarmstatus 1 gleichzeitig vorhanden; später gingen Alarmstatus und Register 6 wieder auf 0. Daraus folgt keine gesicherte Hysterese oder exakte Rücksetzzeit. Ein dokumentierter Befehl „Summer einschalten“ liegt nicht vor.

## Scanumfang und Grenzen

Der gesamte Holdingregister-Adressbereich 0–65535 wurde in kleinen Blöcken lesend angefragt. Zusätzlich wurden die unteren Konfigurationsregister einzeln geprüft. **0–125 antworteten**, viele davon ausschließlich mit 0. Bereiche ohne passende Antwort sind ungeklärt und nicht als nachweislich unbelegt einzustufen. Die TSV enthält absichtlich nur die 13 dokumentierten bzw. im Test veränderten Register, nicht alle Nullregister.

Alle Schreibfreigaben bleiben aus. Das Profil verändert weder Alarmschwelle noch Summer-/Resetparameter.

## ioBroker-Import

1. Eigene Modbus-Instanz verwenden; Host/COM-Port und Teilnehmeradresse selbst eintragen.
2. **Alias-Adressen / „showAliases“ ausschalten.** Alle TSV-Adressen sind die Protokolladressen ab 0. Die Adresse 0 darf nicht nochmals um 1 vermindert werden.
3. Die TSV-Datei in die passende Registertabelle importieren: Holdingregister = Funktion 03, diskrete Eingänge = Funktion 02, Coils = Funktion 01.
4. Zunächst nur wenige passende Register pollen. Schreibfreigaben bleiben ausgeschaltet.

Beim TSV-Import in der Oberfläche auf die Anzahl der Zeilen achten. Unbekannte oder nicht zur Hardware passende Datenpunkte zunächst deaktivieren. Die Dateien enthalten keine privaten IP-Adressen und keine ioBroker-Instanznummer.

## Dateien

| Datei | Zeilen | Funktionscode | Nachweis |
|---|---:|---:|---|
| [holding-registers.tsv](./holding-registers.tsv) | 13 | 3 | Dokumentiert und/oder am Gerät gelesen; Diagnose 6/112 nur empirisch |

Die maschinenlesbare Beschreibung steht in [geraet.json](./geraet.json).
