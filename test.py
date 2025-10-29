#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test finalnej wersji - symulacja obliczeń
"""

print("=" * 70)
print("TEST FINALNEJ WERSJI KALKULATORA")
print("=" * 70)
print("\nDane testowe: 6 paletowych + 8 półpaletowych + 13 małych")
print("Oczekiwany wynik: 4 palety\n")

# Konfiguracja
pal_dl = 120
pal_sz = 80
pal_wys = 15
max_wys = 220

# Kartony: [nazwa, dł, szer, wys]
kartony = [
    ['Paletowy', 120, 80, 45],
    ['Półpaletowy', 60, 80, 55],
    ['Mały', 60, 40, 55]
]

# Ilości wejściowe
ilosci = [6, 8, 13]

print("OBLICZENIA AUTOMATYCZNE:")
print("=" * 70)

# Oblicz ile na warstwie i max na palecie
print("\n1. ILE KARTONÓW NA WARSTWIE (na podstawie wymiarów):")
na_warstwie = []
max_paleta = []

for k in kartony:
    # Opcja A: układanie wzdłuż (dl_k || dl_p)
    opcja_a = (pal_dl // k[1]) * (pal_sz // k[2])

    # Opcja B: układanie w poprzek (dl_k || sz_p)
    opcja_b = (pal_dl // k[2]) * (pal_sz // k[1])

    # Wybierz max
    na_w = max(opcja_a, opcja_b)
    na_warstwie.append(na_w)

    # Ile warstw się zmieści
    ile_warstw = (max_wys - pal_wys) // k[3]
    max_p = ile_warstw * na_w
    max_paleta.append(max_p)

    print(f"   {k[0]:15} → {na_w} szt/warstwę "
          f"(opcja A: {opcja_a}, opcja B: {opcja_b}) "
          f"→ max {max_p} na palecie ({ile_warstw} warstw)")

# Pełne palety
print("\n2. PEŁNE PALETY JEDNORODNE:")
pelne = []
pozostale = []

for i, k in enumerate(kartony):
    p = ilosci[i] // max_paleta[i]
    pelne.append(p)
    uzyto = p * max_paleta[i]
    poz = ilosci[i] - uzyto
    pozostale.append(poz)
    print(f"   {k[0]:15} → {p} pełnych palet, użyto {uzyto}, pozostało {poz}")

# Analiza pozostałych
print("\n3. ANALIZA POZOSTAŁYCH (WARSTWY):")
warstw_pozost = []
wys_warstw = []

for i, k in enumerate(kartony):
    if pozostale[i] > 0:
        import math
        warstw = math.ceil(pozostale[i] / na_warstwie[i])
        warstw_pozost.append(warstw)
        wys = warstw * k[3]
        wys_warstw.append(wys)
        print(f"   {k[0]:15} → {pozostale[i]} szt. = {warstw} warstw × {k[3]} cm = {wys} cm")
    else:
        warstw_pozost.append(0)
        wys_warstw.append(0)

suma_wys_pozost = sum(wys_warstw)
wys_z_paleta = suma_wys_pozost + pal_wys

print(f"\n   Łączna wys. wszystkich warstw: {suma_wys_pozost} cm")
print(f"   Wysokość z paletą: {wys_z_paleta} cm")
print(f"   Limit: {max_wys} cm")
print(f"   Zmieszczą się na 1 palecie? {'✓ TAK' if wys_z_paleta <= max_wys else '✗ NIE'}")

# Dodatkowe palety
if sum(pozostale) == 0:
    dodatkowe = 0
elif wys_z_paleta <= max_wys:
    dodatkowe = 1
else:
    dodatkowe = sum(1 for p in pozostale if p > 0)

print(f"\n   Dodatkowe palety potrzebne: {dodatkowe}")

# WYNIK
print("\n" + "=" * 70)
print("WYNIK KOŃCOWY:")
print("=" * 70)
total = sum(pelne) + dodatkowe
print(f"   ŁĄCZNA LICZBA PALET: {total}")

print("\n" + "=" * 70)
print("WERYFIKACJA:")
print("=" * 70)
print(f"   Oczekiwany wynik: 4 palety")
print(f"   Obliczony wynik: {total} palety")

if total == 4:
    print("   ✅ SUKCES! Algorytm działa idealnie!")
else:
    print(f"   ⚠️  Otrzymano {total} zamiast 4")

print("\n" + "=" * 70)
print("SZCZEGÓŁY:")
print("=" * 70)
for i, k in enumerate(kartony):
    if pelne[i] > 0:
        print(f"   • {pelne[i]} pełnych palet: {k[0]} (po {max_paleta[i]} szt.)")

if sum(pozostale) > 0:
    print(f"\n   Pozostałe kartony:")
    for i, k in enumerate(kartony):
        if pozostale[i] > 0:
            print(f"     - {k[0]}: {pozostale[i]} szt. → {warstw_pozost[i]} warstw ({wys_warstw[i]} cm)")

    if dodatkowe == 1 and wys_z_paleta <= max_wys:
        print(f"\n   • 1 paleta mieszana dla wszystkich pozostałych")
        print(f"     Wysokość: {wys_z_paleta} cm (limit: {max_wys} cm) ✓")

print(f"\n📁 Plik: kalkulator_palet_final.xlsx")
print(f"   Wprowadź dane w zielonych polach i zobacz automatyczne obliczenia!")
