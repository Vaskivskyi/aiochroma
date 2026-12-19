"""ChromaLights constants module."""

from __future__ import annotations

import json
import re

from aiochroma.dataclass import CLColor, CLKey

CREDENTIALS = json.dumps(
    {
        "title": "AIOChroma",
        "description": (
            "Async Python library for remote control of Razer Chroma"
        ),
        "author": {
            "name": "Yevhenii Vaskivskyi",
            "contact": "https://github.com/Vaskivskyi/aiochroma",
        },
        "device_supported": [
            "keyboard",
            "mouse",
            "headset",
            "mousepad",
            "keypad",
            "chromalink",
        ],
        "category": "application",
    },
    separators=(",", ":"),
)

DEFAULT_SLEEP = 0.5
DEFAULT_SPACING = 0.5
BRIGHTNESS_MAX = 255
DEFAULT_BRIGHTNESS = 255
DEFAULT_COLOR = CLColor(255, 255, 0)

HEADERS = {
    "Host": "localhost",
    "content-type": "application/json",
}

### CHROMA PARAMETERS -->

KEY_HEADSET = "headset"
KEY_KEYBOARD = "keyboard"
KEY_KEYPAD = "keypad"
KEY_LINK = "chromalink"
KEY_MOUSE = "mouse"
KEY_MOUSEPAD = "mousepad"

CHROMA_TARGETS = [
    KEY_HEADSET,
    KEY_KEYBOARD,
    KEY_KEYPAD,
    KEY_LINK,
    KEY_MOUSE,
    KEY_MOUSEPAD,
]

EFFECT_CUSTOM = "CHROMA_CUSTOM"
EFFECT_NONE = "CHROMA_NONE"
EFFECT_STATIC = "CHROMA_STATIC"

CHROMA_EFFECT = "effect"
CHROMA_PARAM = "param"

CHROMA_KEYBOARD_HEIGHT = 6
CHROMA_KEYBOARD_WIDTH = 22

### <-- CHROMA PARAMETERS

### CHROMA EFFECTS -->

# Keyboard sequence
KEYBOARD_SEQUENCE: dict[str, str] = {
    "arrow_left": "lkjhgf6tv ",
    "arrow_right": "sdfghj6yn ",
}
KEYBOARD_SEQUENCE_LOAD = "{Num8}{Num9}{Num6}{Num3}{Num2}{Num1}{Num4}{Num7}"
KEYBOARD_SEQUENCE_LOAD_CCW = "{Num8}{Num7}{Num4}{Num1}{Num2}{Num3}{Num6}{Num9}"
KEYBOARD_SEQUENCE_LOAD_LARGE = (
    "{NumLock}{Num/}{Num*}{Num-}{Num+}{NumEnter}{Num.}{Num0}{Num1}{Num4}{Num7}"
)
KEYBOARD_SEQUENCE_LOAD_ALPHA = "1234567890-=]'/.,mnbvcxzaq"
KEYBOARD_SEQUENCE_LOAD_ALPHA_CCW = "1qazxcvbnm,./']=-098765432"

### <-- CHROMA EFFECTS

KEYREG = re.compile(r"\{[A-Za-z0-9./*\-\+]+\}")

DEFAULT_PORT = 54235

URL = "http://{}:{}/{}"
URL_MAIN = "razer/chromasdk"

### KEY POSITIONS -->

