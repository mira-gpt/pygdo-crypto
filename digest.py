"""General-purpose digests. Do not use these to hash passwords."""

from cryptography.hazmat.primitives import hashes

ALGORITHMS = {
    'sha256': hashes.SHA256,
    'sha512': hashes.SHA512,
    'sha3_256': hashes.SHA3_256,
    'sha3_512': hashes.SHA3_512,
}


def digest_stream(stream, algorithm='sha256', chunk_size=1024 * 1024):
    """Return the hexadecimal digest of an already-open binary stream."""
    if algorithm not in ALGORITHMS:
        raise ValueError(f'Unsupported digest algorithm: {algorithm}')
    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool) or chunk_size <= 0:
        raise ValueError('chunk_size must be a positive integer')
    context = hashes.Hash(ALGORITHMS[algorithm]())
    while chunk := stream.read(chunk_size):
        context.update(chunk)
    return context.finalize().hex()


def digest_bytes(data, algorithm='sha256'):
    """Return the hexadecimal digest of bytes."""
    import io
    return digest_stream(io.BytesIO(data), algorithm)
