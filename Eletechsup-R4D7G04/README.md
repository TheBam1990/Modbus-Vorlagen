# Eletechsup R4D7G04

RS-485-Modul mit vier Relais, zwei optisch getrennten Digitaleingängen und drei Analogeingängen. Es gibt getrennte 12-V- und 24-V-Ausführungen. Die Versorgung richtet sich nach der Modulvariante. [Eletechsup-Produktseite und Datenblatt](https://485io.com/eletechsup/R4D7G04-1.rar)

## Register und ioBroker

Benutze das [Holdingregister-Profil](./holding-registers.tsv) für Funktion 03. Schalte für den TSV-Import die Aliasadressierung aus. Alle Adressen beginnen bei 0. Die üblichen Werkseinstellungen sind Teilnehmeradresse 1 und 9600 Baud, 8N1. Für ein Gateway dessen Modbus-TCP-Port eintragen. Pollintervall 5000 ms, Timeout 2000 ms, maximale Blocklänge 8 und keine Lücken zwischen den abgefragten Registern sind die Einstellungen für den Live-Test.

| Adresse ab 0 | Hex | Bedeutung |
|---:|---|---|
| 128 | 0x0080 | Relaisstatus, Bits 0 bis 3 |
| 144 | 0x0090 | Digitaleingänge, Bits 0 und 1 |
| 160 | 0x00A0 | I1 in mA, Rohwert × 0,01 |
| 161 | 0x00A1 | V1 in V, Rohwert × 0,01 |
| 162 | 0x00A2 | V2 in V, Rohwert × 0,01 |

Weitere lesbare Register stehen im TSV und in [geraet.json](./geraet.json). Adresse 251 (0x00FB) ist laut Hersteller die Reset-Adresse und wird im Scanbericht ausgewiesen. Für den ioBroker-Import ist sie ausgelassen. Das Profil pollt die fünf Prozessregister und erzeugt keine zyklischen Schreibaufträge. ioBroker behandelt Holdingregister als grundsätzlich beschreibbar. Das gilt auch bei ausgeschaltetem Schreibimpuls und ausgeschalteter zyklischer Ausgabe. Für rein lesende Analogdatenpunkte gibt es alternativ das [FC04-Profil](./input-registers.tsv) für die Tabelle der Eingangsregister. Die Faktorwerte folgen den Herstellerbeispielen und den [publizierten Vergleichsmessungen](https://github.com/sergeyastakhov/eletechsup-modbus-library/blob/main/docs/r4d7g04/DEVICE-FACTS.md). Am angeschlossenen Exemplar wurde ohne externe Prüfspannung bzw. Prüfstrom getestet. Relaiskontakte und Eingangswechsel wurden nicht betätigt.

## Umfang des Direktscans

Funktionscodes 01 bis 04 wurden bis Protokolladresse 65535 in Blöcken geprüft. Im Bereich 0 bis 255 wurden fehlgeschlagene Blöcke zusätzlich in Einzelabfragen aufgeteilt. Die Herstellerfenster wurden separat abgefragt. Ein Timeout lässt einzelne Adressen offen.

| Funktion | Anfragen | Lesbare Adressen | Timeouts | Modbus-Ausnahmen |
|---:|---:|---:|---:|---:|
| 01 | 324 | 0 | 324 | 0 |
| 02 | 324 | 0 | 324 | 0 |
| 03 | 824 | 18 | 792 | 0 |
| 04 | 813 | 3 | 809 | 0 |

Die dokumentierten FC01-Abfragen für Relais und FC02-Abfragen für Digitaleingänge lieferten über das Test-Gateway keine passende Antwort. Beide Zustände ließen sich über FC03 lesen. Die drei Analogwerte waren über FC03 an 160–162 und über FC04 an 0–2 lesbar. Für das kombinierte Profil in ioBroker die beiden Statusmasken aus FC03 mit dem FC04-Analogprofil verwenden und das Polling der gleichnamigen FC03-Analogzeilen abschalten.

Die drei zusätzlich beantworteten Adressen 247, 249 und 251 lieferten je 0. Für 247 und 249 bleibt die Bedeutung offen. Adresse 251 ist im Herstellerhandbuch als Reset-Adresse ausgewiesen. Der Test hat sie ausschließlich gelesen.

Der kombinierte ioBroker-Live-Test lieferte für alle fünf Prozessdatenpunkte frische, bestätigte Werte bei aktiver Verbindung. Im Testzustand waren beide Statusmasken sowie I1, V1 und V2 null. Die Korrekturregister 192–194 lieferten im Direktscan jeweils 1000.
