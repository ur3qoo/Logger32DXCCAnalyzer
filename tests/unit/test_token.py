from models.token import Token
from core.token_type import TokenType

token = Token(TokenType.FIELD, "CALL", "UR9QQ", 5)

print(token)

print(token.is_field)
