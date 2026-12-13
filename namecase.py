"""Convert identifiers between naming conventions."""
import re

_WORD = re.compile(r"[A-Z]+(?=[A-Z][a-z]|\d|\b|_)|[A-Z]?[a-z]+|[A-Z]+|\d+")


def _words(name: str) -> list[str]:
    """Split a name into lowercase words.

    >>> _words("HTTPServer_error-code 42")
    ['http', 'server', 'error', 'code', '42']
    """
    return [w.lower() for w in _WORD.findall(name)]


def to_snake_case(name: str) -> str:
    """Convert a name to snake_case.

    >>> to_snake_case("helloWorld")
    'hello_world'
    >>> to_snake_case("XMLHttp-Request id")
    'xml_http_request_id'
    >>> to_snake_case("")
    ''
    """
    return "_".join(_words(name))
