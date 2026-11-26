# PyGDO Crypto

`GDT_SHA256` extends PyGDO's `GDT_Hash` with a 64-character hexadecimal
SHA-256 field. `digest_bytes` and `digest_stream` provide SHA-256, SHA-512,
SHA3-256 and SHA3-512 digests through the Python `cryptography` package, which
is available under the BSD-3-Clause or Apache-2.0 license.

These are general-purpose digests, **not password-hashing algorithms**. Use a
dedicated password-hashing scheme for passwords. The helpers do not provide
authentication or integrity against a party able to replace both data and hash.
