# Translucent custom theme

A fork of [CapnKitten's Translucense Discord theme](https://github.com/CapnKitten/Translucence) with small edits for myself.

My custom config (QuickCSS):

```css
:root {
  /* BACKGROUND */
  --app-bg: url(https://i.ibb.co/5h7854Wy/bgmVeyt.jpg);
  --app-radius: 10px;
  --main-content-opacity: 0.2;
  --sidebar-opacity: 0.4;

  /* ACCENT */
  --accent-hue: 156;
  --accent-saturation: 77.5%;
  --accent-lightness: 47.1%;
  --accent-opacity: 1;

  /* ALERT */
  --alert-opacity: 1;

  /* REPLIES */
  --reply-hue: 226;
  --reply-saturation: 77.4%;
  --reply-lightness: 61.8%;

  /* MESSAGES */
  --message-color: hsl(0,0%,0%,0.4);
  --message-color-hover: hsl(0,0%,0%,0.55);

  /* TEXTAREA */
  --textarea-alpha: 0.1;
  --textarea-alpha-focus: 0.15;

  /* CARDS */
  --card-color: hsl(0,0%,100%,0.1);
  --card-color-hover: hsl(0,0%,100%,0.15);
  --card-color-select: hsl(0,0%,100%,0.19);

  /* BUTTONS */
  --button-padding: 0 16px;

  /* SWITCHES */
  --switch-slider-color: hsla(218,4.6%,46.9%,0.85);
  --switch-knob-color: hsl(0,0%,13%);

  /* POPOUTS */
  --popout-color: hsl(0,0%,0%,0.55);
  --popout-blur: 8px;
  --popout-radius: var(--app-radius);
  --popout-shadow: 0 8px 10px 1px hsl(0,0%,0%,0.14),
                   0 3px 14px 2px hsl(0,0%,0%,0.12),
                   0 5px 5px -3px hsl(0,0%,0%,0.2);

  /* LIQUID GLASS: NEUTRALIZE NEW EFFECTS */
  --liquid-glass-saturation: 100%;
  --liquid-glass-color-subtle: transparent;
  --liquid-glass-shadow: none;
  --glass-reflex-dark: 0;
  --glass-reflex-light: 0;
}

@supports (color: color-mix(in lch, red, blue)) {
  .theme-dark {
    --channels-default: hsl(0,0%,62%);
    --channel-icon: hsl(0,0%,62%);
  }
}

/* RESTORE OLD BUTTON SPACING */

/* Older BetterDiscord buttons */
.bd-button,
.bd-button-large {
  padding-block: 0;
}

/* BetterDiscord link buttons */
.bd-button-link {
  --button-padding: 0 12px;
}

/* Restore the old tag-button vertical spacing */
:is([class^="tagsButton_"], [class*=" tagsButton_"]):is(
  [class^="tagsButtonWithCount_"],
  [class*=" tagsButtonWithCount_"]
) {
  --button-padding: 0 8px;
}

/* RESTORE OLD SELECT CONTROL SPACING */
.select_a16aea {
  padding-block: 6px;
  padding-inline: 12px 6px;
}

/* RESTORE OLD SELECT POPOUT SPACING */
.popout_a16aea {
  padding: 0 !important;
}

/* RESTORE TIGHTER SEARCH RESULTS PLACEMENT */
:is([class^="searchResultsWrap_"], [class*=" searchResultsWrap_"]) {
  margin: 0;
}
```

## Variables

#### App elements
 - `--app-bg` - The background image for the entire Discord app. Default: `url("https://i.ibb.co/WNrbr1Yz/Alpine-Amnesia.png")`
 - `--app-blur` - The strength of the blur for every element that has one. Default: `6px`
 - `--app-margin` - The margin surrounding the content area. Default: `24px`
 - `--app-radius` - The border radius of the app and every element that has a border radius. Default: `18px`
 - `--sidebar-color` - The background color of the sidebars. Default: `hsl(0,0%,0%, 0.34)`
 - `--main-content-color` - The background color of the main content areas. Default: `hsl(0,0%,0%, 0.27)`

#### Accent color
 - `--accent-hue` - The hue value for the accent color of the theme. Default: `260`
 - `--accent-saturation` - The saturation value for the accent color of the theme. Default: `83%`
 - `--accent-lightness` - The lightness value for the accent color of the theme. Default: `72%`
 - `--accent-opacity` - The opacity of everything, excluding text, that uses the accent color. Default: `0.8`
 - `--accent-text-color` - The text color for buttons and other various elements with the accent background color. Default: `hsl(0,0%,0%)`

#### Messages
 - `--message-color` - The background color for messages. Default: `hsl(0,0%,0%,0.19)`
 - `--message-color-hover` - The background color for hovering over messages. Default: `hsl(0,0%,0%,0.28)`
 - `--message-radius` - The border radius for messages. Default: `18px`
 - `--message-padding-top` - The top and bottom padding for messages. Default: `8px`
 - `--message-padding-side` - The left and right padding for messages. Default: `8px`
 - `--mention-hue` - The hue value for the message mention color. Default: `260`
 - `--mention-saturation` - The saturation value for the message mention color. Default: `83%`
 - `--mention-lightness` - The lightness value for the message mention color. Default: `72%`
 - `--mention-opacity` - The opacity of the message mention color. Default: `1`
 - `--reply-hue` - The hue value for the reply message color. Default: `328`
 - `--reply-saturation` - The saturation value for the reply message color. Default: `79%`
 - `--reply-lightness` - The lightness value for the reply message color. Default: `64%`
 - `--reply-opacity` - The opacity of the reply message color. Default: `1`

#### Textareas and inputs
 - `--textarea-color` - The background color for any textareas and inputs. Default: `0,0,0`
 - `--textarea-alpha` - The opacity for any textareas and inputs. Default: `0.15`
 - `--textarea-text-color` - The text color for textareas and inputs. Default: `#fff`
 - `--textarea-radius` - The border radius for textareas (not inputs). Default: `22px`
 - `--input-height` - The height for inputs. Default: `36px`
 - `--input-radius` - The border radius for inputs (not textareas). Default: `18px`

#### Cards
 - `--card-color` - The background color for cards. Default: `hsl(0,0%,100%,0.14)`
 - `--card-color-hover` - The background color for hovering over cards (if there is a hover animation). Default: `hsl(0,0%,100%,0.18)`
 - `--card-color-select` - The background color for selected/active cards. Default: `hsl(0,0%,100%,0.21)`
 - `--card-radius` - The border radius for cards. Default: `18px`

#### Buttons
 - `--button-height` - The height for buttons. Default: `32px`
 - `--button-padding` - The padding for buttons. Default: `0 16px`
 - `--button-color` - The background color for most buttons. Default: `#d73d3d`
 - `--button-action-color` - The background color for hovering and clicking on buttons (has a lowered opacity). Default: `#000`
 - `--button-text-color` - The text color for any buttons that use `--button-color`. Default: `#000`
 - `--button-radius` - The border radius for buttons. Default: `8px`

#### Popouts and modals
 - `--popout-color` - The background color for modals/popouts. Default: `hsl(0,0%,0%,0.46)`
 - `--popout-blur` - The blur strength for modals/popouts. Default: `6px`
 - `--popout-header-shadow`- The shadow for headers in modals/popouts. Default: `0px 3px 9px 0px hsl(0,0%,0%,0.25)`
 - `--popout-radius` - The border radius for modals/popouts. Default: `18px`
 - `--popout-shadow` - The shadow for modals/popouts. Default: `0 20px 40px hsl(0,0%,0%,0.44)`
 - `--popout-shadow-border` The border for modals/popouts. Default: `inset 0 1px 1px hsl(0,100%,100%,0.35), inset 0 -1px 2px hsl(0,0%,0%,0.25), inset 0 0 0 1px hsl(0,100%,100%,0.04)`

#### Liquid glass elements
 - `--light-angle` - The angle of which the liquid glass effect is applied. Default: `40deg`
 
[paypal-logo]: https://img.shields.io/static/v1?label=PayPal&message=Donate&style=flat&logo=paypal&color=blue
[paypal-url]: https://paypal.me/capnkitten

[github-logo]: https://img.shields.io/static/v1?label=GitHub&message=Sponsor&style=flat&logo=github&color=black
[github-url]: https://github.com/sponsors/CapnKitten

[discord-logo]: https://img.shields.io/static/v1?label=Discord&message=Server&style=flat&logo=discord&color=blue
[discord-url]: https://discord.gg/jzJkA6Z

## Maintenance: Discord class hash changes
Discord periodically re-hashes its CSS class names, which silently breaks selectors in `src/_classes.scss`.
`tools/migrate_classes.py` regenerates that file from `tools/classes.legacy.scss`, converting hashed classes
to hash-independent `[class^='stem_']` selectors. Run it, then rebuild:
```
python3 tools/migrate_classes.py [--new-classes dump.json]
sass --no-source-map main.scss css/source.css
```
`dump.json` (optional) is produced in Discord devtools with:
```js
copy(JSON.stringify([...new Set([...document.styleSheets].flatMap(s=>{try{return [...s.cssRules].map(r=>r.cssText)}catch{return[]}}).join(' ').match(/\.[A-Za-z][\w\/\\-]*_[A-Za-z0-9-]{6}(?![\w-])/g)).values()].map(c=>c.slice(1).replace(/\\/g,''))))
```
Manual per-variable fixes go in `tools/overrides.json`.
