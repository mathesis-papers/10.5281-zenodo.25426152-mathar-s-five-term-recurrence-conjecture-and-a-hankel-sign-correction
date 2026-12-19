# Mathar's five-term recurrence conjecture and a Hankel sign correction

`note.tex` is the main LaTeX source. Build with `tectonic note.tex` (Tectonic
0.17.0) or run `pdflatex note.tex` twice with Latin Modern and the standard
packages listed in the source. The authors are Haobo Ma and Wenlin Zhang.
The note is licensed under Creative Commons Attribution 4.0 International.

Run `python3 verify.py` to reproduce `verification.txt`. The program uses only
the Python 3 standard library and exact arithmetic. It compares the sum,
polynomial moments, recurrence and algebraic coefficients through index 60.
It checks the Hankel determinants for A186335, A128057 and A128058, the
Lucas formula and the residue classes of the sign errors through index 22.

The written proofs give the generating function, uniqueness, minimal span,
leading asymptotic and all-index Hankel formulas. The Lean declaration
`MatharA186335FiveTermRecurrence.result` proves the recurrence for the
sum (1) for every natural index at least four. Section 5 identifies the
equivalent polynomial moments in the later Left to Solve statement by
KoaOkano and proof by grp06.

<https://github.com/the-omega-institute/trureturing/blob/1ce2944a218087efcb6c57e6d886645eaa7712e0/D5/S1/Recurrence/Algebraic/MatharA186335FiveTermRecurrence.lean>