KEY_CODES = {
    "Esc": CLKey(0, 1),
    "F1": CLKey(0, 3),
    "F2": CLKey(0, 4),
    "F3": CLKey(0, 5),
    "F4": CLKey(0, 6),
    "F5": CLKey(0, 7),
    "F6": CLKey(0, 8),
    "F7": CLKey(0, 9),
    "F8": CLKey(0, 10),
    "F9": CLKey(0, 11),
    "F10": CLKey(0, 12),
    "F11": CLKey(0, 13),
    "F12": CLKey(0, 14),
    "PrtSc": CLKey(0, 15),
    "ScrLk": CLKey(0, 16),
    "Pause": CLKey(0, 17),
    "Multi": CLKey(0, 18),
    "Volume": CLKey(0, 21),
    "`": CLKey(1, 1),
    "1": CLKey(1, 2),
    "2": CLKey(1, 3),
    "3": CLKey(1, 4),
    "4": CLKey(1, 5),
    "5": CLKey(1, 6),
    "6": CLKey(1, 7),
    "7": CLKey(1, 8),
    "8": CLKey(1, 9),
    "9": CLKey(1, 10),
    "0": CLKey(1, 11),
    "-": CLKey(1, 12),
    "=": CLKey(1, 13),
    "Backspace": CLKey(1, 14),
    "Ins": CLKey(1, 15),
    "Home": CLKey(1, 16),
    "PgUp": CLKey(1, 17),
    "NumLock": CLKey(1, 18),
    "Num/": CLKey(1, 19),
    "Num*": CLKey(1, 20),
    "Num-": CLKey(1, 21),
    "Tab": CLKey(2, 1),
    "q": CLKey(2, 2),
    "w": CLKey(2, 3),
    "e": CLKey(2, 4),
    "r": CLKey(2, 5),
    "t": CLKey(2, 6),
    "y": CLKey(2, 7),
    "u": CLKey(2, 8),
    "i": CLKey(2, 9),
    "o": CLKey(2, 10),
    "p": CLKey(2, 11),
    "[": CLKey(2, 12),
    "]": CLKey(2, 13),
    "\\": CLKey(2, 14),
    "Del": CLKey(2, 15),
    "End": CLKey(2, 16),
    "PgDn": CLKey(2, 17),
    "Num7": CLKey(2, 18),
    "Num8": CLKey(2, 19),
    "Num9": CLKey(2, 20),
    "Num+": CLKey(2, 21),
    "CapsLock": CLKey(3, 1),
    "a": CLKey(3, 2),
    "s": CLKey(3, 3),
    "d": CLKey(3, 4),
    "f": CLKey(3, 5),
    "g": CLKey(3, 6),
    "h": CLKey(3, 7),
    "j": CLKey(3, 8),
    "k": CLKey(3, 9),
    "l": CLKey(3, 10),
    ";": CLKey(3, 11),
    "'": CLKey(3, 12),
    "Enter": CLKey(3, 14),
    "Num4": CLKey(3, 18),
    "Num5": CLKey(3, 19),
    "Num6": CLKey(3, 20),
    "Shift": CLKey(4, 1),
    "z": CLKey(4, 3),
    "x": CLKey(4, 4),
    "c": CLKey(4, 5),
    "v": CLKey(4, 6),
    "b": CLKey(4, 7),
    "n": CLKey(4, 8),
    "m": CLKey(4, 9),
    ",": CLKey(4, 10),
    ".": CLKey(4, 11),
    "/": CLKey(4, 12),
    "RShift": CLKey(4, 14),
    "Up": CLKey(4, 16),
    "Num1": CLKey(4, 18),
    "Num2": CLKey(4, 19),
    "Num3": CLKey(4, 20),
    "NumEnter": CLKey(4, 21),
    "Ctrl": CLKey(5, 1),
    "Win": CLKey(5, 2),
    "Alt": CLKey(5, 3),
    "Space": CLKey(5, 7),
    "RAlt": CLKey(5, 11),
    "Fn": CLKey(5, 12),
    "Menu": CLKey(5, 13),
    "RCtrl": CLKey(5, 14),
    "Left": CLKey(5, 15),
    "Down": CLKey(5, 16),
    "Right": CLKey(5, 17),
    "Num0": CLKey(5, 19),
    "Num.": CLKey(5, 20),
}

### <-- KEY POSITIONS

### LAYOUTS -->

LAYOUT: dict[str, dict[str, list[str]]] = {}

