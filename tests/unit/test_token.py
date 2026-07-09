from models.token import Token, TokenType

token = Token(
    TokenType.FIELD,
    "CALL",
    "UR9QQ",
    5
)

print(token)

print(token.is_field)
