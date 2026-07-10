"""
core/exceptions.py

Exception hierarchy for Logger32 DXCC Analyzer.

All project-specific exceptions derive from AdifError.

Author:
    Logger32 DXCC Analyzer

License:
    MIT
"""

from __future__ import annotations


class AdifError(Exception):
    """
    Base exception for all ADIF-related errors.
    """

    pass


# ----------------------------------------------------------------------


class ScannerError(AdifError):
    """
    Raised by Scanner.
    """

    pass


# ----------------------------------------------------------------------


class CharacterStreamError(AdifError):
    """
    Raised by CharacterStream.
    """

    pass


# ----------------------------------------------------------------------


class TokenizerError(AdifError):
    """
    Raised by Tokenizer.
    """

    pass


# ----------------------------------------------------------------------


class ParserError(AdifError):
    """
    Raised by Parser.
    """

    pass


# ----------------------------------------------------------------------


class AdifFormatError(AdifError):
    """
    Raised when the ADIF document is syntactically invalid.
    """

    pass


# ----------------------------------------------------------------------


class ValidationError(AdifError):
    """
    Raised when an ADIF field contains an invalid value.
    """

    pass


# ----------------------------------------------------------------------


class DXCCError(AdifError):
    """
    Raised by DXCC analyzer.
    """

    pass
