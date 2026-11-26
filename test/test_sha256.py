import hashlib
import unittest
from unittest.mock import patch

from gdo.base.Render import Mode
from gdo.crypto.GDT_SHA256 import GDT_SHA256


class SHA256Test(unittest.TestCase):
    def test_hash_and_valid_digest(self):
        field = GDT_SHA256('digest')
        digest = hashlib.sha256(b'hello').hexdigest()
        self.assertEqual(digest, field.hash('hello'))
        self.assertTrue(field.validate(digest))
        with patch('gdo.core.GDT_String.Application.get_mode', return_value=Mode.render_txt), \
                patch.object(field, 'error', return_value=False):
            self.assertFalse(field.validate('f' * 63))
            self.assertFalse(field.validate('g' * 64))