LAYOUT["EN_US"] = {
    "Esc": ["Esc"],
    "F1": ["F1"],
    "F2": ["F2"],
    "F3": ["F3"],
    "F4": ["F4"],
    "F5": ["F5"],
    "F6": ["F6"],
    "F7": ["F7"],
    "F8": ["F8"],
    "F9": ["F9"],
    "F10": ["F10"],
    "F11": ["F11"],
    "F12": ["F12"],
    "PrtSc": ["PrtSc"],
    "ScrLk": ["ScrLk"],
    "Pause": ["Pause"],
    "Multi": ["Multi"],
    "Volume": ["Volume"],
    "`": ["`"],
    "~": ["Shift", "`"],
    "1": ["1"],
    "!": ["Shift", "1"],
    "2": ["2"],
    "@": ["Shift", "2"],
    "3": ["3"],
    "#": ["Shift", "3"],
    "4": ["4"],
    "$": ["Shift", "4"],
    "5": ["5"],
    "%": ["Shift", "5"],
    "6": ["6"],
    "^": ["Shift", "6"],
    "7": ["7"],
    "&": ["Shift", "7"],
    "8": ["8"],
    "*": ["Shift", "8"],
    "9": ["9"],
    "(": ["Shift", "9"],
    "0": ["0"],
    ")": ["Shift", "0"],
    "-": ["-"],
    "_": ["Shift", "-"],
    "=": ["="],
    "+": ["Shift", "="],
    "Backspace": ["Backspace"],
    "Ins": ["Ins"],
    "Home": ["Home"],
    "PgUp": ["PgUp"],
    "NumLock": ["NumLock"],
    "Num/": ["Num/"],
    "Num*": ["Num*"],
    "Num-": ["Num-"],
    "Tab": ["Tab"],
    "q": ["q"],
    "Q": ["Shift", "q"],
    "w": ["w"],
    "W": ["Shift", "w"],
    "e": ["e"],
    "E": ["Shift", "e"],
    "r": ["r"],
    "R": ["Shift", "r"],
    "t": ["t"],
    "T": ["Shift", "t"],
    "y": ["y"],
    "Y": ["Shift", "y"],
    "u": ["u"],
    "U": ["Shift", "u"],
    "i": ["i"],
    "I": ["Shift", "i"],
    "o": ["o"],
    "O": ["Shift", "o"],
    "p": ["p"],
    "P": ["Shift", "p"],
    "[": ["["],
    "{": ["Shift", "["],
    "]": ["]"],
    "}": ["Shift", "]"],
    "\\": ["\\"],
    "|": ["Shift", "\\"],
    "Del": ["Del"],
    "End": ["End"],
    "PgDn": ["PgDn"],
    "Num7": ["Num7"],
    "Num8": ["Num8"],
    "Num9": ["Num9"],
    "Num+": ["Num+"],
    "CapsLock": ["CapsLock"],
    "a": ["a"],
    "A": ["Shift", "a"],
    "s": ["s"],
    "S": ["Shift", "s"],
    "d": ["d"],
    "D": ["Shift", "d"],
    "f": ["f"],
    "F": ["Shift", "f"],
    "g": ["g"],
    "G": ["Shift", "g"],
    "h": ["h"],
    "H": ["Shift", "h"],
    "j": ["j"],
    "J": ["Shift", "j"],
    "k": ["k"],
    "K": ["Shift", "k"],
    "l": ["l"],
    "L": ["Shift", "l"],
    ";": [";"],
    ":": ["Shift", ";"],
    "'": ["'"],
    '"': ["Shift", "'"],
    "Enter": ["Enter"],
    "Num4": ["Num4"],
    "Num5": ["Num5"],
    "Num6": ["Num6"],
    "Shift": ["Shift"],
    "z": ["z"],
    "Z": ["Shift", "z"],
    "x": ["x"],
    "X": ["Shift", "x"],
    "c": ["c"],
    "C": ["Shift", "c"],
    "v": ["v"],
    "V": ["Shift", "v"],
    "b": ["b"],
    "B": ["Shift", "b"],
    "n": ["n"],
    "N": ["Shift", "n"],
    "m": ["m"],
    "M": ["Shift", "m"],
    ",": [","],
    "<": ["Shift", ","],
    ".": ["."],
    ">": ["Shift", "."],
    "/": ["/"],
    "?": ["Shift", "/"],
    "RShift": ["RShift"],
    "Up": ["Up"],
    "Num1": ["Num1"],
    "Num2": ["Num2"],
    "Num3": ["Num3"],
    "NumEnter": ["NumEnter"],
    "Ctrl": ["Ctrl"],
    "Win": ["Win"],
    "Alt": ["Alt"],
    "Space": ["Space"],
    " ": ["Space"],
    "RAlt": ["RAlt"],
    "Fn": ["Fn"],
    "Menu": ["Menu"],
    "RCtrl": ["RCtrl"],
    "Left": ["Left"],
    "Down": ["Down"],
    "Right": ["Right"],
    "Num0": ["Num0"],
    "Num.": ["Num."],
}

### <-- LAYOUTS
