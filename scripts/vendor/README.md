# Vendored reference SHRINCS verifier (`shrincs_ref.py`)

`shrincs_ref.py` is a **verbatim, unmodified copy** of
`test/functional/test_framework/crypto/shrincs.py` from
[`shrincsnet/bitcoin-dev`](https://github.com/shrincsnet/bitcoin-dev) at commit
`b3f02cbb89d73cabfd69ca3e81c2c145d735eb79`.

Its header records that below the copyright notice it is copied unchanged from
`impl/shrincs.py` in `SHRINCS/shrincs-bip` at commit
`4a01ad55578d83931ffa4b29f6a8931691725a12` (SHRINCS draft BIP v0.2.0), where it is
licensed `CC0-1.0 OR MIT` (MIT notice retained in the file). We verified the body
below `# SHRINCS implementation` is byte-identical to upstream `impl/shrincs.py`
(74,789 bytes of body; SHA-256 of upstream `impl/shrincs.py` =
`37fd6d8a771bafaf73ab1baf4524ca7d17f482d6e8128be27427c14701e13020`).

- File SHA-256 (`shrincs_ref.py` as copied): `cee6316a5e5e1cfdc5349ef0c6a32ba7419b50f1764320e1adc58ef60f33914f`
- Size: 75,394 bytes
- Requirements: Python **3.11+**, standard library only (`hashlib`, `dataclasses`, `typing`).
- Use here: **verification only** (`shrincs_verify`), by `scripts/ch21_specimens.py`.
  It is demonstration/test code — slow, not constant-time, and never for production keys or signing.
