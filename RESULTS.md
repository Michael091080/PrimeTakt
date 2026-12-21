PrimeTakt – Computational Results

Test Run: Up to 100,000,000

Author: Michael Hellig
Project: PrimeTakt
Reported runtime: 329.58 seconds

1. Summary

Measurement

Result

Prime quadruplets found

4,768

Successful transitions

4,765

Failed transitions (gaps)

0

Reported transition success rate

100.0000%

Largest bridged distance

190,500

Start of largest transition

87,607,368

End of largest transition

87,797,868

The first quadruplet serves as the initial reference point and is not counted as a transition. This explains the difference between the total number of quadruplets and the number of transitions.

2. Transition Examples

Transition

From

To

Distance

Midpoint increment

V3 → V4

108

198

90

+42

V4 → V5

198

828

630

+72

V5 → V6

828

1,488

660

+102

V6 → V7

1,488

1,878

390

+72

V7 → V8

1,878

2,088

210

+60

V8 → V9

2,088

3,258

1,170

+1,020

V9 → V10

3,258

3,468

210

+60

V10 → V11

3,468

5,658

2,190

+570

V11 → V12

5,658

9,438

3,780

+1,050

V12 → V13

9,438

13,008

3,570

+1,020

V13 → V14

13,008

15,648

2,640

+1,020

V14 → V15

15,648

15,738

90

+42

3. Most Frequently Used Twin-Prime Midpoint Increments

Increment

Frequency

+1,020

235

+180

185

+12

180

+1,050

170

+102

162

4. Removed Prime Numbers

Reported frequency of removed primes during the transitions:

Removed primes

Frequency

0

871

1

164

2

151

3

102

4

59

5

146

6

123

7

547

5. Original Program Output

The following is the original console output from the PrimeTakt test run.

================= RESTART: C:/Users/krefeld/Desktop/testtest.py ================
Starte Berechnung bis 100.000.000...

V3 -> V4 (108 -> 198, Abstand 90): Mittelpunkt +42 | 0 raus (Kette: 7..17)
V4 -> V5 (198 -> 828, Abstand 630): Mittelpunkt +72 | 0 raus (Kette: 7..67)
V5 -> V6 (828 -> 1488, Abstand 660): Mittelpunkt +102 | 0 raus (Kette: 7..67)
V6 -> V7 (1488 -> 1878, Abstand 390): Mittelpunkt +72 | 0 raus (Kette: 7..47)
V7 -> V8 (1878 -> 2088, Abstand 210): Mittelpunkt +60 | 0 raus (Kette: 7..31)
V8 -> V9 (2088 -> 3258, Abstand 1170): Mittelpunkt +1020 | 0 raus (Kette: 7..31)
V9 -> V10 (3258 -> 3468, Abstand 210): Mittelpunkt +60 | 0 raus (Kette: 7..31)
V10 -> V11 (3468 -> 5658, Abstand 2190): Mittelpunkt +570 | 6 raus (Kette: 29..127)
V11 -> V12 (5658 -> 9438, Abstand 3780): Mittelpunkt +1050 | 1 raus (Kette: 11..163)
V12 -> V13 (9438 -> 13008, Abstand 3570): Mittelpunkt +1020 | 9 raus (Kette: 41..163)
V13 -> V14 (13008 -> 15648, Abstand 2640): Mittelpunkt +1020 | 6 raus (Kette: 29..127)
V14 -> V15 (15648 -> 15738, Abstand 90): Mittelpunkt +42 | 0 raus (Kette: 7..17)

=================================================================
ZUSAMMENFASSUNG BIS 100.000.000
=================================================================
Rechendauer:                  329.58 Sekunden
Gefundene Vierlinge gesamt:   4.768
Erfolgreiche Übergänge:       4.765 / 4.765 (100.0000 %)
Fehlversuche (Lücken):        0
Größter überbrückter Abstand: 190.500 (87.607.368 -> 87.797.868)

--- Top 5 genutzte Zwillingsmittelpunkte ---
  Mittelpunkt +1020 -> 235 mal genutzt
  Mittelpunkt +180  -> 185 mal genutzt
  Mittelpunkt +12   -> 180 mal genutzt
  Mittelpunkt +1050 -> 170 mal genutzt
  Mittelpunkt +102  -> 162 mal genutzt

--- Häufigkeit weggefallener Primzahlen (vorne) ---
  keine raus (Start ab 7)   -> 871
  1 Primzahlen raus         -> 164
  2 Primzahlen raus         -> 151
  3 Primzahlen raus         -> 102
  4 Primzahlen raus         -> 59
  5 Primzahlen raus         -> 146
  6 Primzahlen raus         -> 123
  7 Primzahlen raus         -> 547

6. Verification Notes

These results reproduce the output reported by the PrimeTakt implementation.

The figures are published for public inspection and independent verification. They are computational results, not a proof of a general theorem about prime quadruplets.

The complete source code and exact test procedure should accompany these results so that independent researchers can reproduce the run.

Copyright © 2026 Michael Hellig
PrimeTakt – All Rights Reserved.
