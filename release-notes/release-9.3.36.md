Racket 9.3.36 Windows packages for x86_64 and ARM64 (package version 9.3.36.1, source `release-9.3.36` of CutieDeng/racket).

New in this release: **Windows ARM64 packages.** librktcrypto is compiled with zig for AArch64 and linked into the Racket DLL, as on x86_64. `racket/crypto` and the rktcrypto-based TLS of the `openssl` collection work on both architectures. Release 9.3.35 had x86_64 only.

Artifacts (each in an `x86_64` and an `arm64` version; pick the one for your machine):

- **`racket9-9.3.36.1-windows-<arch>-cached.zip` (recommended for portable use)**: the portable tree with everything precompiled in-tree, so it works at any extraction path. No installation, no registry, delete to remove.
- **`racket9-9.3.36.1-windows-<arch>-setup-cached.exe` (recommended installer)**: system-wide install with the compiled cache prebuilt for the default directory. Custom `/DIR=` or `/CACHEPATH=` installs rebuild the cache. Unattended: `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART`.
- **`racket9-9.3.36.1-windows-<arch>-setup.exe`**: plain installer; builds the compiled cache during installation. Smallest installer download.
- **`racket9-9.3.36.1-windows-<arch>.zip`**: all-source portable tree; slowest startup, smallest archive.

Verification in the build (run 49450897886 of `windows portable build`, and candidate `release-9.3.36-rc1`):

- **Builds:** the arm64 job runs natively on `windows-11-arm`, and the x86_64 job on `windows-2022`.
- **Checks:** on each assembled portable tree, `racket --version` reports 9.3.36, and smoke checks pass for TLS (`ssl-connect` to example.com:443), `racket/crypto` (SHA-256 of `abc`) and `racket/random/generator`.
- **Compiled cache:** the cached zips and cached installers are built from a converged compiled cache.
- **Installers:** built but not installed or uninstalled in CI for this release (the `poc installer e2e` workflow was not run).

Known issue: on Windows ARM64, a single MD5 update of more than 2^32 blocks (more than 256 GiB in one call) gives a wrong digest without an error, because the AArch64 kernel counts blocks in 32 bits. x86_64 is not affected. This is fixed in racket `f8a4a5ec2e` and will be in a later release. (An earlier version of these notes described this as a problem at 2^31 blocks, fixed by `ac9a1bff4c`. That was wrong: `ac9a1bff4c` does not change behaviour.)
