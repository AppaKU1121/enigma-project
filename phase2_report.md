# Phase 2 Codebreaking Report

## Intercept A (No Plugboard)
- Ciphertext: `CLLRHUOGSYSDBJNMEBPBEVSGHYBSB`
- Crib: `WETTERVORHERSAGE`
- Valid crib offsets: `[0, 2, 3, 4, 7, 8, 11, 13]`
- Offset 0 search (17,576 windows, order I-II-III): found 1 match at `MCK` (offset 0) in about 1.8 seconds.
- All valid offsets search: still found only 1 match at `MCK` (offset 0) in about 2.7 seconds. No extra candidates showed up.
- Decrypted text: `WETTERVORHERSAGEFOLGTAMMORGEN`

## Intercept B (Unknown Plugboard, Guided Windows)
- Ciphertext: `PBFOFEPATRCLANWUMDYLLECSCMBTU`
- Crib: `WETTERVORHERSAGE` (offset 0)
- Test letter: `E` (degree 5 in the menu graph)
- Candidate windows tested: `AAA`, `PRA`, and `ZZZ` (78 guesses in total)
- Surviving partial stop:
  - Window `PRA` with `S(E) = N`
  - Inferred plugboard pairs: `('AT', 'EN', 'RS')`
  - Fixed letters: `('B', 'C', 'F', 'H', 'L', 'O', 'U')`
  - Edges checked: 13 out of 16 (3 edges stayed unresolved)
- Check with `CandidateChecker`: using `PRA` and `('AT', 'EN', 'RS')` returned `matches_crib = True` and decrypted the message to `WETTERVORHERSAGEFOLGTAMMORGEN`.

## Tests
- All doctests in `bombe_starter_simplified.py` passed.
- All 8 public tests in `test_bombe_public_simplified.py` passed.
- Added 4 extra tests in `test_bombe_student.py` for invalid cribs, plugboard contradictions and pair limits, multiple matches on a short crib, and incomplete plugboard pairs. All 4 passed.

## Reflection
This simulator is simpler than a real Bombe. All ring settings stay fixed at A, and for Intercept B we only checked three given windows instead of all 17,576. Also, the propagation step only follows letters connected to the test letter, so 3 menu edges were left unchecked. Even when a partial stop survives, I still have to test the full settings with `CandidateChecker` to make sure the plaintext makes sense.