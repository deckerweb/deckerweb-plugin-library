# deckerweb Plugin Library

[English](README)

![deckerweb Library](https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/assets/banner-1b-de.png)

## Über die Library

Die deckerweb Plugin Library ergänzt WordPress um einen ausgewählten Katalog von deckerweb Plugins. Sie wird mit bestimmten Plugins mitgeliefert und bietet dir unter **Plugins → Plugin hinzufügen → deckerweb** eine weitere Möglichkeit, hilfreiche Erweiterungen zu entdecken und zu installieren. Der gewohnte WordPress.org-Katalog bleibt die Standardansicht.

Wenn du in einem Plugin den Ordner `includes/deckerweb-plugin-library/` entdeckt hast: Dort liegt die gemeinsame Komponente hinter diesem Katalog. Der Plugin-Autor hat sie bewusst eingebunden. Du musst dafür kein zusätzliches Library-Plugin installieren oder einrichten.

Dieses Repository enthält die wiederverwendbare PHP-Komponente, den Katalog, Einbindungsbeispiele und Dokumentation. Entwickler können den Code durchstöbern, unter seiner Lizenz weiterverwenden oder als Anregung für eine eigene Lösung nutzen.

Installation und Aktivierung erfolgen direkt in der ausgewählten Karte. Status und Fehler erscheinen dort; Suche, Serienfilter und Scrollposition bleiben erhalten. Dateisystem-Zugangsdaten verwenden den nativen WordPress-Dialog. Ohne JavaScript bleibt der geprüfte Formularweg verfügbar.

