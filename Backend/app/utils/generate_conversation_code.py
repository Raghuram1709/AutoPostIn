import secrets
import string


CODE_LENGTH = 8

CODE_ALPHABET = (
    string.ascii_letters +
    string.digits
)


def generate_conversation_code(
    length: int = CODE_LENGTH,
) -> str:
    return "".join(
        secrets.choice(CODE_ALPHABET)
        for _ in range(length)
    )