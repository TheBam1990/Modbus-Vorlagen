# Gacia – zweipoliger B16-LS-Schalter

**Gerätezuordnung vom Betreiber bestätigt:** zweipolig, Auslösecharakteristik B, Nennstrom 16 A. Genaue Artikel-/Typnummer und Firmware sind noch nicht dokumentiert.

## Stand der Vorlage

Diese Datei ist eine bereinigte Bestandsvorlage. Die Registerzuordnung ist **nicht anhand eines eindeutigen Herstellerprotokolls für diese konkrete Variante gegengeprüft**. Typen, Einheiten und Faktoren sind deshalb zunächst als übernommen, nicht pauschal als messtechnisch bestätigt zu behandeln. Die allgemeine [Gacia-Herstellerseite](https://www.gaciaele.com/faqs/) ist kein Nachweis dieser Registerliste.

Enthalten sind Identifikation, Schalter-/Fehlerzustände, Frequenz, Phase-A-Messwerte, Energie sowie lesende Schutzparameter. Werte für Phase B/C sind aus dieser zweipoligen Hauptvorlage entfernt. Bei Spannung, Strom und phasenbezogenen Leistungen enthielt der Altbestand einen Widerspruch zwischen uint16 und Länge 2. Diese Werte werden daher zunächst als zwei separate, unskalierte 16-Bit-Rohwörter bereitgestellt. Wortfolge, Gesamtbreite und Skalierung sind offen; keine scheinbar bestätigten V/A/W-Werte daraus ableiten. Das optionale Nennstromregister 81 ist angelegt, wird aber zunächst nicht gepollt. Parameter werden nur gelesen, nicht verändert. Schalt-, Reset-, Kalibrier- und Freigabebefehle wurden nicht übernommen.

## Verbindung

Die Bestandskommunikation verwendete 9600 Baud, 8N1. Das ist eine beobachtete Einstellung, **keine bestätigte Werkseinstellung**. Teilnehmeradresse am eigenen Gerät prüfen. Ein Gateway ist auf genau diese seriellen Parameter einzustellen.

## Wichtige Adressen

- Adresse 9: Griff-/Schloss-/manueller Zustand laut Bestandsvorlage.
- Adresse 16: Frequenz, übernommener Faktor 0,01.
- Adressen 18/19: Rohwörter Spannung A; Zusammensetzung/Skalierung offen.
- Adressen 24/25: Rohwörter Strom A; Zusammensetzung/Skalierung offen.
- Adresse 81: Nennstrom, übernommener Faktor 0,1.

Vor produktivem Einsatz mit Anzeige und Herstellerunterlagen vergleichen. Eine B16-Kennzeichnung allein identifiziert kein einheitliches Modbus-Protokoll.

## ioBroker-Import

1. Eigene Modbus-Instanz verwenden; Host/COM-Port und Teilnehmeradresse selbst eintragen.
2. **Alias-Adressen / „showAliases“ ausschalten.** Alle TSV-Adressen sind die Protokolladressen ab 0. Die Adresse 0 darf nicht nochmals um 1 vermindert werden.
3. Die TSV-Datei in die passende Registertabelle importieren: Holdingregister = Funktion 03, diskrete Eingänge = Funktion 02, Coils = Funktion 01.
4. Zunächst nur wenige passende Register pollen. Schreibfreigaben bleiben ausgeschaltet.

Beim TSV-Import in der Oberfläche auf die Anzahl der Zeilen achten. Unbekannte oder nicht zur Hardware passende Datenpunkte zunächst deaktivieren. Die Dateien enthalten keine privaten IP-Adressen und keine ioBroker-Instanznummer.

## Dateien

| Datei | Zeilen | Funktionscode | Nachweis |
|---|---:|---:|---|
| [holding-registers.tsv](./holding-registers.tsv) | 34 | 3 | Bestandsvorlage; Modellzuordnung 2-polig B16 vom Betreiber bestätigt; Register nicht unabhängig herstellergeprüft |

Die maschinenlesbare Beschreibung steht in [geraet.json](./geraet.json).
