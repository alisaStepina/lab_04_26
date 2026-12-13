# Бенчмарк

Повторов: 5, seed: 42

| размер | генератор | сортировка | лучший (с) | средний (с) |
|---:|---|---|---:|---:|
| 100 | random | insertion | 0.00043 | 0.000432 |
| 100 | random | merge | 0.000241 | 0.000252 |
| 100 | sorted | insertion | 1.9e-05 | 2e-05 |
| 100 | sorted | merge | 0.000151 | 0.000155 |
| 100 | reversed | insertion | 0.000894 | 0.000906 |
| 100 | reversed | merge | 0.000165 | 0.000169 |
| 100 | nearly_sorted | insertion | 8.1e-05 | 8.2e-05 |
| 100 | nearly_sorted | merge | 0.000183 | 0.00019 |
| 100 | many_duplicates | insertion | 0.000363 | 0.000382 |
| 100 | many_duplicates | merge | 0.000216 | 0.000217 |
| 1000 | random | insertion | 0.047606 | 0.053973 |
| 1000 | random | merge | 0.00299 | 0.003126 |
| 1000 | sorted | insertion | 0.000202 | 0.000206 |
| 1000 | sorted | merge | 0.001887 | 0.001961 |
| 1000 | reversed | insertion | 0.089928 | 0.090746 |
| 1000 | reversed | merge | 0.002023 | 0.002045 |
| 1000 | nearly_sorted | insertion | 0.006282 | 0.006347 |
| 1000 | nearly_sorted | merge | 0.002574 | 0.002591 |
| 1000 | many_duplicates | insertion | 0.038032 | 0.038956 |
| 1000 | many_duplicates | merge | 0.002966 | 0.002993 |
| 10000 | random | merge | 0.039952 | 0.040545 |
| 10000 | sorted | merge | 0.024142 | 0.024213 |
| 10000 | reversed | merge | 0.025594 | 0.025877 |
| 10000 | nearly_sorted | merge | 0.035745 | 0.036178 |
| 10000 | many_duplicates | merge | 0.038756 | 0.039475 |
