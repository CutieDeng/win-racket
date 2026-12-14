Racket 9.3.35 Windows packages, x86_64 only (package version 9.3.35.1, source `release-9.3.35` of CutieDeng/racket).

New in this release: librktcrypto is part of the Windows build. It is compiled with zig and linked into the Racket DLL, so `racket/crypto` and the rktcrypto-based TLS of the `openssl` collection (including HTTPS package installs) work on Windows. Release 9.3.34 had no Windows package; in 9.3.14 these modules did not load on Windows.

No Windows ARM64 package: librktcrypto has no Windows ARM64 build yet.

Artifacts:

- **`racket9-9.3.35.1-windows-x86_64-cached.zip` (recommended for portable use)**: the portable tree with everything precompiled in-tree, so it works at any extraction path. No installation, no registry, delete to remove.
- **`racket9-9.3.35.1-windows-x86_64-setup-cached.exe` (recommended installer)**: system-wide install with the compiled cache prebuilt for the default directory. Custom `/DIR=` or `/CACHEPATH=` installs rebuild the cache. Unattended: `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART`.
- **`racket9-9.3.35.1-windows-x86_64-setup.exe`**: plain installer; builds the compiled cache during installation. Smallest installer download.
- **`racket9-9.3.35.1-windows-x86_64.zip`**: all-source portable tree; slowest startup, smallest archive.

Verification in the build (run 49354083492 of `windows portable build`, and candidate `release-9.3.35-rc1`): on the assembled portable tree, `racket --version` reports 9.3.35, and smoke checks pass for TLS (`ssl-connect` to example.com:443), `racket/crypto` (SHA-256 of `abc`) and `racket/random/generator`. The cached zip and cached installer are built from a converged compiled cache. The installers were built but not installed and uninstalled in CI for this release (the `poc installer e2e` workflow was not run).
