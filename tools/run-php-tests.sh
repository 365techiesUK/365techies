#!/bin/bash
# Runs the website's PHP tests (api/*-test.php, and api/pcm-gate.test.php) and exits 1 if any fails.
#
#   bash tools/run-php-tests.sh                 all of them
#   bash tools/run-php-tests.sh shop pcm-ack    only those with one of these words in the name
#
# GitHub runs it on every push (.github/workflows/php-tests.yml). On the office PC, run it from Git Bash.
#
# To pass, a test must exit 0 AND finish on its closing line ("all passed" or "12 passed, 0 failed"). The exit code is
# not enough by itself: anything the test loads can call exit, which ends it early with a 0.
set -u
cd "$(dirname "$0")/.." || exit 2

PHP="php"
[ -x /c/tools/php/php.exe ] && PHP="/c/tools/php/php.exe -d extension_dir=C:/tools/php/ext -d extension=mbstring"
OUT=$(mktemp -d) || exit 2
trap 'rm -rf "$OUT"' EXIT
export PHP OUT XDEBUG_MODE=off

tests=$(ls api/*-test.php api/*.test.php 2>/dev/null)
if [ $# -gt 0 ]; then tests=$(printf '%s\n' "$tests" | grep -F "$(printf '%s\n' "$@")"); fi
if [ -z "$tests" ]; then echo "No PHP tests found${1:+ for: $*}"; exit 2; fi

run() {   # one test, in a temp folder of its own; leaves its output in $OUT/<name>.txt and its verdict in $OUT/<name>.why
  local name rc last why; name=$(basename "$1" .php)
  mkdir -p "$OUT/tmp/$name"
  TMPDIR="$OUT/tmp/$name" TMP="$OUT/tmp/$name" TEMP="$OUT/tmp/$name" timeout 120 $PHP "$1" > "$OUT/$name.txt" 2>&1 < /dev/null
  rc=$?
  last=$(tr -d '\r' < "$OUT/$name.txt" | grep -v '^[[:space:]]*$' | tail -n 1)
  if [ $rc -eq 124 ]; then why="still running after 2 minutes"
  elif [ $rc -ne 0 ]; then why="exit code $rc"
  elif ! grep -qiE '(all (tests )?passed|[1-9][0-9]* passed, 0 failed)$' <<< "$last"; then why="stopped before its closing line"
  else why=ok; fi
  echo "$why" > "$OUT/$name.why"
}
export -f run

# Side by side, except the ones that start a local server: those pick a port at random, so they go one after another.
jobs=$(nproc); [ "$jobs" -gt 12 ] && jobs=12
( for t in $(grep -l "'-S'" $tests); do run "$t"; done ) &
grep -L "'-S'" $tests | xargs -P "$jobs" -I{} bash -c 'run "$1"' _ {}
wait

total=0; failed=0; list=""
for t in $tests; do
  name=$(basename "$t" .php); why=$(cat "$OUT/$name.why" 2>/dev/null || echo "did not run"); total=$((total + 1))
  if [ "$why" = ok ]; then echo "  ok    $name"; continue; fi
  failed=$((failed + 1))
  said=$(tr -d '\r' < "$OUT/$name.txt" | grep -v '^[[:space:]]*$' | sed 's/^ *//' | cut -c1-300)
  first=$(grep -m 1 -E '^FAIL|(Fatal|Parse) error' <<< "$said"); [ -z "$first" ] && first="Last line: $(tail -n 1 <<< "$said")"
  echo "  FAIL  $name  ($why)"
  echo "----- everything $name printed:"; cat "$OUT/$name.txt"; echo "-----"
  [ -n "${GITHUB_ACTIONS:-}" ] && echo "::error file=$t,title=$name failed::$why. ${first//%/%25}"
  list="$list- **$name**: $why. \`${first//\`/}\`"$'\n'
done

echo
if [ $failed -eq 0 ]; then result="All $total PHP tests passed"; else result="$failed of $total PHP tests FAILED"; fi
echo "$result"
[ -n "${GITHUB_STEP_SUMMARY:-}" ] && printf '## %s\n\n%s' "$result" "$list" >> "$GITHUB_STEP_SUMMARY"
[ $failed -eq 0 ]
