#!/bin/bash
# Runs the website's JavaScript tests (every *.test.mjs: the games' rules and the three Cloudflare Workers) and exits 1 if
# any fails.
#
#   bash tools/run-js-tests.sh                   all of them
#   bash tools/run-js-tests.sh pinball worker    only those with one of these words in the path
#
# GitHub runs it on every push (.github/workflows/js-tests.yml). On the office PC, run it from Git Bash.
#
# To pass, a test must exit 0 AND reach its closing count ("tests 12 ... fail 0"). The exit code is not enough by itself:
# anything the test loads can call process.exit, which ends it early with a 0. ("node --test" calls that a pass, so each
# file is run with plain "node".)
set -u
cd "$(dirname "$0")/.." || exit 2

OUT=$(mktemp -d) || exit 2
trap 'rm -rf "$OUT"' EXIT
# No test may contact a live service, so going online is switched off: a test that tries gets this error instead. (A
# program that a test starts is not covered. Only the street-manager one starts any: openssl, which stays on this machine.)
OFFLINE='data:text/javascript,import net from "node:net"; net.Socket.prototype.connect = () => { throw new Error("this test tried to go online, which tools/run-js-tests.sh does not allow"); };'
export OUT OFFLINE
unset FORCE_COLOR   # colour codes would hide the closing count

tests=$(git ls-files --cached --others --exclude-standard '*.test.mjs')
if [ $# -gt 0 ]; then tests=$(printf '%s\n' "$tests" | grep -F "$(printf '%s\n' "$@")"); fi
if [ -z "$tests" ]; then echo "No JavaScript tests found${1:+ for: $*}"; exit 2; fi

run() {   # one test; leaves its output in $OUT/<name>.txt and its verdict in $OUT/<name>.why
  local out rc n bad skipped why; out=${1%.test.mjs}; out="$OUT/${out//\//_}"
  timeout 300 node --import "$OFFLINE" --test-reporter=spec "$1" > "$out.txt" 2>&1 < /dev/null
  rc=$?
  count() { local c; c=$(sed -n "s/^ℹ $1 \([0-9]*\).*/\1/p" "$out.txt" | tail -n 1); echo "${c:-0}"; }
  n=$(count tests); bad=$(( $(count fail) + $(count cancelled) )); skipped=$(count skipped)
  if [ $rc -eq 124 ]; then why="still running after 5 minutes"
  elif [ "$n" -eq 0 ]; then why="stopped before its closing count, exit code $rc"
  elif [ $bad -gt 0 ]; then why="$bad of its $n checks failed"
  elif [ $rc -ne 0 ]; then why="exit code $rc"
  elif [ "$skipped" -gt 0 ]; then why="ok  ($skipped of its $n checks skipped)"
  else why=ok; fi
  echo "$why" > "$out.why"
}
export -f run

jobs=$(nproc); [ "$jobs" -gt 12 ] && jobs=12
printf '%s\n' "$tests" | xargs -P "$jobs" -I{} bash -c 'run "$1"' _ {}

total=0; failed=0; list=""
for t in $tests; do
  name=${t%.test.mjs}; out="$OUT/${name//\//_}"; why=$(cat "$out.why" 2>/dev/null || echo "did not run"); total=$((total + 1))
  case $why in ok*) echo "  ok    $name${why#ok}"; continue;; esac
  failed=$((failed + 1))
  first=$(grep -m 1 -E '^ *✖ |^[A-Za-z]*Error\b' "$out.txt" | sed 's/^ *//' | cut -c1-300)
  echo "  FAIL  $name  ($why)"
  echo "----- everything $name printed:"; cat "$out.txt"; echo "-----"
  [ -n "${GITHUB_ACTIONS:-}" ] && echo "::error file=$t,title=$name failed::$why${first:+. ${first//%/%25}}"
  list="$list- **$name**: $why${first:+. \`${first//\`/}\`}"$'\n'
done

echo
if [ $failed -eq 0 ]; then result="All $total JavaScript tests passed"; else result="$failed of $total JavaScript tests FAILED"; fi
echo "$result"
[ -n "${GITHUB_STEP_SUMMARY:-}" ] && printf '## %s\n\n%s' "$result" "$list" >> "$GITHUB_STEP_SUMMARY"
[ $failed -eq 0 ]
