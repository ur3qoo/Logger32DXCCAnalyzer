from enum import StrEnum


class TokenizerState(StrEnum):
    NORMAL = "NORMAL"
    HEADER = "HEADER"
    RECORD = "RECORD"
    EOF = "EOF"
