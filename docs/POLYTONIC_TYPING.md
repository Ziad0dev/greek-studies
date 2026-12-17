# Typing Polytonic Ancient Greek (Neovim, Wayland/XKB & Beta Code)

To get the most out of the `.grc` exercises and prose composition, you want zero-friction polytonic Greek input. You have three clean options:

---

## Option 1: TLG Beta Code (Zero Setup — Works Out of the Box!)

Both `./greek` and `./lexicon` natively understand **standard TLG Beta Code** whenever you type ASCII in a Greek slot. You can mix Unicode and Beta Code freely, or convert on the fly with `./greek beta`:

```fish
./greek beta "a)/nqrwpos tima=| ei(=nai"
# -> ἄνθρωπος τιμᾷ εἷναι
```

### Beta Code Cheat Sheet
| Letter | Beta | Letter | Beta | Diacritic | Beta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `α β γ δ ε ζ` | `a b g d e z` | `ν ξ ο π ρ σ/ς` | `n c o p r s` | Smooth `᾿` | `)` |
| `η θ ι κ λ μ` | `h q i k l m` | `τ υ φ χ ψ ω` | `t u f x y w` | Rough `῾` | `(` |
| Acute `´` | `/` | Grave `` ` `` | `\` | Circumflex `ˆ` | `=` |
| Iota sub `ͅ` | `\|` | Diaeresis `¨` | `+` | Uppercase | `*` before letter |

*Note*: Place diacritics **immediately after the vowel** (`a)/nqrwpos`, `dw=ron`, `tima=|`). Final `s` automatically becomes `ς`.

---

## Option 2: Native Wayland / XKB Polytonic Layout (`gr(polytonic)`)

On Linux (Hyprland / Sway / GNOME / KDE), enable the built-in `gr` layout with variant `polytonic` alongside `us`:
- **Hyprland**: `kb_layout = us,gr`, `kb_variant = ,polytonic`, `kb_options = grp:alt_shift_toggle`
- **Sway**: `xkb_layout us,gr`, `xkb_variant ,polytonic`, `xkb_options grp:alt_shift_toggle`

Key dead-keys on `gr(polytonic)`:
- `;` + vowel → acute (`ά`)
- `:` (`Shift+;`) + vowel → diaeresis (`ϊ`)
- `[` + vowel → circumflex (`ᾶ`)
- `'` + vowel → smooth breathing (`ἀ`)
- `"` (`Shift+'`) + vowel → rough breathing (`ἁ`)
- `/` + vowel → acute + smooth (`ἄ`); `?` + vowel → acute + rough (`ἅ`)
- `{` / `}` → iota subscript combinations

---

## Option 3: Neovim Built-In Greek Keymap (Insert-Mode Only)

Neovim lets you type Greek in **Insert mode** while keeping all Normal-mode Vim motions (`hjkl`, `dd`, `:w`) in English:
```vim
:set keymap=greek_utf-8
```
Toggle between English and Greek in Insert mode anytime with **`Ctrl-^`** (`<C-^>`).
