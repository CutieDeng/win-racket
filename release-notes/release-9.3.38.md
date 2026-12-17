Racket 9.3.38 Windows packages for x86_64 and ARM64 (package version 9.3.38.1, source `release-9.3.38` of CutieDeng/racket).

Changes in this release (all AArch64 crypto; x86_64 code is unchanged from 9.3.37):
- **MD5 on Windows ARM64:** one MD5 update of more than 2^32 blocks (more than 256 GiB in one call) gave a wrong digest without an error. Fixed: the kernel now counts blocks in 64 bits (racket `f8a4a5ec2e`).
- **RSA squaring kernel on Windows ARM64:** `bn_sqr_mont_8w` now reads its 32-bit word count from the low half of the register only (racket `55943b9d49`). No wrong result is known from the old code.

The Windows packaging itself is unchanged from 9.3.37.

Other platforms in this release: deb and rpm are published as usual. The Homebrew bottles (`racket@9` in CutieDeng/homebrew-racket) were published by hand, because GitHub assigned the macOS bottle job no runner: the Linux arm64 and x86_64 bottles come from CI, and the macOS bottle was built on macOS 27 (`arm64_golden_gate`). On macOS 26, `brew install` and `brew upgrade` build from source.

Artifacts (each in an `x86_64` and an `arm64` version; pick the one for your machine):

- **`racket9-9.3.38.1-windows-<arch>-cached.zip` (recommended for portable use)**: the portable tree with everything precompiled in-tree, so it works at any extraction path. No installation, no registry, delete to remove.
- **`racket9-9.3.38.1-windows-<arch>-setup-cached.exe` (recommended installer)**: system-wide install with the compiled cache prebuilt for the default directory. Custom `/DIR=` or `/CACHEPATH=` installs rebuild the cache. Unattended: `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART`.
- **`racket9-9.3.38.1-windows-<arch>-setup.exe`**: plain installer; builds the compiled cache during installation. Smallest installer download.
- **`racket9-9.3.38.1-windows-<arch>.zip`**: all-source portable tree; slowest startup, smallest archive.

Verification:

- **Builds:** run 49849378998 of `windows portable build`, and candidate `release-9.3.38-rc1` (run 49825633500). The arm64 job runs natively on `windows-11-arm`, and the x86_64 job on `windows-2022`.
- **Checks:** on each assembled portable tree, `racket --version` reports 9.3.38, and smoke checks pass for TLS (`ssl-connect` to example.com:443), `racket/crypto` (SHA-256 of `abc`) and `racket/random/generator`.
- **AArch64 kernel tests on Windows ARM64:** CI Win of CutieDeng/racket runs the MD5/SHA-1 and big-number kernel tests on Windows ARM64. Runs 49721330099, 49808916388 and 49812301322 passed all three jobs, with 0 mismatches. The 64-bit MD5 count test (`wide_count`) does not run on Windows.
- **CI Win on the release commit `8728632262`** (run 49824916683): CS x86_64 and CS AArch64 passed. On the first attempt, BC x86_64 failed: `tests/future/future.rkt` exited with an access violation (0xC0000005). This commit only changes the version number. A rerun of the BC job on the same commit passed, including `future.rkt`. Across the six CI Win runs of this test on BC x86_64, it crashed once. This points to an intermittent crash in BC futures that was already there; how often it happens and where it crashes are not known. BC is not part of these packages.
- **Installers:** built but not installed or uninstalled in CI for this release (the `poc installer e2e` workflow was not run).
