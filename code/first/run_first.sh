#!/bin/sh
# The first set of programs (Python, needs numpy), unchanged. About two minutes. ../check.sh must have been run before.
set -e
cd "$(dirname "$0")"
g++ -O2 -o brute brute.cpp; g++ -O2 -o check1 check1.cpp
{ python3 minimal.py; echo "== certificates"; python3 certify.py; python3 lower.py
  echo "== automaton counts"; python3 counts.py
  echo "== independent brute force"; for a in "1 9" "2 9" "3 9" "4 8" "5 8" "6 8" "7 8"; do ./brute $a; done
  echo "== random cross-check"; python3 sample.py; } > new_output.txt
diff expected_output.txt new_output.txt
python3 compare.py
echo "FIRST PROGRAMS: ALL CHECKS PASSED"
