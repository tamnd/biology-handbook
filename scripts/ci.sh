#!/usr/bin/env bash
# The checks of biology-handbook. CI runs this script, and each pull request runs it on a server first, with the
# host and the commit in the pull request body.
#
# Usage: scripts/ci.sh [--vi] [--build] [--no-install] [--no-bhb] [--no-go]
#   --vi           only the Vietnamese check: `bhb check --lang vi` at the pin, and no other step (the job check-vi)
#   --build        also build a draft of every volume with `bhb build --all --draft` (or BHB_BUILD=1)
#   --no-install   use the `bhb` on PATH as it is, and do not run the pinned release with uvx
#   --no-bhb       skip the bhb steps: install, `bhb check` and the build (or BHB_CHECK=0)
#   --no-go        skip the Go steps of sims/ and examples/ (or SIMS_CHECK=0)
#
# Environment:
#   BHB_SRC         a local checkout of biology-agent; bhb runs from it (uv run --project) in place of the tag
#   BHB_BUILD=1     the same as --build
#   BHB_CHECK=0     the same as --no-bhb; the switch in .github/workflows/ci.yml is "1"
#   MATH3_ROADMAP     a local roadmap.yaml of math3-handbook; else the file is fetched at math3_commit of EDITION
#   PHYSICS3_ROADMAP  a local roadmap.yaml of physics3-handbook; else it is fetched at physics3_commit of EDITION
#   SIMS_CHECK=0    the same as --no-go
#   GO              the go command (default: go on PATH)
#
# Steps: read the pins in EDITION, run bhb at the pinned tag with uvx (one environment for each release in the cache
# of uv, so a run never changes the bhb of another run on the same computer), check the roadmap (roadmap.yaml is
# current, catalogue.py check, blocks and coverage, regen.py --check), check the text for em and en dashes, run
# gofmt, go vet and go test in sims/ and examples/, run `bhb check`, and on request `bhb build --all --draft`.
set -euo pipefail
cd "$(dirname "$0")/.."

build="${BHB_BUILD:-0}"
bhb="${BHB_CHECK:-1}"
sims="${SIMS_CHECK:-1}"
install=1
vi=0
for arg in "$@"; do
  case "$arg" in
    --vi) vi=1 ;;
    --build) build=1 ;;
    --no-install) install=0 ;;
    --no-bhb) bhb=0 ;;
    --no-go) sims=0 ;;
    -h | --help)
      awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
      exit 0
      ;;
    *)
      echo "ci: unknown argument: $arg (see scripts/ci.sh --help)" >&2
      exit 2
      ;;
  esac
done

step() { printf '\n== %s\n' "$*"; }

# The value of a top-level key of EDITION, without quotes and comments.
edition() {
  sed -n "s/^$1:[[:space:]]*//p" EDITION | sed 's/[[:space:]]*#.*$//; s/^"\(.*\)"$/\1/' | head -n 1
}

step "pins"
agent_repo="$(edition agent_repo)"
agent_version="$(edition agent_version)"
python_version="$(edition python)"
math3_repo="$(edition math3_repo)"
math3_commit="$(edition math3_commit)"
physics3_repo="$(edition physics3_repo)"
physics3_commit="$(edition physics3_commit)"
if [ -z "$agent_repo" ] || [ -z "$agent_version" ] || [ -z "$python_version" ]; then
  echo "ci: EDITION needs agent_repo, agent_version and python" >&2
  exit 1
fi
if [ -z "$math3_repo" ] || [ -z "$math3_commit" ] || [ -z "$physics3_repo" ] || [ -z "$physics3_commit" ]; then
  echo "ci: EDITION needs math3_repo, math3_commit, physics3_repo and physics3_commit" >&2
  exit 1
