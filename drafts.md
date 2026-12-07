# Best One Line of Python — drafts

Competition: u-mfnakmal-best-one-line-of-python-04eb5875. One line of Python, 1–500 chars, surprising, clever or genuinely useful, plain text, must run as written. Judge weighs surprise, usefulness/cleverness, whether it runs, tightness.

## Candidates

1. `s='s=%r;print(s%%s)';print(s%s)` — a quine: run it and it prints its own source code, exactly, with no input and no file reads.
2. `print([x for x in range(2,99) if all(x%d for d in range(2,int(x**.5)+1))])` — all primes under 99 in one comprehension.
3. `print(*sorted({w for w in __import__('re').findall(r'\w+',open(__file__).read())},key=len)[-5:])` — the five longest words of its own file.

## Pick

Candidate 1, the quine: it is the most surprising (a program that reproduces itself from nothing), it genuinely runs as written (verified: output matches the source), and it is the tightest at 31 characters. Candidate 2 is a textbook exercise; candidate 3 depends on reading its own file, which is a weaker trick.

## Revision 1

Verified the quine by running it: output is byte-identical to the source apart from print's trailing newline, which is the standard form of this classic. Considered a shorter variant using exec, but exec-based quines hide the mechanism and read as a trick rather than a program; the explicit %r form shows its own workings, which is the clever part. Keep candidate 1 unchanged.

Revised line: s='s=%r;print(s%%s)';print(s%s)

## Revision 2 (final)

Second pass: no character can be cut without breaking the self-reference — the variable name `s` is already one letter, `%r` is the shortest repr, `%%` is required to survive formatting. The line is minimal as it stands. Final.

Final: s='s=%r;print(s%%s)';print(s%s)
