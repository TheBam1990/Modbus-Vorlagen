# RS-485-Rauchsensor mit Yilin-Aufdruck

Dieses Profil gilt für das Exemplar mit der seitlichen Beschriftung „Smoke sensor“ und „Output signal RS485“.

| Ader | Anschluss laut Seitenetikett |
|---|---|
| Rot | +12–24 V DC |
| Schwarz | Versorgungsminus |
| Gelb | RS-485 A |
| Grün | RS-485 B |

Im Test antwortete Geräteadresse 1 auf Modbus TCP über ein RS-485-Gateway. Die zuverlässige Direktverbindung wurde mit einem einzelnen TCP-Client beobachtet. Die Aderfarben gelten für dieses Exemplar.

## Leseprüfung vom 24.12.2026

Adressen 0–255 wurden blockweise und bei fehlender Blockantwort einzeln geprüft. Der übrige Bereich bis 65535 wurde in Blöcken von bis zu 125 Registern angefragt. Ein Timeout lässt offen, welche einzelnen Adressen ein Gerät unterstützt.

| Funktion | Anfragen | Lesbare Adressen | Timeouts | Modbus-Ausnahmen |
|---|---:|---:|---:|---:|
| 03 | 840 | 70 | 803 | 0 |
| 04 | 811 | 0 | 811 | 0 |

Der Viererblock ab Protokolladresse 0 lieferte direkt am Gateway und anschließend in ioBroker die Rohwerte 10, 0, 0, 0. Für keine der vier Adressen ist die Gerätefunktion durch einen Herstellerbeleg oder einen Funktionstest an diesem Exemplar bestätigt. Weitere lesbare Adressen sind als Diagnose-Rohwerte erfasst.

## Herstellerrecherche

Die Kennung auf der Rückseite erscheint auch in einer [Anleitung zu einem anderen UICPAL-Modul](https://device.report/manual/21629038). Eine eindeutige Registertabelle für dieses Exemplar liegt nicht vor. Das [Handbuch eines Sensors von Lanxin Microelectronics](https://gzlxwd.com/static/upload/file/20250722/1753165752205553.pdf#page=4) nennt dieselben Aderfarben und liest Rauch an Protokolladresse 11. Die Farbgleichheit reicht für eine Gerätezuordnung nicht aus.

## ioBroker

Alias-Adressen für den TSV-Import ausschalten. Die Adressen beginnen bei 0. Die Datei holding-registers.tsv gehört in die Tabelle der Holdingregister. Der Standard-Poll umfasst den Viererblock ab Adresse 0. Weitere Zeilen sind für gezielte Diagnose vorhanden und beim Import vom Polling ausgenommen. Schreibfreigaben sind ausgeschaltet.
