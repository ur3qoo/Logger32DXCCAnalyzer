from enum import StrEnum


class TokenType(StrEnum):
    FIELD = "FIELD"
    EOH = "EOH"
    EOR = "EOR"
    EOF = "EOF"
    ERROR = "ERROR"
