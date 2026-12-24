# Modbus-Vorlagen

Deutsche Gerätebeschreibungen, Registerprofile und **TSV-Importdateien für den ioBroker-Modbus-Adapter**. Die Sammlung enthält Gerätewissen und keine persönlichen Installationsdaten.

| Gerät | Beschreibung und TSV-Dateien | Quellenlage |
|---|---|---|
| Gacia LS, 2-polig B16 | [Gacia-LS-2pol-B16](./Gacia-LS-2pol-B16/) | Bestandsvorlage; genaue Typnummer/Firmware und Registerabgleich offen |
| TytanQ aREX / Arex TQ | [Arex-TQ](./Arex-TQ/) | bereitgestelltes Herstellerprotokoll V2.9 |
| Kries IKI-50 | [Kries-IKI-50](./Kries-IKI-50/) | Modbus-Anhang vom 24.10.2022; Kernmesswerte/Status |
| RS485-Rauchmelder | [RS485-Rauchmelder](./RS485-Rauchmelder/) | Produktgrafiken und Lese-/Alarmtest vom 24.12.2026 |
| RS-485-Rauchsensor mit Yilin-Aufdruck | [RS485-Rauchsensor-Yilin](./RS485-Rauchsensor-Yilin/) | Anschlussaufdruck und direkter Modbus-Lesetest |
| Eletechsup R4D7G04 | [Eletechsup-R4D7G04](./Eletechsup-R4D7G04/) | Hersteller-Registerliste und Live-Lesetest |

## Adressen – bitte zuerst lesen

**Alle TSV-Dateien verwenden Protokolladressen ab 0.** In ioBroker dafür **Alias-Adressen / showAliases ausschalten**. Beispiel Rauchmelder: Herstellerregister 40001 entspricht in dieser TSV `_address=0`. IKI-Adresse 2007 bleibt 2007. Die jeweiligen README-Dateien nennen die richtige Registertabelle/Funktion.

TSV enthält echte Tabulatoren, UTF-8 und eine Kopfzeile. In der Modbus-Instanz den Text-/TSV-Import der passenden Tabelle verwenden; Kopfzeile mit übernehmen. Verbindungsart, IP/Port bzw. COM-Port und Geräteadresse selbst einstellen. Eine TSV-Datei überträgt nur Registerzeilen, keine vollständige Instanzkonfiguration.

## Verlässlichkeit

- **Herstellerdokumentiert:** Zuordnung aus einem konkret benannten Dokument. Das ist nicht automatisch ein Live-Test jeder Adresse.
- **Praktisch beobachtet:** Antwort oder Zustandswechsel wurde am jeweiligen Testgerät gesehen.
- **Plausibel / übernommen:** Faktor oder Registerbeschreibung ist nicht unabhängig bestätigt.
- **Unbekannt:** Rohwert ohne gesicherte Bedeutung; ausdrücklich als Diagnose gekennzeichnet.

Eine lesbare 0 belegt kein nutzbares Sensorregister. Gerätevariante, Firmware, Datenbreite, Vorzeichen und Byte-/Wortreihenfolge immer gegenprüfen. Die Dateien aktivieren keine Schreibzugriffe; ein Import kann aber Leseabfragen aktivieren. Vor einem vollständigen Import zunächst wenige passende Register prüfen.

## Struktur

Jedes Gerät besitzt eine eigene README, mindestens eine TSV-Datei und `geraet.json`. Der [Katalog](./katalog.json) enthält maschinenlesbare Dateinamen und Funktionscodes. Neue Modelle erhalten einen eigenen Ordner; abweichende Firmware/Registerbelegungen nicht stillschweigend mischen. [Beitragen](./CONTRIBUTING.md).

## Prüfung

```sh
python3 tools/validate.py
```

Die Prüfung kontrolliert TSV/JSON-Konsistenz, Adressen, Typen, Längen, Namen, Faktoren, ausgeschaltete Schreibzugriffe sowie versehentlich enthaltene private Verbindungsdaten. Sie ersetzt keinen Gerätetest.

## Lizenz und Dokumente

Eigene Beschreibungen, Werkzeuge und Vorlagen: [MIT](./LICENSE). Herstellerdokumente und Marken behalten ihre jeweiligen Rechte; vollständige fremde Handbücher werden nicht mitveröffentlicht. Beschreibungen, Registerdaten und Quellenhinweise beziehen sich jeweils nur auf die angegebene Variante.
