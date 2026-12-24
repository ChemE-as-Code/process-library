[ -f lca/lca.yaml ] && [ -f process/flowsheet.yaml ] && [ -d lca/datasets ] || exit 0
cases=$(awk '
  /^cases:/ {f=1; next}
  f && /^[^ #-]/ {f=0}
  f && d == 0 && /^ *- / {d = index($0, "-")}
  f && d > 0 {
    pre = substr($0, 1, d - 1); rest = substr($0, d + 2)
    if (pre ~ /^ *$/ && substr($0, d, 2) == "- ") { id = ""; s = rest }
    else if (substr($0, 1, d + 1) ~ /^ *$/ && substr($0, d + 2, 1) ~ /[a-z]/) { s = rest }
    else next
    if (id == "" && match(s, /^\{? *id: *[A-Za-z0-9_.-]+|[{,] *id: *[A-Za-z0-9_.-]+/)) {
      t = substr(s, RSTART, RLENGTH); sub(/.*id: */, "", t); id = t; print "case " id
    }
    if (id != "" && s ~ /(^|[{,] *)default: *true/) print "default " id
  }
' process/flowsheet.yaml || true)
main=$(grep -m1 -E '^case:' lca/lca.yaml | awk '{print $2}' | tr -d "\"'" || true)
[ -n "$main" ] || main=$(printf '%s\n' "$cases" | sed -n 's/^default //p' | sed -n 1p || true)
[ -n "$main" ] || main=$(printf '%s\n' "$cases" | sed -n 's/^case //p' | sed -n 1p || true)
for c in $(printf '%s\n' "$cases" | sed -n 's/^case //p' || true); do
  [ "$c" = "$main" ] && continue
  ls lca/datasets/*-"$c".yaml >/dev/null 2>&1 || continue
  cheme assess lca --check --case "$c"
done
