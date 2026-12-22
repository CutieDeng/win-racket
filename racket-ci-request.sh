#!/bin/bash
# Starts the Windows tests of the tip of v9.3-dev of CutieDeng/racket, unless
# that commit has a run already or says SKIP-CI. Run it in a clone of this repository after a
# push of v9.3-dev; it needs only the right to push here.
#
# It pushes a commit without changes to the branch racket-ci-request, which
# starts .github/workflows/racket-ci-watch.yml. The branch is replaced each
# time, and nothing else uses it.
set -euo pipefail
cd "$(dirname "$0")"
sha=$(git ls-remote https://github.com/CutieDeng/racket.git refs/heads/v9.3-dev | cut -f1)
[[ "$sha" =~ ^[0-9a-f]{40}$ ]] || { echo "no tip of v9.3-dev: '$sha'" >&2; exit 1; }
git fetch -q origin main
commit=$(git commit-tree "origin/main^{tree}" -p origin/main <<EOM
(TEST "Request the tests of racket $sha"

()
"
"
)
EOM
)
git push -q --force origin "$commit:refs/heads/racket-ci-request"
echo "requested: racket $sha"
