#!/usr/bin/env bash
# Build the books of main of the handbook into the book store of bhb, so that `bhb release` and `bhb publish` take
# them from the store at once. Run it after merges, on the computer that builds the release, with the same store and
# the same bhb as the release: the key of a book has the modules of bhb that write it.
#
# Usage: scripts/prebuild.sh --version V [--date D] [--ref REF] [--langs "en vi"] [--jobs N]
#   --version V    the version of the next release, as 0.1.5; a book from the store keeps the version and the date
#                  that the build printed in it, so give the ones of the release
#   --date D       the date on the title page (default today)
#   --ref REF      the branch or commit of the handbook to build (default main)
#   --langs LIST   the languages, in quotes (default "en vi"); each one builds all the volumes with a chapter
#   --jobs N       the books built at once (default: the default of bhb build)
#
# Environment:
#   BHB_AGENT         a checkout of biology-agent; bhb runs from it with `uv run --extra plots` (default: the bhb on
#                     PATH)
#   BHB_PREBUILD_DIR  the work folder: a clean clone of the handbook at REF, the books it built and the logs (default
#                     $XDG_CACHE_HOME/bhb/prebuild)
#   BHB_BOOK_DIR      the book store (default $XDG_CACHE_HOME/bhb/books); give the store that the release reads
#   HANDBOOK_GIT      the URL of the handbook (default https://github.com/tamnd/biology-handbook)
#
# After the builds, `bhb release --stage check` runs the checks of the release and stores them (bhb 0.1.4 and later).
# Only one prebuild runs at a time in a work folder. The exit code is 0 when all the books were built and the checks
# give no fault that stops a release.
set -euo pipefail

ref=main
version=""
date=""
langs="en vi"
jobs=""
while [ $# -gt 0 ]; do
  case "$1" in
    --version) version="$2"; shift 2 ;;
    --date) date="$2"; shift 2 ;;
    --ref) ref="$2"; shift 2 ;;
    --langs) langs="$2"; shift 2 ;;
    --jobs) jobs="$2"; shift 2 ;;
    -h | --help)
      awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
      exit 0
      ;;
    *)
      echo "prebuild: unknown argument: $1 (see scripts/prebuild.sh --help)" >&2
      exit 2
      ;;
  esac
done

if [ -z "$version" ]; then
  echo "prebuild: give --version, the version of the next release (see scripts/prebuild.sh --help)" >&2
  exit 2
fi

cache="${XDG_CACHE_HOME:-$HOME/.cache}"
dir="${BHB_PREBUILD_DIR:-$cache/bhb/prebuild}"
git_url="${HANDBOOK_GIT:-https://github.com/tamnd/biology-handbook}"
hb="$dir/handbook"
mkdir -p "$dir/logs"

if command -v flock >/dev/null; then
  exec 9>"$dir/lock"
  if ! flock -n 9; then
    echo "prebuild: another prebuild runs in $dir" >&2
    exit 1
  fi
fi

bhb() {
  if [ -n "${BHB_AGENT:-}" ]; then
    uv run --quiet --project "$BHB_AGENT" --frozen --extra plots bhb "$@"
  else
    command bhb "$@"
  fi
}

if [ ! -d "$hb/.git" ]; then
  git clone -q "$git_url" "$hb"
fi
git -C "$hb" remote set-url origin "$git_url"
git -C "$hb" fetch -q --tags --force origin
if git -C "$hb" rev-parse -q --verify "origin/$ref^{commit}" >/dev/null; then
  commit="$(git -C "$hb" rev-parse "origin/$ref")"
else
  commit="$(git -C "$hb" rev-parse "$ref^{commit}")"
fi
git -C "$hb" checkout -q --force --detach "$commit"
git -C "$hb" clean -q -d -x --force -e .cache

log="$dir/logs/$(date +%Y%m%d-%H%M%S).log"
echo "prebuild: $ref at $commit, version $version, languages $langs, store ${BHB_BOOK_DIR:-$cache/bhb/books}, log $log"
start=$(date +%s)
rc=0
for lang in $langs; do
  t0=$(date +%s)
  if bhb build --root "$hb" --volume all --lang "$lang" --out "$dir/out/$lang" --version "$version" \
    ${date:+--date "$date"} ${jobs:+--jobs "$jobs"} \
    >>"$log" 2>&1; then
    echo "prebuild: $lang done in $(($(date +%s) - t0)) s: $(grep '^bhb build: .* built' "$log" | tail -n 1)"
  else
    echo "prebuild: the build in $lang failed; see $log" >&2
    rc=1
  fi
done
# The checks of the release (bhb 0.1.4 and later): English and each active language, stored by the commit, so that
# the release of this commit with this bhb and this store checks nothing again.
if [ "$rc" -eq 0 ]; then
  t0=$(date +%s)
  if bhb release "v${version#v}" --root "$hb" --volume all --stage check >>"$log" 2>&1; then
    echo "prebuild: the checks of the release are stored in $(($(date +%s) - t0)) s"
  else
    echo "prebuild: the checks of the release give faults or failed; see $log" >&2
    rc=1
  fi
fi
echo "prebuild: $(($(date +%s) - start)) s in all"
exit $rc
