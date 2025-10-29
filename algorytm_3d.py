#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Algorytm 3D bin packing dla palet z kartonami
Uwzględnia układanie kartonów w warstwach na powierzchni palety
"""

from dataclasses import dataclass
from typing import List, Tuple, Optional


@dataclass
class Karton:
    """Typ kartonu"""
    nazwa: str
    dlugosc: int
    szerokosc: int
    wysokosc: int
    na_warstwe: int  # ile kartonów mieści się obok siebie w jednej warstwie
    pojemnosc_pelna: int  # ile max na pełnej palecie


@dataclass
class Warstwa:
    """Warstwa kartonów na palecie"""
    typ: int  # 0=paletowy, 1=półpaletowy, 2=mały
    ilosc: int  # ile kartonów w tej warstwie
    wysokosc: int  # wysokość warstwy w cm


@dataclass
class Paleta:
    """Paleta z warstwami kartonów"""
    numer: int
    warstwy: List[Warstwa]

    def wysokosc_calkowita(self, wysokosc_palety: int) -> int:
        """Oblicza całkowitą wysokość palety"""
        return wysokosc_palety + sum(w.wysokosc for w in self.warstwy)

    def ile_kartonow(self, typ: int) -> int:
        """Ile kartonów danego typu jest na palecie"""
        return sum(w.ilosc for w in self.warstwy if w.typ == typ)

    def opis(self, kartony: List[Karton]) -> str:
        """Tekstowy opis palety"""
        liczniki = [0, 0, 0]
        for w in self.warstwy:
            liczniki[w.typ] += w.ilosc

        czesci = []
        for typ, ilosc in enumerate(liczniki):
            if ilosc > 0:
                czesci.append(f"{ilosc}×{kartony[typ].nazwa}")

        return ", ".join(czesci) if czesci else "pusta"


def optymalizuj_palety(
    ilosc_paletowe: int,
    ilosc_polpaletowe: int,
    ilosc_male: int,
    wysokosc_palety: int = 15,
    max_wysokosc: int = 220
) -> Tuple[List[Paleta], str]:
    """
    Algorytm optymalizacji palet

    Strategia:
    1. Zapełnij pełne palety każdym typem
    2. Dla pozostałych spróbuj różnych kombinacji warstw
    3. Minimalizuj liczbę palet
    """

    # Definicje kartonów
    kartony = [
        Karton("paletowy", 120, 80, 45, 1, 4),      # 1 na warstwę, max 4
        Karton("półpaletowy", 60, 80, 55, 2, 6),    # 2 na warstwę, max 6
        Karton("mały", 60, 40, 55, 4, 12)           # 4 na warstwę, max 12
    ]

    palety = []
    nr_palety = 1

    # Śledź pozostałe kartony
    pozostale = [ilosc_paletowe, ilosc_polpaletowe, ilosc_male]

    # KROK 1: Pełne palety każdego typu
    for typ in range(3):
        pelne = pozostale[typ] // kartony[typ].pojemnosc_pelna

        for _ in range(pelne):
            # Utwórz warstwy dla pełnej palety
            warstwy = []
            kartony_do_ulozenia = kartony[typ].pojemnosc_pelna

            while kartony_do_ulozenia > 0:
                na_warstwe = min(kartony[typ].na_warstwe, kartony_do_ulozenia)
                warstwy.append(Warstwa(typ, na_warstwe, kartony[typ].wysokosc))
                kartony_do_ulozenia -= na_warstwe

            palety.append(Paleta(nr_palety, warstwy))
            nr_palety += 1
            pozostale[typ] -= kartony[typ].pojemnosc_pelna

    # KROK 2: Dla pozostałych kartonów próbuj optymalnie upakować
    # Strategia: próbuj różnych kombinacji warstw

    while sum(pozostale) > 0:
        paleta = Paleta(nr_palety, [])
        wysokosc_dostepna = max_wysokosc - wysokosc_palety

        # Próbuj dodawać warstwy różnych typów
        dodano_cos = False

        # Priorytet: największe kartony najpierw (żeby zająć przestrzeń efektywnie)
        for typ in [0, 1, 2]:  # paletowy, półpaletowy, mały
            while pozostale[typ] > 0:
                # Ile kartonów możemy dać w jednej warstwie?
                na_warstwe = min(kartony[typ].na_warstwe, pozostale[typ])

                # Czy warstwa się zmieści?
                if wysokosc_dostepna >= kartony[typ].wysokosc:
                    paleta.warstwy.append(Warstwa(typ, na_warstwe, kartony[typ].wysokosc))
                    pozostale[typ] -= na_warstwe
                    wysokosc_dostepna -= kartony[typ].wysokosc
                    dodano_cos = True
                else:
                    break  # Ta warstwa już się nie zmieści

        if dodano_cos:
            palety.append(paleta)
            nr_palety += 1
        else:
            # Coś poszło nie tak - nie można nic dodać
            break

    # Generuj opis
    opis_parts = []
    opis_parts.append(f"Łączna liczba palet: {len(palety)}")
    opis_parts.append("")

    # Pełne palety
    pelne_info = []
    for typ in range(3):
        count = sum(1 for p in palety
                   if len([w for w in p.warstwy if w.typ != typ]) == 0  # tylko ten typ
                   and p.ile_kartonow(typ) == kartony[typ].pojemnosc_pelna)  # pełna
        if count > 0:
            pelne_info.append(f"  • {count} pełnych palet: {kartony[typ].nazwa} (po {kartony[typ].pojemnosc_pelna} szt.)")

    if pelne_info:
        opis_parts.append("Pełne palety jednorodne:")
        opis_parts.extend(pelne_info)
        opis_parts.append("")

    # Palety mieszane
    mieszane = [p for p in palety if len(set(w.typ for w in p.warstwy)) > 1]
    if mieszane:
        opis_parts.append("Palety mieszane:")
        for p in mieszane:
            wys = p.wysokosc_calkowita(wysokosc_palety)
            opis_parts.append(f"  • Paleta {p.numer}: {p.opis(kartony)} (wys: {wys} cm)")
        opis_parts.append("")

    # Niepełne palety jednorodne
    niepelne = [p for p in palety
                if len(set(w.typ for w in p.warstwy)) == 1  # tylko jeden typ
                and p.ile_kartonow(list(set(w.typ for w in p.warstwy))[0]) < kartony[list(set(w.typ for w in p.warstwy))[0]].pojemnosc_pelna]

    if niepelne:
        opis_parts.append("Palety niepełne (jednorodne):")
        for p in niepelne:
            wys = p.wysokosc_calkowita(wysokosc_palety)
            opis_parts.append(f"  • Paleta {p.numer}: {p.opis(kartony)} (wys: {wys} cm)")

    return palety, "\n".join(opis_parts), kartony


def test_algorytm():
    """Test z przykładem z wymagań"""
    print("=" * 60)
    print("TEST: 6 paletowych + 8 półpaletowych + 13 małych")
    print("Oczekiwany wynik: 4 palety")
    print("=" * 60)

    palety, opis, kartony = optymalizuj_palety(6, 8, 13)

    print(f"\n{opis}\n")

    print("=" * 60)
    print("SZCZEGÓŁOWY ROZKŁAD:")
    print("=" * 60)

    for p in palety:
        print(f"\nPaleta {p.numer}:")
        print(f"  Warstwy ({len(p.warstwy)}):")
        for i, w in enumerate(p.warstwy, 1):
            print(f"    {i}. {w.ilosc}× {kartony[w.typ].nazwa} (wys: {w.wysokosc} cm)")
        print(f"  Wysokość całkowita: {p.wysokosc_calkowita(15)} cm")
        print(f"  Zawartość: {p.opis(kartony)}")

    # Weryfikacja
    total = [0, 0, 0]
    for p in palety:
        for typ in range(3):
            total[typ] += p.ile_kartonow(typ)

    print(f"\n{'=' * 60}")
    print("WERYFIKACJA:")
    print(f"{'=' * 60}")
    print(f"Kartony paletowe: {total[0]} (wymagane: 6) {'✓' if total[0] == 6 else '✗'}")
    print(f"Kartony półpaletowe: {total[1]} (wymagane: 8) {'✓' if total[1] == 8 else '✗'}")
    print(f"Kartony małe: {total[2]} (wymagane: 13) {'✓' if total[2] == 13 else '✗'}")
    print(f"Liczba palet: {len(palety)} (oczekiwane: 4) {'✓' if len(palety) == 4 else '✗'}")


if __name__ == "__main__":
    test_algorytm()
