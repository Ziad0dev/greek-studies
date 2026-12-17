#!/usr/bin/env python3
r"""Zero-dependency TLG Beta Code <-> Unicode Polytonic Greek (NFC) converter.

Standard Beta Code diacritics (placed after the vowel, or after * for uppercase):
  )  smooth breathing (᾿)     (  rough breathing (῾)
  /  acute (´)                \  grave (`)
  =  circumflex (ˆ)           |  iota subscript (ͅ)
  +  diaeresis (¨)            *  next letter uppercase
"""

from __future__ import annotations

import re
import unicodedata

LOWER_MAP: dict[str, str] = {
    "a": "α", "b": "β", "g": "γ", "d": "δ", "e": "ε", "z": "ζ",
    "h": "η", "q": "θ", "i": "ι", "k": "κ", "l": "λ", "m": "μ",
    "n": "ν", "c": "ξ", "o": "ο", "p": "π", "r": "ρ", "s": "σ",
    "t": "τ", "u": "υ", "f": "φ", "x": "χ", "y": "ψ", "w": "ω",
    "v": "ϝ",
}

DIACRITIC_MAP: dict[str, str] = {
    ")": "\u0313",  # combining comma above (smooth)
    "(": "\u0314",  # combining reversed comma above (rough)
    "/": "\u0301",  # combining acute
    "\\": "\u0300",  # combining grave
    "=": "\u0342",  # combining Greek perispomeni (circumflex)
    "+": "\u0308",  # combining diaeresis
    "|": "\u0345",  # combining Greek ypogegrammeni (iota subscript)
}

DIACRITIC_ORDER: dict[str, int] = {
    "\u0313": 1,  # smooth breathing
    "\u0314": 1,  # rough breathing
    "\u0308": 1,  # diaeresis
    "\u0301": 2,  # acute
    "\u0300": 2,  # grave
    "\u0342": 2,  # circumflex
    "\u0345": 3,  # iota subscript
}

GREEK_RE = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")


def sort_diacritics(diac: list[str]) -> str:
    return "".join(sorted(diac, key=lambda ch: DIACRITIC_ORDER.get(ch, 9)))


def has_greek(text: str) -> bool:
    return bool(GREEK_RE.search(text))


def beta_to_unicode(text: str) -> str:
    """Convert TLG Beta Code to NFC Unicode Polytonic Greek."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "*":
            # Uppercase: collect diacritics before or after letter (e.g. *)/a or *a)/)
            i += 1
            pre_diac: list[str] = []
            while i < n and text[i] in DIACRITIC_MAP:
                pre_diac.append(DIACRITIC_MAP[text[i]])
                i += 1
            if i < n and text[i].lower() in LOWER_MAP:
                base = LOWER_MAP[text[i].lower()].upper()
                i += 1
                post_diac: list[str] = []
                while i < n and text[i] in DIACRITIC_MAP:
                    post_diac.append(DIACRITIC_MAP[text[i]])
                    i += 1
                out.append(base + sort_diacritics(pre_diac + post_diac))
            else:
                out.append("*")
            continue

        low = ch.lower()
        if low in LOWER_MAP:
            base = LOWER_MAP[low]
            i += 1
            diac: list[str] = []
            while i < n and text[i] in DIACRITIC_MAP:
                diac.append(DIACRITIC_MAP[text[i]])
                i += 1
            # Final sigma rule: s at end of word becomes ς
            if base == "σ":
                nxt = text[i] if i < n else ""
                if not nxt or not (nxt.lower() in LOWER_MAP or nxt in DIACRITIC_MAP):
                    base = "ς"
            out.append(base + sort_diacritics(diac))
            continue

        out.append(ch)
        i += 1

    return unicodedata.normalize("NFC", "".join(out))
