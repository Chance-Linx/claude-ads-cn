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

Pillow 13.0.0 resolves the previous Pillow package findings and removes those
CI exceptions. Its official CPython 3.11 and 3.12 Linux x86_64 wheels require
glibc 2.27 or later. [Pillow release notes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html),
[Pillow 13.0.0 wheels](https://pypi.org/project/pillow/13.0.0/#files).

## Open bundled-component finding

`brotli==1.2.1` is the standalone Python distribution in the lock.
`pip-audit` checks Python distribution advisories. It does not inspect native
libraries inside other wheels or attest that bundled components are patched.

The hash-verified Pillow 13.0.0 wheels for both locked Python ABIs still include
the Brotli 1.2.0 decoder affected by CVE-2026-111497:

| Locked targets | Evidence in the official wheels or their build |
| --- | --- |
| Linux x86-64 | `pillow.libs/libbrotlidec-7e5462ba.so.1.2.0` |
| macOS arm64 and Intel | `PIL/.dylibs/libbrotlidec.1.2.0.dylib` |
| Windows x86-64 | `PIL/_imagingft.*.pyd` uses FreeType with Brotli statically linked. The Pillow 13.0.0 Windows build enables Brotli and pins 1.2.0. |

Brotli 1.2.1 includes the fix. Pillow merged its build update in upstream
#10340. As of 2026-12-11, PyPI's latest official Pillow release is 13.0.0 and
there is no official fixed wheel release available for this matrix. Track the
remaining advisory separately and verify newly published wheel contents before
closing it.
[Brotli 1.2.1](https://github.com/google/brotli/releases/tag/v1.2.1),
[Pillow upstream issue](https://github.com/python-pillow/Pillow/issues/10337),
[Pillow upstream fix](https://github.com/python-pillow/Pillow/pull/10340),
[Windows build](https://github.com/python-pillow/Pillow/blob/13.0.0/winbuild/build_prepare.py),
[Build dependency versions](https://github.com/python-pillow/Pillow/blob/13.0.0/.github/dependencies.json).

## Review Rule

Remove these exceptions only after the dependency inventory, native target
evidence, lock files, release verifier policy, and installer matrix have been
reviewed together.
