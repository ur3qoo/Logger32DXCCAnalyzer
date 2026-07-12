from core.token_type import TokenType
from models.token import Token

token = Token(TokenType.FIELD, "CALL", "UR9QQ", 5)

print(token)

print(token.is_field)
