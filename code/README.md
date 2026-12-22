Programs and certificates for "The largest minimal full-sided Mahjong waits". Needs g++ (C++17), python3 and a POSIX shell; no packages.

    ./check.sh              # about one minute; the last line must be ALL CHECKS PASSED
    first/run_first.sh      # optional, after check.sh; needs numpy; the first, separately written set of programs

A failed check stops with a message and a non-zero exit code. State counts printed by the programs include the dead state (917 and 1041).

| program | what it does | used in |
|---|---|---|
| automata.cpp | builds A (916 states) and B (1040 states), writes B to dfa.txt | Section 3 |
| full_letters.cpp | A for the letters 0..3, 0..8, 0..11, 0..14, 0..17, writes full*.txt | Section 3, Theorem 4 |
| unpruned.cpp | the automaton for minimal hands with simplification (i) only, compared state by state with B | Section 3 |
| check_certificates.py | checks the supplied certificates, no search | Theorems 2, 3, 4 |
| make_certificates.py | writes the certificates | Theorems 2, 3, 4 |
| lower_bound.py | the two families that attain the bound | Theorem 2 |
| extremal.py, families.py | complete lists for N <= 30; the explicit words, compared with the lists for N <= 63 | Theorem 3, Table 1 |
| extremal_cert.py, counts.py | Theorems 3 and 4 computed directly, without the certificate files | Theorems 3, 4, Table 2 |
| window_average.py | rho_2 ... rho_6 | Remark 7 |
| check_forbidden.py | checks the list of 237 words | Remark 7 |
| forbidden_list.py | the random search that found this list (about 7 minutes, not in check.sh) | Remark 7 |
| direct.cpp, first/brute.cpp, tables.py | direct searches from the definitions, no automaton | Section 5 |

Files in `certificates/` (state numbers as in dfa.txt and full*.txt; `-` stands for minus infinity, in counts.txt for "acceptance cannot be reached"):

| file | content |
|---|---|
| upper_bound.txt | state, exact maximum at length 6, h(q,0), h(q,1); properties (P1)-(P3) |
| extremal_potential.txt | state, G(q,0), G(q,1); properties (G1), (G2) |
| extremal_vectors.txt | V_13 for even N and V_22 for odd N: state, f, mu |
| counts.txt | for each of the nine cases of Table 2: s, j, k0 and the bounds l(q) |
| forbidden.txt | the 237 words of Remark 7 |

`first/` holds the first set of programs unchanged: full.py and minimal.py (automata), certify.py, lower.py, counts.py, brute.cpp (all m, N <= 7), sample.py with check1.cpp (16796 random hands, seed 20261222), and expected_output.txt.