fi
echo "biology-agent ${agent_version} from ${agent_repo}, Python ${python_version}"
echo "biology-lean $(edition lean_commit) ($(edition lean_tag)), Lean $(edition lean_toolchain), Mathlib $(edition mathlib_tag)"
echo "math3-handbook ${math3_commit} from ${math3_repo}"
echo "physics3-handbook ${physics3_commit} from ${physics3_repo}"
command -v uv >/dev/null || { echo "ci: uv is not installed; see https://docs.astral.sh/uv/" >&2; exit 1; }

if [ "$bhb" = 1 ] && [ "$install" = 1 ]; then
  step "bhb at the pin"
  if [ -n "${BHB_SRC:-}" ]; then
    if [ ! -f "${BHB_SRC}/pyproject.toml" ]; then
      echo "ci: BHB_SRC=${BHB_SRC} is not a checkout of biology-agent (no pyproject.toml)" >&2
      exit 1
    fi
    echo "from the local checkout ${BHB_SRC}"
    bhb() { uv run --quiet --project "$BHB_SRC" --python "$python_version" bhb "$@"; }
  else
    url="https://github.com/${agent_repo}"
    if ! git ls-remote --exit-code --tags "$url" "refs/tags/${agent_version}" >/dev/null 2>&1; then
      echo "ci: ${agent_repo} has no tag ${agent_version} yet." >&2
      echo "ci: wait for that release, or set BHB_SRC to a checkout of biology-agent, or run with --no-bhb." >&2
      exit 1
    fi
    echo "from ${url} at ${agent_version}"
    bhb() { uvx --quiet --python "$python_version" --from "git+${url}@${agent_version}" bhb "$@"; }
  fi
fi

if [ "$bhb" = 1 ]; then
  command -v bhb >/dev/null || { echo "ci: bhb is not on PATH" >&2; exit 1; }
  bhb --version 2>/dev/null || echo "bhb on PATH: $(command -v bhb)"
fi

if [ "$vi" = 1 ]; then
  [ "$bhb" = 1 ] || { echo "ci: --vi needs bhb (BHB_CHECK=0 or --no-bhb is set)" >&2; exit 2; }
  step "bhb check --lang vi"
  bhb check --lang vi
  printf '\nci: the Vietnamese check passed\n'
  exit 0
fi

py() { uv run --no-project --python "$python_version" "$@"; }

step "roadmap.yaml is current"
py --with pyyaml python tools/roadmap_export.py check

step "the roadmaps of Math 3.0 and Physics 3.0"
# sibling NAME LOCAL REPO COMMIT: print the path of the roadmap.yaml of a sibling handbook, from LOCAL or fetched.
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
sibling() {
  local file="$2"
  if [ -z "$file" ]; then
    file="${tmp}/$1.yaml"
    curl -fsSL -o "$file" "https://raw.githubusercontent.com/$3/$4/roadmap.yaml"
  fi
  if [ ! -s "$file" ]; then
    echo "ci: no roadmap.yaml of $1-handbook at ${file}" >&2
    return 1
  fi
  printf '%s' "$file"
}
MATH3_ROADMAP="$(sibling math3 "${MATH3_ROADMAP:-}" "$math3_repo" "$math3_commit")"
PHYSICS3_ROADMAP="$(sibling physics3 "${PHYSICS3_ROADMAP:-}" "$physics3_repo" "$physics3_commit")"
export MATH3_ROADMAP PHYSICS3_ROADMAP
echo "${MATH3_ROADMAP}"
echo "${PHYSICS3_ROADMAP}"

step "catalogue.py check"
(cd docs/plan/roadmap && py python tools/catalogue.py check)

step "catalogue.py blocks"
# Every volume needs its block and its description, except the codes of held.txt, which have no detailed plan yet.
held="$(grep -v '^#' docs/plan/roadmap/tools/held.txt | tr -s ' \n' '|' | sed 's/^|//; s/|$//')"
(cd docs/plan/roadmap && py python tools/catalogue.py blocks) > "${tmp}/blocks.txt" || true
if ! grep -q . "${tmp}/blocks.txt"; then
  echo "ci: catalogue.py blocks gave no output" >&2
  exit 1
