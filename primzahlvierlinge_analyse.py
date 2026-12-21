import math
import time
from collections import Counter

# =====================================================================
# EINSTELLUNGEN
# =====================================================================
# Zum schnellen Testen: 100_000_000 (100 Mio. -> ca. 3 Sek.)
# Für 1 Billion: 1_000_000_000_000 (ca. 15-25 Min. Rechenzeit)
LIMIT = 100_000_000
BLOCK_SIZE = 10_000_000  # Segmentgröße für geringen RAM-Verbrauch

# Liste der Zwillingsmittelpunkte (6, 12, 18, 30, 42, 60, 72, ...)
TWIN_CENTERS = [
    6, 12, 18, 30, 42, 60, 72, 102, 108, 138, 150, 180, 192, 198,
    228, 240, 270, 282, 312, 348, 420, 432, 462, 522, 570, 600,
    618, 642, 660, 810, 822, 828, 858, 882, 1020, 1032, 1050, 1062
]

# =====================================================================
# 1. HILFSFUNKTIONEN (Primzahlen & Prefix-Summen)
# =====================================================================
def simple_sieve(n):
    """Erzeugt alle Primzahlen bis n mittels Sieb des Eratosthenes."""
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(math.isqrt(n)) + 1):
        if sieve[i]:
            sieve[i*i : n+1 : i] = b'\x00' * len(range(i*i, n+1, i))
    return [i for i, is_p in enumerate(sieve) if is_p]

# Kleine Primzahlen ab 7 für die Kettenbildung (bis 200.000 reicht für riesige Lücken)
CHAIN_PRIMES = [p for p in simple_sieve(200_000) if p >= 7]
PREFIX_SUMS = [0]
for p in CHAIN_PRIMES:
    PREFIX_SUMS.append(PREFIX_SUMS[-1] + p)

def find_chain(target_sum):
    """
    Sucht eine zusammenhängende Summe aus CHAIN_PRIMES, die exakt target_sum ergibt.
    Gibt (anzahl_weggefallene_primzahlen, start_primzahl, end_primzahl) zurück.
    """
    if target_sum == 0:
        return (0, None, None)
    if target_sum < 7:
        return None
    
    left = 0
    n = len(PREFIX_SUMS) - 1
    for right in range(1, n + 1):
        while left < right and PREFIX_SUMS[right] - PREFIX_SUMS[left] > target_sum:
            left += 1
        if left < right and PREFIX_SUMS[right] - PREFIX_SUMS[left] == target_sum:
            return (left, CHAIN_PRIMES[left], CHAIN_PRIMES[right - 1])
    return None

def adapt_step(gap):
    """
    Passt Zwillingsmittelpunkt und weggefallene Primzahlen automatisch an den Abstand an.
    Priorisiert möglichst wenige weggefallene Primzahlen (wie in deiner Regel).
    """
    best_solution = None
    for tc in TWIN_CENTERS:
        if tc > gap:
            break
        rem = gap - tc
        res = find_chain(rem)
        if res is not None:
            dropped, p_start, p_end = res
            # Wir bevorzugen die Lösung mit den wenigsten weggefallenen Primzahlen
            if best_solution is None or dropped < best_solution[1]:
                best_solution = (tc, dropped, p_start, p_end)
                if dropped == 0:  # Perfekter Treffer ohne Rausfallen -> sofort nehmen!
                    break
    return best_solution

# =====================================================================
# 2. SEGMENTIERTE VIERLINGS-SUCHE & AUTOMATISCHE ANPASSUNG
# =====================================================================
def run_analysis(limit):
    start_time = time.time()
    base_primes = simple_sieve(int(math.isqrt(limit)) + 100)
    
    # Start bei Vierling 3 (101, 103, 107, 109 -> Mittelpunkt 105, dein Wert 108)
    prev_val = 108
    total_quads = 2  # V1 (5..13) und V2 (11..19) liegen vor 108
    hits = 0
    misses = 0
    
    tc_counter = Counter()
    dropped_counter = Counter()
    max_gap = 0
    max_gap_info = None
    first_miss = None

    print(f"Starte Berechnung bis {limit:,}...\n".replace(",", "."))

    for low in range(100, limit + 1, BLOCK_SIZE):
        high = min(low + BLOCK_SIZE + 10, limit + 10)
        size = high - low
        segment = bytearray(b'\x01') * size
        
        for p in base_primes:
            if p * p >= high:
                break
            start = max(p * p, ((low + p - 1) // p) * p)
            segment[start - low : size : p] = b'\x00' * len(range(start - low, size, p))
            
        # Vierlinge (p, p+2, p+6, p+8) im aktuellen Block prüfen
        end_idx = min(BLOCK_SIZE, limit - low + 1)
        for i in range(end_idx):
            if segment[i] and segment[i+2] and segment[i+6] and segment[i+8]:
                p = low + i
                if p < 101:
                    continue
                total_quads += 1
                curr_val = (p + 4) + 3  # Mittelpunkt + 3 (dein Muster: 108, 198, 828...)
                
                if curr_val == prev_val:
                    continue  # Startpunkt 108
                
                gap = curr_val - prev_val
                if gap > max_gap:
                    max_gap = gap
                    max_gap_info = (prev_val, curr_val)
                
                adaptation = adapt_step(gap)
                if adaptation:
                    hits += 1
                    tc, dropped, p_start, p_end = adaptation
                    tc_counter[tc] += 1
                    dropped_counter[dropped] += 1
                    
                    # Die ersten 12 Schritte live ausgeben
                    if hits <= 12:
                        print(f"V{total_quads-1} -> V{total_quads} ({prev_val} -> {curr_val}, Abstand {gap}): "
                              f"Mittelpunkt +{tc} | {dropped} raus (Kette: {p_start}..{p_end})")
                else:
                    misses += 1
                    if first_miss is None:
                        first_miss = (total_quads, prev_val, curr_val, gap)
                
                prev_val = curr_val

    elapsed = time.time() - start_time

    # =====================================================================
    # 3. ZUSAMMENFASSUNG AUSGEBEN
    # =====================================================================
    print("\n" + "="*65)
    print(f"ZUSAMMENFASSUNG BIS {limit:,}".replace(",", "."))
    print("="*65)
    print(f"Rechendauer:                  {elapsed:.2f} Sekunden")
    print(f"Gefundene Vierlinge gesamt:   {total_quads:,}".replace(",", "."))
    print(f"Erfolgreiche Übergänge:       {hits:,} / {hits + misses:,} ({hits/(hits+misses)*100:.4f} %)".replace(",", "."))
    print(f"Fehlversuche (Lücken):        {misses}")
    if first_miss:
        print(f"Erster Aussetzer bei:         V{first_miss[0]} ({first_miss[1]} -> {first_miss[2]}, Abstand {first_miss[3]})")
    if max_gap_info:
        print(f"Größter überbrückter Abstand: {max_gap:,} ({max_gap_info[0]:,} -> {max_gap_info[1]:,})".replace(",", "."))
    
    print("\n--- Top 5 genutzte Zwillingsmittelpunkte ---")
    for tc, count in tc_counter.most_common(5):
        print(f"  Mittelpunkt +{tc:<4} -> {count:,} mal genutzt".replace(",", "."))
        
    print("\n--- Häufigkeit weggefallener Primzahlen (vorne) ---")
    for dropped, count in sorted(dropped_counter.items())[:8]:
        label = "keine raus (Start ab 7)" if dropped == 0 else f"{dropped} Primzahlen raus"
        print(f"  {label:<25} -> {count:,} mal".replace(",", "."))

if __name__ == "__main__":
    run_analysis(LIMIT)
