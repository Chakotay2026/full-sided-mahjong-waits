#!/bin/sh
# Reruns everything and compares with expected_output.txt. Any failure or difference gives a non-zero exit code.
set -e
cd "$(dirname "$0")"
./run_all.sh > new_output.txt || { tail -3 new_output.txt; echo "CHECK FAILED"; exit 1; }
diff expected_output.txt new_output.txt || { echo "CHECK FAILED"; exit 1; }
T=$(mktemp -d); cp -r certificates "$T/supplied"             # the certificates can be regenerated
python3 make_certificates.py
diff -r certificates "$T/supplied" || { echo "CHECK FAILED"; exit 1; }
rm -r "$T"
echo "ALL CHECKS PASSED"