fi
if grep -vE "(^| )(${held}): no (block|part) |^ok" "${tmp}/blocks.txt"; then
  echo "ci: the lines above are faults of the blocks" >&2
  exit 1
fi
echo "ok, $(echo "$held" | tr '|' '\n' | wc -l | tr -d ' ') volumes have no detailed plan yet"

step "catalogue.py coverage"
covered=1
(cd docs/plan/roadmap && py python tools/catalogue.py coverage) > "${tmp}/coverage.txt" || covered=0
grep '^Fields without' "${tmp}/coverage.txt" || { echo "ci: catalogue.py coverage did not finish" >&2; exit 1; }
if [ "$covered" = 0 ]; then
  # Fail for a volume without fields, except the codes of held.txt.
  bare="$(sed -n 's/^Volumes without fields: //p' "${tmp}/coverage.txt" | tr -d '. ' | tr ',' '\n' | grep -vxE "${held}" | tr '\n' ' ' || true)"
  if [ -n "$bare" ]; then
    echo "ci: these volumes have no fields: ${bare}" >&2
    exit 1
  fi
fi

step "regen.py --check"
(cd docs/plan/roadmap && py python tools/regen.py --check)

step "no em dash and no en dash"
en_dash="$(printf '\342\200\223')"
em_dash="$(printf '\342\200\224')"
# git grep in a checkout; grep -r in a copy without .git (as on a server after rsync). Exit 1 means no match.
rc=0
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git grep -nI -e "$en_dash" -e "$em_dash" -- . ':!LICENSE' ':!LICENSE-CODE' || rc=$?
else
  grep -rnI --exclude-dir=.git --exclude=LICENSE --exclude=LICENSE-CODE -e "$en_dash" -e "$em_dash" . || rc=$?
fi
if [ "$rc" = 0 ]; then
  echo "ci: the lines above have an em dash or an en dash" >&2
  exit 1
elif [ "$rc" != 1 ]; then
  echo "ci: the dash check failed (exit $rc)" >&2
  exit 1
fi
echo "none"

if [ "$sims" = 1 ]; then
  # The Go modules of the handbook: the simulations of sims/ (github.com/tamnd/biology-handbook/sims, sims/README.md)
  # and the code of the worked examples of examples/ (github.com/tamnd/biology-handbook/examples).
  go="${GO:-go}"
  command -v "$go" >/dev/null || { echo "ci: Go is not installed; install it, set GO, or run with --no-go" >&2; exit 1; }
  gofmt="$("$go" env GOROOT)/bin/gofmt"
  for mod in sims examples; do
    [ -f "$mod/go.mod" ] || continue
    # go vet and go test fail on a module with no package, so a module with no Go file yet is left out.
    [ -n "$(find "$mod" -name '*.go' -print -quit)" ] || continue
    step "$mod: gofmt, go vet, go test ($("$go" version))"
    unformatted="$(cd "$mod" && "$gofmt" -l .)"
    if [ -n "$unformatted" ]; then
      echo "ci: run gofmt -w on these files of $mod/:" >&2
      echo "$unformatted" >&2
      exit 1
    fi
    (cd "$mod" && "$go" vet ./... && "$go" test ./...)
  done
else
  step "go"
  echo "off: SIMS_CHECK=0 or --no-go"
fi

if [ "$bhb" = 1 ]; then
  step "bhb check"
  bhb check

  if [ "$build" = 1 ]; then
    step "bhb build --all --draft"
    # bhb build --draft fails when no volume has a chapter, so the build waits for the first one.
    if [ -n "$(find content -mindepth 2 -name '*.md' -print -quit)" ]; then
      bhb build --all --draft
    else
      echo "no volume has a chapter yet"
    fi
  fi
else
  step "bhb check"
  echo "off: BHB_CHECK=0 or --no-bhb (the switch is in .github/workflows/ci.yml)"
fi

printf '\nci: all checks passed\n'
