from enum import Enum


class Language(Enum):
    """Programming languages supported by Petlja."""

    C = ".c"
    CSHARP = ".cs"
    CPP = ".cpp"
    JAVA = ".java"
    OCTAVE = ".m"
    PASCAL = ".pas"
    PYTHON = ".py"


_LANGUAGE_IDS = {
    Language.C: 10,
    Language.CSHARP: 1,
    Language.CPP: 11,
    Language.JAVA: 3,
    Language.OCTAVE: 7,
    Language.PASCAL: 4,
    Language.PYTHON: 9,
}
