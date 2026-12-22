#!/bin/sh
# Reruns the computations of the note. Needs g++ (C++17) and python3, no packages. About one minute.
set -e
g++ -O2 -std=c++17 -o automata automata.cpp && ./automata          # A: 916 states, B: 1040 (dead state not counted); writes dfa.txt
for d in 4 9 12 15 18; do g++ -O2 -std=c++17 -DDIG=$d -o full_letters full_letters.cpp && ./full_letters; done   # writes full3.txt ... full17.txt
g++ -O2 -std=c++17 -o unpruned unpruned.cpp && ./unpruned          # B again, without simplifications (ii) and (iii)
python3 lower_bound.py                                             # Theorem 2, lower bound
python3 check_certificates.py                                      # Theorems 2, 3, 4 from the supplied certificates
python3 extremal.py                                                # lists of extremal hands for N <= 30
python3 families.py                                                # Theorem 3: explicit hands, Table 1
python3 extremal_cert.py                                           # Theorem 3, computed directly
python3 counts.py                                                  # Theorem 4, computed directly
python3 window_average.py                                          # Remark: rho_2..rho_6
python3 check_forbidden.py                                         # Remark: the supplied list of 237 words
g++ -O2 -std=c++17 -o direct direct.cpp
for N in 6 7 8 9; do ./direct $N; done                             # definitions only: hands that reach or exceed the bound
g++ -O2 -o brute first/brute.cpp                                   # definitions only: all hands for N <= 7
for a in "1 9" "2 9" "3 9" "4 8" "5 8" "6 8" "7 8"; do ./brute $a; done > brute.txt
python3 tables.py > tables.txt
diff brute.txt tables.txt && cat tables.txt && echo "direct search and automata agree for N <= 7"
