# Build progress (full build)

Workflow per destination D (e.g. 3.7, T3):
1. `python3 -I scripts/msq.py D` -> sheets in todo/D/ listing questions still lacking a markscheme
2. Read sheets, solve, append markschemes to ms/D.ms (DSL: see scripts/msparse.py)
3. `python3 -I scripts/msparse.py ms/D.ms` (arithmetic check), then `python3 -I scripts/build.py D`
4. spot-check pages, `scripts/sync_repo.sh`, commit + push

Status:
- [x] classification: all 937 PP (693 unique) + 805 RV (741 unique, 64 DUP)
- [x] 3.6 (PP 11, RV 30)
- [x] 3.7 (PP 22, RV 22)
- [x] 3.1 (PP 35, RV 21)
- [x] 3.2 (PP 33, RV 12)
- [x] 3.3 Mixed Geometry (PP 13, RV 15)
- [x] 3.4 Trig Identities & Equations (PP 19, RV 20)
- [x] fix_straddle.py: 41 PP crops extended so fraction denominators aren't clipped; rebuilt 3.1-3.4, 3.6, 3.7
- [x] 3.5 Trig Functions & Graphs (PP 22, RV 17); N21 SL P2 left crop edge moved to x=44 (margin dots); rebuilt T3 subtopics
- review notes: RV G&T 38 point read as (pi/3,5); RV G&T 95 shift read as pi/3 (both partly obscured)
- [x] T3 Mixed (PP 21, RV 14) — TOPIC 3 COMPLETE
- [x] 1.1 Sequences & Series (PP 43, RV 48)
- [x] 1.2 Financial & Growth (PP 16, RV 16); review: M26 HL2 TZ1 10(d) boat year model ambiguity (2032 vs 2031); RV N&A 129(c)(ii) 7 vs 8 deposits
- [x] 1.3 Exponents & Logs (PP 21, RV 29)
- [x] 1.4 Binomial Theorem (PP 28, RV 19)
- [x] 1.5 Counting Principles (PP 15, RV 14)
- [x] 1.6 Complex Algebra (PP 3, RV 4)
- [x] 1.8 Proof (PP 12, RV 6)
- [x] 1.9 Induction (PP 7, RV 8); RV N&A 166 lower limit read as n>=3
- [x] 1.10 Induction calculus (RV 2; no PP)
- [x] 1.11 Linear Systems (PP 3, RV 7)
- [x] 1.7 Complex Geometric (PP 10, RV 15); RV N&A 87 w2 read as 3+sqrt3 i
- [x] T1 Mixed (PP 27, RV 7) — TOPIC 1 COMPLETE. Paper 3 ms need per-subpart [n marks]: use scripts/resplit.py (place marks after any METHOD 2 block)
- [x] extract_pp: framed graphs/diagrams no longer dropped as blank answer boxes (36 questions recovered; rebuilt 3.5)
- [x] 2.1 Composite & Inverse (PP 15, RV 23); RV F 22 values read from graph
- [x] 2.2 Linear & Quadratic (PP 17, RV 23); RV F 70 marks taken as 6
- [x] 2.3 Rational (PP 4, RV 5); RV F 57 marks taken as 6
- [x] 2.4 Exp & Log functions
- [x] 2.5 Polynomials (PP 11, RV 14)
- [x] extract_pp: dot-only answer boxes excluded again (dots as '.' words); rebuilt 3.5
- [x] 2.6 Modulus (PP 2, RV 3); 2.7 Transformations (PP 5, RV 3); 2.8 Graph analysis (PP ?, RV 5)
- [x] T2 Mixed (PP 55, RV 18) — TOPIC 2 COMPLETE. review: RV F 114 states a,b in Z+ but answer a=-3,b=-8; RV F 108 marks 11
- [x] 4.1 Descriptive Stats (PP 27, RV 13); graph-read answers given with tolerances
- [x] 4.2 Bivariate (PP 25, RV 12)
- [x] 4.3 Probability (PP 34, RV 26); RV S&P 49 P(A∩B) read as 0.27
- [x] 4.4 Discrete RVs (PP 22, RV 14); RV S&P 43 interpretation of k (gross payout) noted
- [x] 4.5 Continuous RVs (PP 14, RV 5); M25 HL2 TZ1 11(e) rounding of a,b noted
- [x] 4.6 Binomial (PP 12, RV 9)
- [x] 4.7 Normal (PP 29, RV 16); RV S&P 46 sigma read as 15
- [x] T4 Mixed (PP 29, RV 20) — TOPIC 4 COMPLETE. RV S&P 75 graph-read
- review: RV calculus 73 has no valid p (p=4 gives f=4x); flagged in ms
- [x] 5.1 Differentiation (PP 27, RV 38)
- [x] 5.2 Trig differentiation (PP 4, RV 6)
- [x] 5.3 Optimisation (PP 13, RV 5)
- [x] 5.4 L'Hopital (PP 6, RV 5)
- [x] 5.5 Implicit (PP 3, RV 9)
- [x] 5.6 Related rates (PP 6, RV 4)
- [x] 5.7 Kinematics differentiation (RV 4)
- [x] 5.8 Integration basics
- [x] 5.9 Volumes of revolution
- [x] 5.10 Integration techniques (PP 11, RV 21)
- [x] 5.11 Trig integration (PP 3, RV 2)
- [x] 5.12 Kinematics II (PP 32, RV 21)
- [x] 5.13 Differential equations (PP 20, RV 18)
- [x] 5.14 Maclaurin (PP 2, RV 6)
- [x] T5 Mixed (PP 102, RV 41) — TOPIC 5 COMPLETE. review: RV N&A 183 header says 23 marks but printed max and part marks total 21 (used 21); RV calc 173(d) integrates tan2x across the asymptote at x=π/4 (improper, answer ½ln2 given as intended); M25 HL2 TZ2 12(f) region taken as left half of ellipse
- [x] Final reports: practice-pdfs/index.csv (1742 rows) and review.md regenerated; exactly-once check passed — BUILD COMPLETE
