"""A dependency-free example used in the Codex workflow guide."""

def parse_port(raw: str) -> int:
    if not isinstance(raw, str):
        raise ValueError("port must be a string")
    value = raw.strip()
    if not value or not value.isascii() or not value.isdecimal():
        raise ValueError("port must contain decimal ASCII digits")
    try:
        port = int(value)
    except ValueError:
        raise ValueError("port is outside the valid range") from None
    if not 1 <= port <= 65535:
        raise ValueError("port is outside the valid range")
    return port
