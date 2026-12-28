set -u
BL="$PWD/blender/blender.exe"; export BLENDER_USER_RESOURCES="$(cygpath -m "$PWD/prof")"
mkdir -p prof/config prof/extensions prof/scripts prof/datafiles
SP=prof/extensions/.local/lib/python3.13/site-packages
run(){ s=$1; shift; "$BL" --background --python $s -- "$@" 2>&1 | tr -d '\r' | grep -v "^PROGRESS" | tee log_$s.txt; }
state(){ ls -A $SP | grep -iE "ifcopen|stale"; ls $SP/ifcopenshell/*.pyd; }
check(){ echo "##### $1"; run check.py | grep -E "CHECK|^Bonsai:|FATAL"; }
for d in old new; do "$BL" --background --factory-startup --command extension server-generate --repo-dir $d | tail -1; done
python -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1 & 
sleep 2
run setup.py http://127.0.0.1:8123/old/index.json | tail -5
check "before update"; state
echo "##### update ($1)"; run update.py http://127.0.0.1:8123/new/index.json nolock | cut -c1-300 | tail -40; state
check "restart 1"; state
check "restart 2"
if [ "$1" = stock ]; then echo "##### untick and tick"; run toggle.py | tail -5; check "after untick, tick, restart"; state; fi
exit 0
