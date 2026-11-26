from gdo.core.GDT_Hash import GDT_Hash


class GDT_SHA256(GDT_Hash):
    """A SHA-256 digest, represented as 64 hexadecimal characters."""

    def __init__(self, name: str):
        super().__init__(name)
        self.type('sha256')
        self.minlen(64).maxlen(64).pattern(r'\A[0-9a-fA-F]{64}\Z')
