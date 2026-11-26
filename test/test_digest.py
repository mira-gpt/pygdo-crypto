import hashlib
import io
import unittest

from gdo.crypto.digest import ALGORITHMS, digest_bytes, digest_stream


class DigestTest(unittest.TestCase):
    def test_supported_algorithms_and_chunked_streams(self):
        data = b'hello world'
        for name in ALGORITHMS:
            with self.subTest(name=name):
                expected = hashlib.new(name, data).hexdigest()
                self.assertEqual(expected, digest_bytes(data, name))
                self.assertEqual(expected, digest_stream(io.BytesIO(data), name, 3))

    def test_rejects_invalid_algorithm_and_chunk_size(self):
        with self.assertRaises(ValueError):
            digest_bytes(b'data', 'md5')
        with self.assertRaises(ValueError):
            digest_stream(io.BytesIO(b'data'), chunk_size=0)
