# Seventeen Simultaneous Zero Forcing Rounds on the Six-Cube

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

A minimum set of 32 vertices requires **17** simultaneous rounds on the six-dimensional hypercube. The proposed maximum is 16.

The target is the maximum-time part of [Conjecture 4.4](https://arxiv.org/pdf/2507.10826v1#page=12). The exact maximum and the full interval of possible times remain open in this note.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
