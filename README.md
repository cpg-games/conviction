# Conviction

A turn-based card roguelite about people who stand up, one after another. Every run is a new person. When one falls, they leave a card behind, and somebody else picks up the sword.

**Play:** https://cpg-games.github.io/conviction/ or open `index.html` in a desktop browser. PC only, mouse and keyboard. No install, no server, no dependencies.

## How it plays
- **Walk** through a city, a lake, an iron district and a frozen forest. After the prologue nothing is locked: go anywhere, in any order.
- **Fight with cards.** You get 3 conviction a turn. The foe's next two actions always show, and the game tells you what a turn will do before you commit.
- **Three classes:** Assassin, Wizard and Warrior. Stack a state, then cash it in: let poison grow, then Rupture it all at once.
- **Hunt.** Reeds, ash and deep snow hide fights that drop armor for five slots, cards, potions and practice.
- **Break the loudspeakers.** The Voice changes what people say near them. Each one you break weakens it for everyone who comes after.
- **Three captains** feed the Voice. Free them, then go and see it.

## Controls
| Key | Does |
|---|---|
| WASD or arrows, or click | Walk (Shift to run) |
| E | Talk, open, use |
| 1 to 9, or click a card | Play it, or pick an answer |
| Enter | End turn, go on |
| M G H C R | Map, Gear, Hunt, Cards, Rules |

The game saves by itself in your browser.

## Project layout
| Path | What it is |
|---|---|
| `index.html` | The built game, one self-contained file (what you host) |
| `build.py` | Rebuilds `index.html` from `src/` |
| `src/tpl.html`, `src/fonts.css` | Page shell, all CSS, embedded fonts |
| `src/engine.js` | Cards, foes and fight rules |
| `src/ui.js` | Fight screen, menus, saving |
| `src/land.js` | The world: walking, talking, drawing |
| `src/talk.js`, `src/lines.js` | What people say |
| `src/music.js`, `src/fx.js` | Music and sound, made in code |
| `src/painted.js`, `src/flatart.js` | The pictures, embedded |
| `art/` | Python scripts that draw the pictures (they write to `/tmp`; `art/pack.py` embeds the results). Kept for reference: you don't need them to build |

Edit files in `src/`, then run `python3 build.py`.

## Host it
- **GitHub Pages:** Settings → Pages → deploy from branch `main`, folder `/ (root)`.
- **itch.io:** zip `index.html` alone and upload it as an HTML game played in the browser.

## Credits and notes
Design and direction by Carlos. Built with AI assistance: code, art, music and text were generated with Claude under his direction.

Fonts: Grenze, Grenze Gotisch and Anton, under the SIL Open Font License (see `licenses/`).

*Conviction is a work of satire. The city, its government and everyone in it are fictional.*

© 2026 Carlos. All rights reserved. The fonts keep their own license.
