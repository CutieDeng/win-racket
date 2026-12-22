#!/bin/sh
# Git hook for a clone of CutieDeng/racket: starts the Windows tests after a push
# of v9.3-dev, by running racket-ci-request.sh of CutieDeng/win-racket in the
# background. Install it as .git/hooks/reference-transaction; the log is
# .git/racket-ci-request.log. To remove it, delete the installed file.
#
# Git has no hook for the end of a push, but a successful push updates the
# remote-tracking branch. A fetch that updates it runs the hook, too, which
# is harmless: a commit is tested only once.
[ "$1" = committed ] || exit 0
found=
while read -r old new ref; do
  case "$ref" in
    refs/remotes/*/v9.3-dev)
      [ "$old" = "$new" ] || case "$new" in *[!0]*) found=${ref#refs/remotes/} ;; esac ;;
  esac
done
[ -n "$found" ] || exit 0
case "$(git config --get "remote.${found%/v9.3-dev}.url")" in
  *[:/]CutieDeng/racket|*[:/]CutieDeng/racket.git) ;;
  *) exit 0 ;;
esac
log=$(cd "$(git rev-parse --git-common-dir)" && pwd)/racket-ci-request.log
unset $(git rev-parse --local-env-vars)
from=${RACKET_CI_FROM:-git@github.com:CutieDeng/win-racket.git}
nohup sh -c '
  date; dir=$(mktemp -d) || exit 1
  trap "rm -rf \"$dir\"" EXIT
  export GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=20"
  git clone -q --depth 1 "$1" "$dir/win-racket" && "$dir/win-racket/racket-ci-request.sh"
  echo "exit $?"' sh "$from" >> "$log" 2>&1 < /dev/null &
exit 0