Komponente: **Library 1.3.0**. Siehe [Website](https://deckerwebplugins.com/de/library/), [Katalog](CATALOG-de) und [Prüfstand](VALIDATION-1.3.0-de).

Aktueller Onlinekatalog: **2026-12-07.1 · 33 Plugins · acht Serien**. Library-Komponente: **1.3.0**. Katalogentdeckung und Erstinstallation sind von normalen Bestandsupdates getrennt.

**Version:** 1.3.0 · WordPress ≥ 6.4 · PHP ≥ 8.0

[Dokumentation](INTEGRATION-de) · [Fragen nach Themen](FAQ-de) · [Sicherheit](SECURITY-de)

## Die Library in WordPress

![Library 1.3.0: kompakte Serien- und Statusfilter über den Plugin-Karten](https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/assets/catalog-filters-de-1.3.0.png)

Serien, Suche und Plugin-Status in einer kompakten Leiste kombinieren. Die Auswahl wird pro Benutzer gespeichert.

![Library 1.3.0: Katalog mit 32 Plugins und aktuellen lokalen Originalicons](https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/assets/catalog-overview-de-1.3.0.png)

Der Katalog mit 32 freigegebenen Plugins und ihren lokalen Originalicons. Die Aufnahmen zeigen Library 1.3.0 und Katalogrevision 2026-11-08.1; verfügbare Versionen können sich ändern.


## Inhalt

- [Auf einen Blick](#at-a-glance)
- [Einbindung](#installation)
- [Funktionen](#features)
- [Für Plugin-Nutzer](#for-users)
- [Für Entwickler](#for-developers)
- [FAQ](#faq)
- [Changelog](#changelog)
- [Autor und Umfang](#author)
- [Unterstützung](#support)

<a id="at-a-glance"></a>
## Auf einen Blick

- Ausgewählte öffentliche GitHub-Releases mit lokalen Icons und klaren Voraussetzungen.
- Suche, Serien- und Statusfilter, persönliche Sortierung und passende Trefferzahlen.
- Optionaler täglicher Online-Katalog; unabhängige Updateprüfungen installierter Plugins.

<a id="installation"></a>
## Einbindung und erste Schritte

Siehe [integration](INTEGRATION-de), [data](DATA-de), [tests](TESTING-de) und [security](SECURITY-de).

[Serien und Filter](SERIES-de).

<a id="features"></a>
## Hauptfunktionen

### Passende Plugins finden

Plugins → Plugin hinzufügen → deckerweb öffnen. Suche, verfügbare Serien, Plugin-Status und „Passt zu meiner Installation“ kombinieren. Jede Karte erklärt Voraussetzungen und Pausenhinweise; Installation und Aktivierung bleiben getrennt.

### Freigegebene Katalogupdates

Die öffentliche GitHub-Katalogadresse ist vorausgefüllt. Online-Abfragen in den Library-Einstellungen aktivieren. Die Anzeige wird 24 Stunden gespeichert. Freigegebene Plugin-Releases können sich ohne Austausch des Library-Codes ändern. [Kataloganleitung](CATALOG-de).

### Gemeinsame Einstellungen und sichere Pakete

Installierte Hosts teilen Einstellungen; Deaktivieren erhält Daten. Frische Freigabe, Prüfsummen und Archivprüfung schützen Erstinstallationen; Bestandsupdates verwenden ihren normalen Updater. [Daten](DATA-de) · [Updater-Einbindung](UPDATER-de).

### Persönliche Filter und klarer Status

Im Katalog stehen Standard, Name A–Z, Name Z–A, zuletzt aktualisiert und zufällig entdecken zur Wahl. Die Ansicht wird pro WordPress-Benutzer gespeichert; Neu mischen ändert die Zufallsreihenfolge. Filter bleiben bei der Rückkehr erhalten. Die Library-Einstellungen enthalten aufklappbare technische Informationen mit Kopierfunktion, ohne Zugangsdaten oder Website-Inhalte. Git-Updater-Konflikte werden lokal erkannt; ein gezielter Hinweis erklärt bei Bedarf die vorübergehende Deaktivierung.

Suche, Serien, passende Voraussetzungen und Plugin-Status kombinieren. Zur Auswahl stehen Alle, Nicht installiert, Installiert, Aktiv, Inaktiv und Update verfügbar. Der Status bezieht sich auf die aktuelle Website oder das Netzwerk. Update verfügbar verwendet vorhandene WordPress-Angebote für installierte Plugins, unabhängig von Katalogversionen. Kein Update gemeldet behauptet keine frische Releaseprüfung. Die Trefferzahl berücksichtigt alle ausgewählten Filter. Filter zurücksetzen leert Suche und Filter, erhält aber die persönliche Sortierung. Die Auswahl wird pro Benutzer gespeichert. Erfolgreiche Inline-Aktionen aktualisieren die passenden Karten; fehlgeschlagene Aktionen bleiben sichtbar. Filtern benötigt keine zusätzlichen GitHub-Anfragen. Herkunft und Revision des Katalogs stehen über den Bedienelementen.

Katalogaktionen nennen fehlgeschlagene Anfrage- und Prüfschritte, ohne fremde Antworttexte, Zugangsdaten oder private Pfade anzuzeigen.

[Schematische Katalogübersicht](https://raw.githubusercontent.com/wiki/deckerweb/deckerweb-plugin-library/assets/banner-de.png)


<a id="for-users"></a>
## Die Library in deinem Plugin entdeckt?

### Du entscheidest, was installiert wird

Der Katalog zeigt ausgewählte öffentliche GitHub-Releases, ihre Voraussetzungen und fehlende Abhängigkeiten. Das Öffnen einer Karte installiert nichts. Du startest die Installation selbst; die Aktivierung ist ein eigener Schritt. Benötigte Drittanbieter-Plugins werden nicht automatisch installiert.

Unter **Einstellungen → deckerweb Library** beziehungsweise in den Netzwerkeinstellungen einer Multisite kannst du den Katalog ausblenden. Bereits eingerichtete Updates bleiben dabei erhalten. Enthalten mehrere installierte Plugins die Library, teilen sie einen Katalog und seine Einstellungen, statt die Oberfläche mehrfach anzulegen.

### Externe Verbindungen sind nachvollziehbar

Der mitgelieferte Katalog und seine Icons lassen sich lokal anzeigen. Der optionale Online-Katalog ist **standardmäßig ausgeschaltet**. Wenn du ihn aktivierst, liest die Library den öffentlichen Katalog von GitHub und speichert die Anzeige 24 Stunden zwischen. Du kannst ihn auch manuell aktualisieren. Eine Plugin-Installation lädt das ausgewählte, freigegebene GitHub-ZIP. Erstinstallationen im Online-Modus prüfen die Freigabe nochmals frisch. Bestandsupdates verwenden unabhängig davon ihren normalen Updater.

Der jeweilige Server sieht dabei die anfragende IP-Adresse. Die Library überträgt weder deine Website-URL noch Nutzer-ID oder Plugin-Inventar und enthält keine Telemetrie. Bestehende Plugin-Updater können eigene Verbindungen aufbauen; dazu gilt die Dokumentation des einbettenden Plugins. Für den öffentlichen Katalog und öffentliche Paketdownloads brauchst du keinen GitHub-Account oder Nutzer-Token.

### Prüfungen vor der Installation

Die Library prüft WordPress-/PHP-Anforderungen, angegebene Abhängigkeiten, Paketidentität, Prüfsumme und Archivstruktur. Das hilft, unerwartete Pakete zurückzuweisen, garantiert aber nicht, dass jedes Plugin zu jeder Website passt. Lies die jeweilige Plugin-Dokumentation und nutze deinen gewohnten Backup- und Testablauf.

Das Deaktivieren eines einbettenden Plugins erhält gemeinsame Library-Einstellungen. Richtig eingebundene Plugins bereinigen temporäre Library-Daten bei der Deinstallation des letzten Hosts; das Löschen der Einstellungen ist optional. Über den Katalog installierte Plugins und deren Inhalte bleiben erhalten. Siehe [Datenhaltung und Bereinigung](DATA-de).

<a id="for-developers"></a>
## Für Entwickler: durchstöbern, nutzen, anpassen

Die Library steht unter **GPL-2.0-or-later**. Du kannst den Code unter dieser Lizenz studieren, weiterverwenden und anpassen. Erhalte Copyright- und erforderliche Herkunftshinweise. Prüfe vor der Übernahme von Grafiken oder Branding die gesonderten [Grafikhinweise](ASSETS-de).

### Mit dem Einbindungsvertrag starten

Die Komponente benötigt **WordPress 6.4+ und PHP 8.0+**, für Paketinstallationen außerdem **ZipArchive**. Ein Host-Plugin oder Katalogeintrag kann höhere Anforderungen haben. Kopiere nur `lib/` nach `includes/deckerweb-plugin-library/` im Host und registriere die Library vor `plugins_loaded`:

```php
require_once __DIR__ . '/includes/deckerweb-plugin-library/bootstrap.php';
deckerweb_library_register_v2(
    __FILE__,
    [],
    __DIR__ . '/includes/deckerweb-plugin-library'
);
```

Das ist der Einstieg, nicht die gesamte Einbindung. Die [Integrationsanleitung](INTEGRATION-de) beschreibt den erforderlichen Uninstall-Vertrag, Übersetzungen über die Host-Textdomain und Prüfungen mit mehreren Kopien. Erhalte den eigenen Updater des Hosts; die [Kataloganbindung](UPDATER-de) ist optional. Liefere die Laufzeitdateien aus, nicht die Entwicklungswerkzeuge oder das gesamte Repository. Die aktuelle Library und der deckerweb Updater bleiben aus WordPress.org-Builds ausgeschlossen; dieses Kit ist für Direktvertrieb vorgesehen.

### Ein sinnvoller Weg durch den Code

- [`lib/bootstrap.php`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/lib/bootstrap.php): Registrierung und Auswahl einer kompatiblen gemeinsamen Laufzeit.
- [`lib/src/Catalog.php`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/lib/src/Catalog.php): Katalogvalidierung, erlaubte Quellen und unabhängige Caches.
- [`lib/src/Requirements.php`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/lib/src/Requirements.php) und [`lib/src/Package.php`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/lib/src/Package.php): Voraussetzungen, Paketprüfung und begrenzte Archivverarbeitung.
- [`lib/lifecycle.php`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/lib/lifecycle.php): gemeinsame Datenhaltung und Bereinigung nach dem letzten Host.
- [`tools/refresh-catalog.py`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/tools/refresh-catalog.py) und [`tools/approve-catalog.py`](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/tools/approve-catalog.py): Kandidat erstellen, prüfen und exakt freigegebene Daten exportieren. Die Veröffentlichung bleibt eine separate Betreiberaktion.

### Einen eigenen Katalog bauen

Die ausgelieferte Implementierung ist bewusst auf freigegebene deckerweb Repositories und Katalogquellen beschränkt. Eine beliebige JSON-URL einzutragen reicht für einen anderen Herausgeber nicht aus. Passe erlaubte Quellen, Repository-Identitäten, Paketregeln, Serien, Übersetzungen und gemeinsame Laufzeitverwaltung gezielt an und teste sie. Vermeide Namespace- und Bootstrap-Kollisionen, wenn deine Variante neben deckerweb Plugins laufen kann.

Trenne Katalogmetadaten von Komponenten-Releases, speichere die Anzeige zwischen und frage GitHub nicht bei jedem Seitenaufruf ab. Prüfe Paketfreigaben vor entsprechenden Aktionen frisch und erhalte unabhängige Host-Updatewege. Siehe [Kataloganleitung](CATALOG-de), [Testanleitung](TESTING-de) und [Release-Konventionen](CONVENTIONS-de). Ideen und Implementierungsfragen sind in den Issues und Discussions dieses Repositories willkommen; private Sicherheitsmeldungen zu einer eingebetteten Kopie gehören in das Repository ihres Host-Plugins.


## FAQ

### Wo ist der Katalog?

Plugins → Plugin hinzufügen → deckerweb öffnen. WordPress.org bleibt die Standardansicht.

### Begrenzt der Onlinekatalog Pluginupdates?

Nein. Mit Library 1.3.0 und Updater 2.4.0 verwenden installierte Plugins ihren normalen WordPress-Updater, unabhängig von Katalogeinstellung und Katalogversion. Die Library zeigt die tatsächlich installierte Version und vorhandene WordPress-Updateangebote. Eine Katalogversion bestimmt nur das geprüfte Paket für die Erstinstallation. Beim Stöbern gibt es keine zusätzlichen GitHub-Releaseabfragen. Normale Prüfintervalle, Caches und technische Anforderungen gelten weiterhin. Automatische Installation wird dadurch nicht aktiviert. Ältere Komponentenkombinationen können bis zum Update ihr bisheriges Verhalten behalten. Siehe die [Updateanleitung](CATALOG-de#pluginupdates-und-der-onlinekatalog).

### Warum ist eine Installation nicht verfügbar?

Die Karte nennt WordPress-/PHP-Anforderungen und den angebotenen Release. Fehlende Mutter-Plugins oder Themes sind bei Katalogversionen mit geprüfter Pausenregel ein Hinweis: Installation und Aktivierung bleiben möglich, während abhängige Funktionen pausieren. Ältere installierte Versionen können noch Pflichtabhängigkeiten haben. Native WordPress-Sperren und Plattformanforderungen gelten weiterhin. Voraussetzungen werden nicht automatisch installiert; Aktivierung ist ein eigener Schritt.

### Kann der Katalog ausgeblendet werden?

Unter Einstellungen → deckerweb Library (bei Multisite in den Netzwerkeinstellungen). Ausblenden erhält Abhängigkeitsprüfungen und normale Pluginupdates. Der Onlineabruf ist eine getrennte Einstellung für Katalogmetadaten und Erstinstallationen.

### Was passiert beim Entfernen eines Hosts?

Ein weiterer installierter Host erhält gemeinsam genutzte Daten, auch deaktiviert. Der letzte Host bereinigt temporäre Library-Daten und Caches. Einstellungen bleiben ohne ausdrücklich aktivierte Löschoption erhalten. Installierte Plugins und Inhalte bleiben bestehen. Hosts müssen den mitgelieferten Uninstall-Vertrag aufrufen.

### Wird Multisite unterstützt?

Library-Einstellungen gelten je Netzwerk; Katalogansichten sind persönlich. Pluginaktionen berücksichtigen Website-/Netzwerkrechte und den jeweiligen Katalogeintrag. Multisite Toolbar Additions unterstützt Einzelwebsites und Multisite. Daily Scripture erlaubt Netzwerkaktivierung ab Version 1.0.0. Die aktuelle Bricks-QuickNav-Katalogversion hat keine pauschale Sperre auf Website-Aktivierung; themeabhängige Funktionen richten sich weiterhin nach dem aktiven Theme der jeweiligen Website. Der Prüfstand nennt den tatsächlich getesteten Umfang.

### Wie wird eine Sicherheitslücke gemeldet?

Im Host-Plugin-Repository Security → Advisories → Report a vulnerability verwenden. Host- und Library-Version nennen; Sicherheitsdetails nicht in öffentlichen Issues posten. Hosts müssen den privaten Meldeweg vor Veröffentlichung aktivieren.

[Vollständige Fragen nach Themen](FAQ-de).

<a id="changelog"></a>
## Änderungsverlauf

### 1.3.0 · 2026-11-08

- **Neu:** Bestandsupdates sind unabhängig von Onlinekatalog-Einstellung und Katalogversionen.
- **Verbessert:** Karten zeigen tatsächlich installierte Versionen und normale WordPress-Updateangebote, auch neuere Releases als im Katalog.
- **Verbessert:** Freigegebenen eingebauten Katalog und lokale Originalicons aktualisiert.
- **Behoben:** Veraltete katalogverwaltete Updateangebote entfernen und installierte Identität vor expliziten Updates prüfen.
- **Behoben:** Bei der Aktivierung eines vorhandenen Plugins die Voraussetzungen seiner installierten Version prüfen.
- **Behoben:** Parallele Installations- und Temporärdateieinträge unabhängig speichern und eigene Erstinstallationsdateien nach Fehlern zuverlässig bereinigen.
- **Sonstiges:** Altplugins ohne normalen Updateanbieter benötigen einmalig ein manuelles ZIP-Update; die Library liefert keine katalogverwalteten Ersatz-Updateangebote mehr.

### 1.2.0 · 2026-10-30

- **Neu:** Plugins nach Installation, Aktivierung und verfügbaren Katalogupdates filtern, mit passender Trefferzahl.
- **Verbessert:** Plugin-Status und Treffer werden nach erfolgreichen Katalogaktionen aktualisiert. Filter zurücksetzen erhält die persönliche Sortierung.
- **Verbessert:** Aktualisierter eingebauter Katalog und lokale Originalicons.
- **Verbessert:** Katalog- und Downloadfehler nennen die betroffene Fehlerstufe sowie eine bereinigte Verbindungs-, HTTP-, Prüfsummen- oder Archivursache.
- **Verbessert:** Kompaktere Katalogfilter erhalten vertraute WordPress-Bedienelemente und Tastaturfokus.
- **Behoben:** Katalogaktionen bleiben auch nach Filter- oder Sortierwechseln inline.

### 1.1.0 · 2026-10-21

- **Verbessert:** Aktualisierter freigegebener Katalog und lokale Originalicons mit weniger Bild-Doppeldateien. Kürzel erhalten dezente Hintergrundfarben; Karten reagieren auf Maus und Tastaturfokus.
- **Behoben:** Strengere Bereinigung von Admin-Eingaben und kontextgerechte Absicherung der Katalogausgabe.
- **Behoben:** Inline-Updates berücksichtigen die Nonce-Prüfung von Git Updater, ohne die Library-Autorisierung abzuschwächen; fehlgeschlagene Aktionen bleiben als Fehler erkennbar.
- **Behoben:** Gezielte Katalogupdates erkennen passende GitHub-Quellarchivangebote und installieren weiterhin ausschließlich das freigegebene Release-ZIP mit geprüfter Prüfsumme.

### 1.0.0 · 2026-10-15

- **Neu:** Persönliche Katalogsortierung, stabile Zufallsansicht und kopierbare technische Informationen in den Library-Einstellungen.
- **Verbessert:** Gespeicherte Filter, klarer Katalogstatus und Plugin-Aktivierungszustand, aktualisierte freigegebene Releases und lokale Originalicons.
- **Behoben:** Inline-Installationen übergeben die native Pluginidentität für die Zusammenarbeit mit Git Updater. Verlaufsdialoge behalten native Schließ- und Dokumentationslink-Fallbacks.

### 0.9.0 · 2026-10-10

- **Neu:** Geprüfte installierte Katalogplugins direkt in ihren Karten aktualisieren, einschließlich älterer Releases ohne Updater.
- **Neu:** Katalogdefinierte Serien, übersetzte Kategorien, Reihenfolge und versionsabhängige Regeln für sichere Funktionspausen.
- **Verbessert:** Aktuelle freigegebene Katalogpakete und lokale Originalicons, einschließlich Builder Content Guide und Admin-Serie.
- **Verbessert:** Gemeinsame Einstellungen direkt speichern und Library-Aktionen innerhalb der WordPress-Verwaltung halten.
- **Behoben:** Frühe Ausfallmeldungen verwenden Host-Sprachressourcen; die Aktivierungsübergabe ist direkt an der Funktion dokumentiert.

### 0.8.1 · 2026-10-08

- **Neu:** Katalogserien Werkzeuge und Shop mit rückwärtskompatiblen Metadaten.
- **Verbessert:** Der mitgelieferte Katalog enthält alle 20 freigegebenen Plugins und ihre aktuellen lokalen Icons.
- **Verbessert:** Nach unterbrochenen Inline-Aktionen den Plugin-Status prüfen, ohne eine erfolgreiche Aktion zu wiederholen.
- **Verbessert:** Builder-Laufzeitmarker der aktiven Installation zuordnen und den versionsabhängigen Aktivierungsvertrag von Oxygen QuickNav 2.0 berücksichtigen.
- **Verbessert:** Pakete, Voraussetzungen und Originalicons von Oxygen QuickNav2.0.0 und Quick Edit Featured Image1.4.0 aktualisiert.
- **Behoben:** Beim Entfernen des letzten Hosts werden aktuelle Katalog- und Update-Caches ebenso wie ältere Caches bereinigt.
- **Behoben:** Der aktuelle Deinstallationseinstieg bleibt wirksam, wenn zuvor eine ältere Cleanup-Kopie geladen wurde.

### 0.7.0 · 2026-10-07

- **Verbessert:** Katalogplugins direkt in ihrer Karte installieren und aktivieren, mit Status und Fehlern an Ort und Stelle.
- **Verbessert:** Die freigegebenen dreistelligen Fallback-Kürzel verwenden, wenn kein Originalicon verfügbar ist.

[ Vollständiger Änderungsverlauf ](CHANGELOG-de)

<a id="author"></a>
## Autor und Umfang

Entwickelt und herausgegeben von David Decker — DECKERWEB. Gemeinsame eingebettete Komponente für direkt vertriebene Plugins, kein eigenständiges WordPress.org-Plugin.

<a id="support"></a>
## Fragen, Sicherheit und Unterstützung

Normale Fehler und Fragen im Repository des einbettenden Hosts melden; Sicherheitsdetails über dessen privaten Meldeweg. [Sicherheitsrichtlinie](SECURITY-de).

[Newsletter](https://deckerwebplugins.com/newsletter/?source=deckerweb-plugin-library&platform=github&lang=de)

[Ko-fi](https://ko-fi.com/deckerweb) · [Buy Me a Coffee](https://buymeacoffee.com/daveshine) · [PayPal](https://paypal.me/deckerweb)

## Copyright und Lizenzen

Copyright © 2026 David Decker — DECKERWEB. GPL-2.0-or-later. [Lizenz](https://github.com/deckerweb/deckerweb-plugin-library/blob/main/LICENSE) · [Grafiken und Herkunft](ASSETS-de).
