<p align="center"><img src="previews/banner.jpg" alt="Jukefin, a theme for Jellyfin in the style of a music app"></p>

<p align="center"><b>English</b> · <a href="README.de.md">Deutsch</a></p>

<p align="center">
  <a href="https://jellyfin.org"><img alt="Jellyfin 12" src="https://img.shields.io/badge/Jellyfin-12-1b7a3e?logo=jellyfin&logoColor=white"></a>
  <a href="https://www.jsdelivr.com/package/gh/Paspke/jukefin"><img alt="jsDelivr hits" src="https://img.shields.io/jsdelivr/gh/hm/Paspke/jukefin?label=jsDelivr&color=1b7a3e"></a>
  <a href="https://github.com/Paspke/jukefin/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Paspke/jukefin?color=1b7a3e"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-1b7a3e"></a>
</p>

# Jukefin

A theme for the Jellyfin 12 web client that feels like a music app: black frame, rounded surfaces, your libraries on the left, and a colour gradient from every cover. On desktop, phone and TV. One line to install.

## Key features

- **Your library, always there.** All libraries stay on the left. On narrow windows the list shrinks to a strip of icons, and with the [add-on](#8-collapsible-library) you can fold it yourself.
- **Every page takes the colour of its cover.** Films, series, albums and artists get a gradient made from their own picture.
- **A real player bar.** Cover, controls, progress and volume in one bar at the bottom, like in a music app. Lyrics and queue match.
- **A phone layout of its own.** Tab bar at the bottom, play button within reach of your thumb, a small card for the song that is playing, and menus from the bottom.
- **Six accent colours.** Every user picks their own in the Jellyfin settings. Light mode included.
- **Library covers that match.** Drawn for eleven library types, with the name on them. Prefer your own pictures? There is a [version without covers](#how-to-install-this-theme).
- **Calm.** Hover effects are soft, and covers, buttons and backdrops do not jump while a page loads.
- **Made for plugins too.** [20 popular plugins](#plugins) with pages, buttons or windows of their own are styled to match.
- **Ready for the [Theme Switcher](#theme-switcher).** Accents, covers and more become extras that every user switches on or off.
- **Everything included.** Fonts, icons, logo and covers are inside the one CSS file, nothing else is loaded.
- **Considerate.** Visible keyboard focus, right-to-left languages, and support for reduced motion and higher contrast.

## Theme showcase

| Home | Movie |
|---|---|
| ![Home](previews/home.jpg) | ![Movie](previews/movie.jpg) |
| **Library** | **Series** |
| ![Library](previews/library.jpg) | ![Series](previews/series.jpg) |
| **Music** | **Album** |
| ![Music](previews/music.jpg) | ![Album](previews/album.jpg) |
| **Player** | **Light mode** |
| ![Player](previews/player.jpg) | ![Light mode](previews/light.jpg) |
| **Login** | **Settings** |
| ![Login](previews/login.jpg) | ![Settings](previews/settings.jpg) |

**Phone**

![Phone](previews/mobile.jpg)

**Accent colours**

![Accent colours](previews/accents.jpg)

**Library covers**

![Library covers](previews/covers.jpg)

**Plugins**

![Plugins](previews/plugins.jpg)

## How to install this theme?

Choose one of the two versions and paste its line into the custom CSS box.

**With library covers** (293 KB): your libraries get the covers shown above.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/jukefin.css");
```

**Without library covers** (257 KB): your libraries keep the pictures they have in Jellyfin. Everything else is the same.

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/jukefin-no-covers.css");
```

- **For everyone on your server:** Dashboard > Branding > Custom CSS code, then save.
- **Only for you:** Settings > Display > Custom CSS code, then save.

Use only one of the two boxes and remove other themes first, otherwise the old look flashes up while loading. Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>.

<details>
<summary>Updates</summary>

The line above stays on version 1.1.0. To update, change the number. Every version is listed in the [changelog](CHANGELOG.md). With `@1` instead of `@v1.1.0` you get all updates up to version 2 automatically, with `@main` always the latest state.
</details>

<details>
<summary>Without a CDN</summary>

Copy the whole content of [`theme/jukefin.css`](theme/jukefin.css) or [`theme/jukefin-no-covers.css`](theme/jukefin-no-covers.css) into the custom CSS box. Updates are then up to you.
</details>

### Theme Switcher

With the [Theme Switcher plugin](https://github.com/Paspke/jellyfin-theme-switcher), users pick Jukefin and its extras under Settings > Themes.

![Jukefin in the Theme Switcher](previews/theme-switcher.jpg)

1. Open Dashboard > Themes, choose *Add theme* and enter this as the import link:

   ```css
   @import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/jukefin-no-covers.css");
   ```

2. Under *Extras and preview image*, add the extras you want to offer:

   | Name | Import link |
   |---|---|
   | Library covers | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/library-covers.css");` |
   | Follow the device: light or dark | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/follow-system.css");` |
   | Libraries as shortcuts | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/small-libraries.css");` |
   | Narrow library | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/narrow-library.css");` |
   | No colour gradients | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/plain-background.css");` |
   | Accent: Green | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-green.css");` |
   | Accent: Blue | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-blue.css");` |
   | Accent: Violet | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-violet.css");` |
   | Accent: Pink | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-pink.css");` |
   | Accent: Orange | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-orange.css");` |
   | Accent: Mono | `@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-mono.css");` |

   Turn on *On by default* for *Library covers* if everyone should see them.

3. Save. The preview image is found automatically.

- **One accent at a time.** If several are ticked, the last one in the list wins. With none ticked, the accent follows Settings > Display > Theme as [described below](#1-accent-colours-and-extras).
- **Light mode** works with every accent: tick *Follow the device*, or choose *Light* under Settings > Display > Theme.
- **Your own changes**, such as a logo, go into the *CSS* field of the theme.

## How to customise this theme?

Put these below the `@import` line, or into the *CSS* field of the Theme Switcher.

### 1. Accent colours and extras

Every user chooses under Settings > Display > Theme:

| Jellyfin theme | Accent |
|---|---|
| Dark | Green |
| Light | Green, light |
| Apple TV | Mono |
| Blue Radiance | Blue |
| Purple Haze | Violet |
| WMC | Orange |

One accent for everyone, including *Pink*, which is only available this way:

```css
@import url("https://cdn.jsdelivr.net/gh/Paspke/jukefin@v1.1.0/theme/extras/accent-pink.css");
```

The other extras work the same way:

| File | What it does |
|---|---|
| [`follow-system.css`](theme/extras/follow-system.css) | Light or dark, whatever the device is set to |
| [`small-libraries.css`](theme/extras/small-libraries.css) | Libraries on the home page as small shortcuts instead of large covers |
| [`narrow-library.css`](theme/extras/narrow-library.css) | *Your Library* as a narrow strip in large windows too |
| [`plain-background.css`](theme/extras/plain-background.css) | No colour gradients |

`@import` lines always go to the very top, below the one of the theme.

### 2. Your own logo

```css
html:root:root {
  --juk-logo-mask: none;
  --juk-logo-paint: url("https://example.com/my-logo.svg");
  --juk-logo-ratio: 4;        /* width divided by height */
  --juk-logo-size: 28px;      /* height in the top bar */
  --juk-mark-mask: none;      /* the small symbol */
  --juk-mark-paint: url("https://example.com/my-symbol.svg");
}
```

With a logo in one colour, put the picture into `--juk-logo-mask` and leave `--juk-logo-paint` out. It is then white in dark mode and black in light mode.

### 3. Shape, size and motion

```css
html:root:root {
  --juk-r-card: 8px;          /* corner radius of posters and covers */
  --juk-r-panel: 8px;         /* of the large surfaces */
  --juk-r-button: 999px;      /* of buttons and chips */
  --juk-gap: 8px;             /* black gap between the surfaces */
  --juk-side: 24px;           /* space at the sides of a page */
  --juk-library: 280px;       /* width of the library list */
  --juk-hover-time: 0.7s;     /* soft hover effect of cards, in and out */
  --juk-time: 0.35s;          /* length of menus and windows */
  --juk-glow: 1;              /* strength of the colour gradients, 0 to 1 */
}
```

### 4. Your own library covers

Anime, manga and comics libraries are recognised by their name or folder. Every cover can be replaced (only in the version with covers):

```css
html:root {
  --juk-cover-movies: url("https://example.com/movies.jpg");
  --juk-cover-names: none;    /* optional: no library names on any cover */
}
```

Available: `movies`, `shows`, `anime`, `collections`, `live-tv`, `books`, `manga`, `comics`, `music`, `music-videos`, `playlists`.

### 5. Login background

Dashboard > Branding: turn on the splash screen and upload [`assets/branding/jukefin-login.png`](assets/branding/jukefin-login.png), or any other picture.

### 6. Favicon

CSS cannot change the favicon. Two ways, one is enough:

- **Plugin:** install [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector), add a script with the content of [`add-ons/jukefin-favicon.js`](add-ons/jukefin-favicon.js) and enable it. The icon then takes the active accent colour, and Jellyfin's own icon returns when another theme is active.
- **Docker:** mount the files as shown in [`docker-compose.example.yml`](assets/favicon/docker-compose.example.yml). This also changes the icon of the installed web app.

### 7. Themed select menus in Firefox

Chromium browsers show the select menus (audio, subtitles, settings) in the theme's look on their own. Firefox does not allow that in CSS. If you want it there too, add [`add-ons/jukefin-select-menu.js`](add-ons/jukefin-select-menu.js) with the JavaScript Injector plugin.

### 8. Collapsible library

Add [`add-ons/jukefin-library.js`](add-ons/jukefin-library.js) with the JavaScript Injector plugin. A button then appears next to *Your Library* (from 900 px window width) that folds the list into a narrow strip and opens it again. Your choice is remembered in the browser. Without Jukefin, on phones and on TVs the button does not show.

Want it to start narrow on large screens too? Load [`theme/extras/narrow-library.css`](theme/extras/narrow-library.css) as well.

## Compatibility

| | |
|---|---|
| **Jellyfin** | Tested with 12.0 and 12.4, in the new layout. Versions before 12 are not supported. |
| **Chrome, Edge, other Chromium browsers** | Everything. |
| **Firefox** | Everything. Select menus need the [script](#7-themed-select-menus-in-firefox). |
| **Safari** | Not tested. |
| **Apps** | Should work in apps that show the web client, not tested yet. Native apps like Swiftfin or Jellyfin for Android TV do not load CSS. |
| **Plugins** | 20 plugins are styled to match, see [below](#plugins). |
| **Admin dashboard** | Keeps Jellyfin's own look, including the settings pages of plugins. Jellyfin 12 does not load custom CSS there. |

### Plugins

Popular plugins that show something in the web client and run on Jellyfin 12:

| Plugin | Styled |
|---|---|
| [Intro Skipper](https://github.com/intro-skipper/intro-skipper) | Skip button, stays above the player controls |
| [Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) | Panel, header buttons, all pages, Seerr windows |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | Rows, labels, top ten |
| [Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) | The large picture on the home page |
| [Merge Versions](https://github.com/danieladov/jellyfin-plugin-mergeversions) | Version menu on the details page |
| [InPlayerEpisodePreview](https://github.com/Namo2/InPlayerEpisodePreview) | Episode list in the player |
| [SmartLists](https://github.com/jyourstone/jellyfin-smartlists-plugin) | The page for your own lists |
| [Jellyfin Security (2FA)](https://github.com/ZL154/JellyfinSecurity) | Login buttons, entry in the settings |
| [Lyrics](https://github.com/jellyfin/jellyfin-plugin-lrclib) | Lyrics page |
| [SSO](https://github.com/K0lin/jellyfin-plugin-sso) | Login button |
| [Editor's Choice](https://github.com/lachlandcp/jellyfin-editors-choice-plugin) | Banner on the home page |
| [Custom Tabs](https://github.com/IAmParadox27/jellyfin-plugin-custom-tabs) | Entries in the library list |
| [Plugin Pages](https://github.com/IAmParadox27/jellyfin-plugin-pages) | Entries in the user menu |
| [SeerrFin](https://github.com/varunaditya-plus/SeerrFin) | Tabs, cards, request windows |
| [Doomsday](https://github.com/tjklint/jellyfin-doomsday) | Header button, colours of the page |
| [AI Upscaler](https://github.com/Kuschel-code/JellyfinUpscalerPlugin) | Menu in the player |
| [Collection Sections](https://github.com/IAmParadox27/jellyfin-plugin-collection-sections) | Rows on the home page |
| [HoverTrailer](https://github.com/Fovty/HoverTrailer) | Trailer preview |
| [MDBList Ratings](https://github.com/Druidblack/Jellyfin.Plugin.MDBList_Ratings) | Ratings on the details page |
| [Achievement Badges](https://github.com/ZL154/AchievementBadges_for_Jellyfin) | Achievements page, friends, settings |

Also styled: [Theme Switcher](https://github.com/Paspke/jellyfin-theme-switcher) and [Recent Searches](https://github.com/Paspke/jellyfin-recent-searches), which shows your last searches on the search page.

Plugins without a page of their own, such as metadata providers, need no styling and simply work.

## Troubleshooting

1. **Nothing changed, or an old version shows up.** Reload with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd>. In apps, sign out and in again.
2. **The details page has no large picture, only colours.** Turn on Settings > Display > Backdrops. Every user sets this for themselves. Items without a backdrop do not show one.
3. **Something overlaps or looks broken.** Remove other custom CSS first. If it is still there, open an issue with a screenshot, your Jellyfin version and your browser.

## Contributing

The theme lives in [`theme/src`](theme/src), one file per area. `theme/jukefin.css`, `theme/jukefin-no-covers.css` and `theme/extras` are built from it, so please do not edit them directly.

```bash
python tools/build_theme.py
```

- **An accent of your own:** add a line to `ACCENTS` in [`tools/build_theme.py`](tools/build_theme.py) and build again. It appears in `theme/extras`.
- **Logo, icons and login background:** `pip install -r tools/requirements.txt`, `playwright install chromium`, then `python tools/build_assets.py`, in another accent with `python tools/build_assets.py blue`.

Found a bug or have an idea? Open an issue. Changes are listed in the [changelog](CHANGELOG.md).

## Credits

- Font: [Figtree](https://github.com/erikdkennedy/figtree) by Erik Kennedy, [SIL OFL 1.1](licenses/Figtree-OFL.txt)
- Icons: [Material Symbols](https://github.com/google/material-design-icons) by Google, [Apache 2.0](licenses/MaterialSymbols-Apache-2.0.txt)
- All films, series, albums and people in the screenshots are made up and were drawn for these previews.

The look is inspired by Spotify. Jukefin is an independent project, contains no logos, fonts or pictures of Spotify, and is not affiliated with Spotify or Jellyfin. Released under the [MIT License](LICENSE).
