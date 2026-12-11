# Security Audit Exceptions

Snapshot date: 2026-12-11

The CI dependency audit intentionally keeps `pip-audit --strict` enabled. The
workflow carries explicit temporary ignores for the advisory IDs below. All
listed IDs were reproduced against the locked versions with pip-audit 2.10.0
using its PyPI advisory service.

## Current Exceptions

- `cryptography 48.0.1`
  - `PYSEC-2026-3552`
  - `PYSEC-2026-3553`
  - `PYSEC-2026-3554`

## Reason

The reviewed dependency inventory requires publisher wheels for CPython 3.11
and 3.12 on glibc 2.27+ Linux x86_64, macOS 11+ arm64 and x86_64, and Windows
amd64.

Cryptography 49.0.0 fixes PYSEC-2026-3553 and PYSEC-2026-3554.
PYSEC-2026-3552 requires 50.0.0. The publisher stopped supporting macOS
x86_64 in 49.0.0, and releases through 51.0.1 lack Intel macOS wheels.
[Publisher changelog](https://cryptography.io/en/stable/changelog/#v49-0-0),
[Cryptography 50.0.0 files](https://pypi.org/project/cryptography/50.0.0/#files).

Pillow 13.0.0 resolves the previous Pillow findings and removes its CI
exceptions. Its official CPython 3.11 and 3.12 Linux x86_64 wheels require
glibc 2.27 or later. [Pillow release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html),
[Pillow 13.0.0 wheels](https://pypi.org/project/pillow/13.0.0/#files).

## Review Rule

Remove these exceptions only after the dependency inventory, native target
evidence, lock files, release verifier policy, and installer matrix have been
reviewed together.
