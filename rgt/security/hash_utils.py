from bcrypt import hashpw, checkpw, gensalt


def hash(plain: str, rounds: int = 12) -> str:
    return hashpw(plain.encode(), gensalt(rounds=rounds)).decode()


def verify(plain: str, hashed: str) -> bool:
    return checkpw(plain.encode(), hashed.encode())
