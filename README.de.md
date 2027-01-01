<p align="center"><img src="previews/banner.jpg" alt="Jukefin, ein Theme für Jellyfin im Stil einer Musik-App"></p>

<p align="center"><a href="README.md">English</a> · <b>Deutsch</b></p>

<p align="center">
  <a href="https://jellyfin.org"><img alt="Jellyfin 12" src="https://img.shields.io/badge/Jellyfin-12-1b7a3e?logo=jellyfin&logoColor=white"></a>
  <a href="https://www.jsdelivr.com/package/gh/Paspke/jukefin"><img alt="jsDelivr hits" src="https://img.shields.io/jsdelivr/gh/hm/Paspke/jukefin?label=jsDelivr&color=1b7a3e"></a>
  <a href="https://github.com/Paspke/jukefin/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Paspke/jukefin?color=1b7a3e"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-1b7a3e"></a>
</p>

# Jukefin

Ein Theme für den Webclient von Jellyfin 12, das sich wie eine Musik-App anfühlt: schwarzer Rahmen, abgerundete Flächen, die Bibliotheken links und zu jedem Cover ein passender Farbverlauf. Auf Desktop, Handy und TV. Eine Zeile zum Einbauen.

## Was es kann

- **Die Bibliothek immer im Blick.** Alle Bibliotheken stehen links. In schmalen Fenstern wird daraus ein Streifen mit Symbolen, und mit dem [Skript](#8-bibliothek-einklappen) lässt sie sich auch selbst einklappen.
- **Jede Seite in der Farbe ihres Covers.** Filme, Serien, Alben und Künstler bekommen einen Verlauf aus ihrem eigenen Bild.
- **Eine richtige Player-Leiste.** Cover, Knöpfe, Fortschritt und Lautstärke unten in einer Leiste, wie in einer Musik-App. Liedtext und Warteschlange passen dazu.
- **Ein eigenes Layout fürs Handy.** Tab-Leiste unten, der Abspielknopf in Reichweite des Daumens, eine kleine Karte für das laufende Lied und Menüs von unten.
- **Sechs Akzentfarben.** Alle wählen ihre eigene in den Jellyfin-Einstellungen. Auch in Hell.
- **Passende Bibliotheks-Covers.** Gezeichnet für elf Bibliothekstypen, mit Namen darauf. Lieber eigene Bilder? Es gibt eine [Version ohne Covers](#einbauen).
- **Ruhig.** Hover-Effekte sind sanft, und Covers, Knöpfe und Hintergründe springen beim Laden nicht.
- **Auch für Plugins.** [20 beliebte Plugins](#plugins) mit eigenen Seiten, Knöpfen oder Fenstern sind passend gestaltet.
- **Bereit für den [Theme Switcher](#theme-switcher).** Akzente, Covers und mehr lassen sich als Extras einzeln ein- und ausschalten.
- **Alles dabei.** Schriften, Symbole, Logo und Covers stecken in der einen CSS-Datei, sonst wird nichts geladen.
- **Rücksichtsvoll.** Sichtbarer Tastaturfokus, Sprachen von rechts nach links, reduzierte Bewegung und höherer Kontrast.

## Ansichten

| Startseite | Film |
|---|---|
| ![Startseite](previews/home.jpg) | ![Film](previews/movie.jpg) |
| **Bibliothek** | **Serie** |
| ![Bibliothek](previews/library.jpg) | ![Serie](previews/series.jpg) |
| **Musik** | **Album** |
| ![Musik](previews/music.jpg) | ![Album](previews/album.jpg) |
| **Player** | **Heller Modus** |
| ![Player](previews/player.jpg) | ![Heller Modus](previews/light.jpg) |
| **Login** | **Einstellungen** |
| ![Login](previews/login.jpg) | ![Einstellungen](previews/settings.jpg) |

**Handy**

![Handy](previews/mobile.jpg)

**Akzentfarben**

![Akzentfarben](previews/accents.jpg)

**Bibliotheks-Covers**

![Bibliotheks-Covers](previews/covers.jpg)

**Plugins**

![Plugins](previews/plugins.jpg)

## Einbauen

Eine der beiden Versionen wählen und ihre Zeile in das CSS-Feld einfügen.

**Mit Bibliotheks-Covers** (293 KB): Die Bibliotheken bekommen die Covers von oben.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/jukefin.css");
```

**Ohne Bibliotheks-Covers** (257 KB): Die Bibliotheken behalten ihre Bilder aus Jellyfin. Alles andere ist gleich.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/jukefin-no-covers.css");
```

- **Für alle auf dem Server:** Dashboard > Branding > Benutzerdefinierter CSS-Code, dann speichern.
- **Nur für dich:** Einstellungen > Anzeige > Benutzerdefinierter CSS-Code, dann speichern.

Nur eines der beiden Felder benutzen und andere Themes vorher entfernen, sonst blitzt beim Laden das alte Aussehen auf. Neu laden mit <kbd>Strg</kbd>+<kbd>Umschalt</kbd>+<kbd>R</kbd>.

<details>
<summary>Updates</summary>

Die Zeile oben bleibt bei Version 1.1.1. Für ein Update die Nummer ändern. Alle Versionen stehen im [Changelog](CHANGELOG.md). Mit `@1` statt `@v1.1.1` kommen alle Updates bis Version 2 von selbst, mit `@main` immer der neueste Stand.
</details>

<details>
<summary>Ohne CDN</summary>

Den ganzen Inhalt von [`theme/jukefin.css`](theme/jukefin.css) oder [`theme/jukefin-no-covers.css`](theme/jukefin-no-covers.css) in das CSS-Feld kopieren. Um Updates kümmerst du dich dann selbst.
</details>

### Theme Switcher

Mit dem [Theme-Switcher-Plugin](https://github.com/Paspke/jellyfin-theme-switcher) wählen alle Jukefin und die Extras selbst unter Einstellungen > Themes.

![Jukefin im Theme Switcher](previews/theme-switcher.jpg)

1. Dashboard > Themes öffnen, *Theme hinzufügen* wählen und das als Import-Link eintragen:

   ```css
   @import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/jukefin-no-covers.css");
   ```

2. Unter *Zusätze und Vorschaubild* die Extras hinzufügen, die zur Auswahl stehen sollen:

   | Name | Import-Link |
   |---|---|
   | Bibliotheks-Covers | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/library-covers.css");` |
   | Hell oder dunkel wie das Gerät | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/follow-system.css");` |
   | Bibliotheken als Kurzwahl | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/small-libraries.css");` |
   | Schmale Bibliothek | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/narrow-library.css");` |
   | Ohne Farbverläufe | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/plain-background.css");` |
   | Akzent: Grün | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-green.css");` |
   | Akzent: Blau | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-blue.css");` |
   | Akzent: Violett | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-violet.css");` |
   | Akzent: Pink | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-pink.css");` |
   | Akzent: Orange | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-orange.css");` |
   | Akzent: Mono | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-mono.css");` |

   Sollen alle die Covers sehen, bei *Bibliotheks-Covers* den Haken *Standardmäßig an* setzen.

3. Speichern. Das Vorschaubild wird automatisch gefunden.

- **Immer nur ein Akzent.** Sind mehrere angehakt, gilt der letzte in der Liste. Ist keiner angehakt, richtet sich der Akzent nach Einstellungen > Anzeige > Theme, wie [unten beschrieben](#1-akzentfarben-und-extras).
- **Der helle Modus** geht mit jedem Akzent: *Hell oder dunkel wie das Gerät* anhaken oder unter Einstellungen > Anzeige > Theme *Light* wählen.
- **Eigene Änderungen**, etwa ein Logo, kommen in das Feld *CSS* des Themes.

## Anpassen

Alles hier kommt unter die `@import`-Zeile oder in das Feld *CSS* des Theme Switchers.

### 1. Akzentfarben und Extras

Alle wählen selbst unter Einstellungen > Anzeige > Theme:

| Jellyfin-Theme | Akzent |
|---|---|
| Dark | Grün |
| Light | Grün, hell |
| Apple TV | Mono |
| Blue Radiance | Blau |
| Purple Haze | Violett |
| WMC | Orange |

Ein Akzent für alle, auch *Pink*, das es nur so gibt:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.1/theme/extras/accent-pink.css");
```

Die übrigen Extras funktionieren genauso:

| Datei | Wirkung |
|---|---|
| [`follow-system.css`](theme/extras/follow-system.css) | Hell oder dunkel, je nach Einstellung des Geräts |
| [`small-libraries.css`](theme/extras/small-libraries.css) | Bibliotheken auf der Startseite als kleine Kurzwahl statt großer Covers |
| [`narrow-library.css`](theme/extras/narrow-library.css) | *Deine Bibliothek* auch in großen Fenstern als schmale Leiste |
| [`plain-background.css`](theme/extras/plain-background.css) | Keine Farbverläufe |

`@import`-Zeilen stehen immer ganz oben, unter der des Themes.

### 2. Eigenes Logo

```css
html:root:root {
  --juk-logo-mask: none;
  --juk-logo-paint: url("https://example.com/my-logo.svg");
  --juk-logo-ratio: 4;        /* Breite geteilt durch Höhe */
  --juk-logo-size: 28px;      /* Höhe in der oberen Leiste */
  --juk-mark-mask: none;      /* das kleine Symbol */
  --juk-mark-paint: url("https://example.com/my-symbol.svg");
}
```

Bei einem einfarbigen Logo kommt das Bild in `--juk-logo-mask`, und `--juk-logo-paint` fällt weg. Es ist dann dunkel weiß und hell schwarz.

### 3. Form, Größe und Bewegung

```css
html:root:root {
  --juk-r-card: 8px;          /* Rundung der Poster und Covers */
  --juk-r-panel: 8px;         /* der großen Flächen */
  --juk-r-button: 999px;      /* der Knöpfe */
  --juk-gap: 8px;             /* schwarzer Abstand zwischen den Flächen */
  --juk-side: 24px;           /* Abstand an den Seiten */
  --juk-library: 280px;       /* Breite der Bibliotheksliste */
  --juk-hover-time: 0.7s;     /* sanfter Hover-Effekt der Karten, rein und raus */
  --juk-time: 0.35s;          /* Dauer von Menüs und Fenstern */
  --juk-glow: 1;              /* Stärke der Farbverläufe, 0 bis 1 */
}
```

### 4. Eigene Bibliotheks-Covers

Anime-, Manga- und Comic-Bibliotheken werden am Namen oder Ordner erkannt. Jedes Cover lässt sich ersetzen (nur in der Version mit Covers):

```css
html:root {
  --juk-cover-movies: url("https://example.com/movies.jpg");
  --juk-cover-names: none;    /* wer mag: keine Namen auf den Covers */
}
```

Es gibt: `movies`, `shows`, `anime`, `collections`, `live-tv`, `books`, `manga`, `comics`, `music`, `music-videos`, `playlists`.

### 5. Login-Hintergrund

Dashboard > Branding: den Splashscreen einschalten und [`assets/branding/jukefin-login.png`](assets/branding/jukefin-login.png) oder ein anderes Bild hochladen.

### 6. Favicon

CSS kann das Favicon nicht ändern. Zwei Wege, einer reicht:

- **Plugin:** [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector) installieren, ein Skript mit dem Inhalt von [`add-ons/jukefin-favicon.js`](add-ons/jukefin-favicon.js) anlegen und einschalten. Das Symbol nimmt dann die aktive Akzentfarbe an. Ist ein anderes Theme aktiv, kommt das von Jellyfin zurück.
- **Docker:** die Dateien wie in [`docker-compose.example.yml`](assets/favicon/docker-compose.example.yml) einbinden. Das ändert auch das Symbol der installierten Web-App.

### 7. Auswahlmenüs in Firefox

Chromium-Browser zeigen die Auswahlmenüs (Audio, Untertitel, Einstellungen) von selbst im Stil des Themes. Firefox erlaubt das per CSS nicht. Wer es dort auch möchte, fügt [`add-ons/jukefin-select-menu.js`](add-ons/jukefin-select-menu.js) mit dem Plugin JavaScript Injector hinzu.

### 8. Bibliothek einklappen

[`add-ons/jukefin-library.js`](add-ons/jukefin-library.js) mit dem Plugin JavaScript Injector hinzufügen. Neben *Deine Bibliothek* erscheint dann ab 900 px Fensterbreite ein Knopf, der die Liste zu einer schmalen Leiste einklappt und wieder öffnet. Die Auswahl bleibt im Browser gespeichert. Ohne Jukefin, auf dem Handy und am TV bleibt der Knopf unsichtbar.

Soll die Leiste auch auf großen Bildschirmen schon schmal starten, zusätzlich [`theme/extras/narrow-library.css`](theme/extras/narrow-library.css) laden.

## Kompatibilität

| | |
|---|---|
| **Jellyfin** | Getestet mit 12.0 und 12.4, im neuen Layout. Versionen vor 12 werden nicht unterstützt. |
| **Chrome, Edge und andere Chromium-Browser** | Alles. |
| **Firefox** | Alles. Auswahlmenüs brauchen das [Skript](#7-auswahlmenüs-in-firefox). |
| **Safari** | Nicht getestet. |
| **Apps** | Sollte in Apps funktionieren, die den Webclient zeigen, ist dort aber noch nicht getestet. Native Apps wie Swiftfin oder Jellyfin für Android TV laden kein CSS. |
| **Plugins** | 20 Plugins sind passend gestaltet, siehe [unten](#plugins). |
| **Admin-Dashboard** | Behält das Aussehen von Jellyfin, auch die Einstellungsseiten der Plugins. Jellyfin 12 lädt dort kein eigenes CSS. |

### Plugins

Beliebte Plugins, die etwas im Webclient zeigen und mit Jellyfin 12 laufen:

| Plugin | Gestaltet |
|---|---|
| [Intro Skipper](https://github.com/intro-skipper/intro-skipper) | Überspringen-Knopf, bleibt über den Player-Knöpfen |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Panel, Knöpfe in der Leiste, alle Seiten, Seerr-Fenster |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Reihen, Beschriftungen, Top Ten |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | Das große Bild auf der Startseite |
| [Merge Versions](https://github.com/danieladov/jellyfin-plugin-mergeversions) | Versionsauswahl auf der Detailseite |
| [InPlayerEpisodePreview](https://github.com/Namo2/InPlayerEpisodePreview) | Folgenliste im Player |
| [SmartLists](https://github.com/jyourstone/jellyfin-smartlists-plugin) | Die Seite für eigene Listen |
| [Jellyfin Security (2FA)](https://github.com/ZL154/JellyfinSecurity) | Login-Knöpfe, Eintrag in den Einstellungen |
| [Lyrics](https://github.com/jellyfin/jellyfin-plugin-lrclib) | Liedtextseite |
| [SSO](https://github.com/K0lin/jellyfin-plugin-sso) | Login-Knopf |
| [Editor's Choice](https://github.com/lachlandcp/jellyfin-editors-choice-plugin) | Banner auf der Startseite |
| [Custom Tabs](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs) | Einträge in der Bibliotheksliste |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Einträge im Benutzermenü |
| [SeerrFin](https://github.com/varunaditya-plus/SeerrFin) | Tabs, Karten, Anfrage-Fenster |
| [Doomsday](https://github.com/tjklint/jellyfin-doomsday) | Knopf in der Leiste, Farben der Seite |
| [AI Upscaler](https://github.com/Kuschel-code/JellyfinUpscalerPlugin) | Menü im Player |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Reihen auf der Startseite |
| [HoverTrailer](https://github.com/Fovty/HoverTrailer) | Trailer-Vorschau |
| [MDBList Ratings](https://github.com/Druidblack/Jellyfin.Plugin.MDBList_Ratings) | Bewertungen auf der Detailseite |
| [Achievement Badges](https://github.com/ZL154/AchievementBadges_for_Jellyfin) | Erfolge, Freunde, Einstellungen |

Außerdem gestaltet: [Theme Switcher](https://github.com/Paspke/jellyfin-theme-switcher) und [Recent Searches](https://github.com/Paspke/jellyfin-recent-searches), das die letzten Suchen auf der Suchseite zeigt.

Plugins ohne eigene Oberfläche, etwa für Metadaten, brauchen keine Gestaltung und funktionieren einfach.

## Wenn etwas nicht stimmt

1. **Nichts ändert sich, oder eine alte Version erscheint.** Neu laden mit <kbd>Strg</kbd>+<kbd>Umschalt</kbd>+<kbd>R</kbd>. In Apps ab- und wieder anmelden.
2. **Die Detailseite zeigt oben kein großes Bild, nur Farben.** Einstellungen > Anzeige > Hintergründe einschalten. Das gilt für jedes Konto einzeln. Titel ohne Hintergrundbild zeigen keins.
3. **Etwas überlappt oder sieht kaputt aus.** Zuerst anderes eigenes CSS entfernen. Bleibt es, gern ein Issue mit Screenshot, Jellyfin-Version und Browser öffnen.

## Mitmachen

Das Theme liegt in [`theme/src`](theme/src), eine Datei pro Bereich. `theme/jukefin.css`, `theme/jukefin-no-covers.css` und `theme/extras` werden daraus gebaut, also bitte nicht direkt ändern.

```bash
python tools/build_theme.py
```

- **Ein eigener Akzent:** eine Zeile unter `ACCENTS` in [`tools/build_theme.py`](tools/build_theme.py) ergänzen und neu bauen. Er erscheint in `theme/extras`.
- **Logo, Symbole und Login-Hintergrund:** `pip install -r tools/requirements.txt`, `playwright install chromium`, dann `python tools/build_assets.py`, in einem anderen Akzent mit `python tools/build_assets.py blue`.

Fehler gefunden oder eine Idee? Einfach ein Issue öffnen. Änderungen stehen im [Changelog](CHANGELOG.md).

## Dank

- Schrift: [Figtree](https://github.com/erikdkennedy/figtree) von Erik Kennedy, [SIL OFL 1.1](licenses/Figtree-OFL.txt)
- Symbole: [Material Symbols](https://github.com/google/material-design-icons) von Google, [Apache 2.0](licenses/MaterialSymbols-Apache-2.0.txt)
- Alle Filme, Serien, Alben und Personen auf den Bildern sind erfunden und für diese Vorschau gezeichnet.

Das Aussehen ist von Spotify inspiriert. Jukefin ist ein unabhängiges Projekt, enthält keine Logos, Schriften oder Bilder von Spotify und hat nichts mit Spotify oder Jellyfin zu tun. Veröffentlicht unter der [MIT-Lizenz](LICENSE).
