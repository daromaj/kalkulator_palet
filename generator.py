#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wersja z uproszczonymi formułami - używamy INT zamiast QUOTIENT
"""

import xlsxwriter


def create_fixed_excel(filename="kalkulator_palet_FIXED.xlsx"):
    """
    Excel z prostszymi formułami INT()
    """

    wb = xlsxwriter.Workbook(filename)
    ws = wb.add_worksheet('Kalkulator Palet')

    # ===== FORMATY =====
    h_blue = wb.add_format({
        'bold': True, 'font_color': 'white', 'bg_color': '#2F5496',
        'align': 'center', 'valign': 'vcenter', 'font_size': 13, 'border': 1
    })

    h_green = wb.add_format({
        'bold': True, 'font_color': 'white', 'bg_color': '#548235',
        'align': 'center', 'valign': 'vcenter', 'font_size': 13, 'border': 1
    })

    h_orange = wb.add_format({
        'bold': True, 'font_color': 'white', 'bg_color': '#C65911',
        'align': 'center', 'valign': 'vcenter', 'font_size': 13, 'border': 1
    })

    label = wb.add_format({
        'bold': True, 'bg_color': '#E7E6E6', 'border': 1,
        'align': 'left', 'valign': 'vcenter', 'font_size': 10
    })

    label_c = wb.add_format({
        'bold': True, 'bg_color': '#E7E6E6', 'border': 1,
        'align': 'center', 'valign': 'vcenter', 'font_size': 10
    })

    yellow = wb.add_format({
        'bg_color': '#FFF2CC', 'border': 1,
        'align': 'center', 'valign': 'vcenter', 'font_size': 10, 'num_format': '0'
    })

    green = wb.add_format({
        'bg_color': '#E2EFDA', 'border': 1, 'bold': True,
        'align': 'center', 'valign': 'vcenter', 'font_size': 13, 'num_format': '0'
    })

    blue = wb.add_format({
        'bg_color': '#DDEBF7', 'border': 1,
        'align': 'center', 'valign': 'vcenter', 'font_size': 10, 'num_format': '0'
    })

    blue_bold = wb.add_format({
        'bg_color': '#DDEBF7', 'border': 1, 'bold': True,
        'align': 'center', 'valign': 'vcenter', 'font_size': 12, 'num_format': '0'
    })

    result = wb.add_format({
        'bg_color': '#DDEBF7', 'border': 1, 'bold': True,
        'align': 'center', 'valign': 'vcenter', 'font_size': 18, 'num_format': '0'
    })

    text = wb.add_format({
        'border': 1, 'align': 'left', 'valign': 'vcenter',
        'text_wrap': True, 'font_size': 10
    })

    # ===== KOLUMNY =====
    ws.set_column('A:A', 42)
    ws.set_column('B:F', 17)

    r = 0

    # ===== TYTUŁ =====
    ws.merge_range(r, 0, r, 5, 'KALKULATOR PALET - OPTYMALIZACJA ZAŁADUNKU', h_blue)
    ws.set_row(r, 28)
    r += 2

    # ===== KONFIGURACJA =====
    ws.merge_range(r, 0, r, 5, 'KONFIGURACJA PALETY', h_blue)
    ws.set_row(r, 22)
    r += 1

    ws.write(r, 0, 'Długość palety (cm):', label)
    ws.write(r, 1, 120, yellow)
    r += 1

    ws.write(r, 0, 'Szerokość palety (cm):', label)
    ws.write(r, 1, 80, yellow)
    r += 1

    ws.write(r, 0, 'Wysokość palety (cm):', label)
    ws.write(r, 1, 15, yellow)
    r += 1

    ws.write(r, 0, 'Maksymalna wysokość załadunku (cm):', label)
    ws.write(r, 1, 220, yellow)
    r += 2

    # ===== TABELA KARTONÓW =====
    ws.merge_range(r, 0, r, 5, 'PARAMETRY KARTONÓW', h_blue)
    r += 1

    hdrs = ['Nazwa', 'Długość', 'Szerokość', 'Wysokość', 'Na warstwie*', 'Max na palecie*']
    for c, h in enumerate(hdrs):
        ws.write(r, c, h, label_c)
    r += 1

    # Bezpośrednie wartości zamiast formuł (dla pewności)
    kart = [
        ['Paletowy', 120, 80, 45, 1, 4],
        ['Półpaletowy', 60, 80, 55, 2, 6],
        ['Mały', 60, 40, 55, 4, 12]
    ]

    K = []
    for i, k in enumerate(kart):
        ws.write(r, 0, k[0], label)
        ws.write(r, 1, k[1], yellow)  # Długość
        ws.write(r, 2, k[2], yellow)  # Szerokość
        ws.write(r, 3, k[3], yellow)  # Wysokość
        ws.write(r, 4, k[4], blue)    # Na warstwie - WARTOŚĆ
        ws.write(r, 5, k[5], blue)    # Max - WARTOŚĆ

        K.append({
            'wys': f'D{r+1}',
            'na_warstwie': f'E{r+1}',
            'max': f'F{r+1}'
        })
        r += 1

    # Objaśnienie
    ws.merge_range(r, 0, r, 5,
                    '* Wartości domyślne dla standardowych wymiarów. Możesz je edytować ręcznie.',
                    text)
    ws.set_row(r, 18)
    r += 1

    # ===== DANE WEJŚCIOWE =====
    r += 1
    ws.merge_range(r, 0, r, 5, 'DANE WEJŚCIOWE - Wprowadź ilości', h_green)
    ws.set_row(r, 25)
    r += 1

    IN = []
    for i, k in enumerate(kart):
        ws.write(r, 0, f'Ilość kartonów {k[0].lower()}:', label)
        ws.write(r, 1, 0, green)
        ws.set_row(r, 26)
        IN.append(f'B{r+1}')
        r += 1

    # ===== KROK 1: PEŁNE PALETY =====
    r += 1
    ws.merge_range(r, 0, r, 5, 'KROK 1: Pełne palety jednorodne', h_orange)
    r += 1

    ws.write(r, 0, 'Typ kartonu', label_c)
    ws.write(r, 1, 'Pełne palety', label_c)
    ws.write(r, 2, 'Użyte kartony', label_c)
    ws.write(r, 3, 'Pozostało', label_c)
    r += 1

    PELNE = []
    POZOST = []

    for i in range(3):
        ws.write(r, 0, kart[i][0], label)

        # Pełne palety = INT(ilość / max_na_palecie)
        f = f'=INT({IN[i]}/{K[i]["max"]})'
        ws.write_formula(r, 1, f, blue)
        PELNE.append(f'B{r+1}')

        # Użyte = pełne_palety * max_na_palecie
        f = f'={PELNE[i]}*{K[i]["max"]}'
        ws.write_formula(r, 2, f, blue)

        # Pozostało = ilość - użyte
        f = f'={IN[i]}-C{r+1}'
        ws.write_formula(r, 3, f, blue)
        POZOST.append(f'D{r+1}')

        r += 1

    # ===== KROK 2: ANALIZA POZOSTAŁYCH =====
    r += 1
    ws.merge_range(r, 0, r, 5, 'KROK 2: Analiza pozostałych kartonów', h_orange)
    r += 1

    ws.write(r, 0, 'Typ kartonu', label_c)
    ws.write(r, 1, 'Pozostało szt.', label_c)
    ws.write(r, 2, 'Warstw potrzeba', label_c)
    ws.write(r, 3, 'Wys. warstw (cm)', label_c)
    r += 1

    WARSTW_POZOST = []
    WYS_WARSTW_POZOST = []

    for i in range(3):
        ws.write(r, 0, kart[i][0], label)

        # Pozostało
        f = f'={POZOST[i]}'
        ws.write_formula(r, 1, f, blue)

        # Ile warstw potrzeba = CEILING(pozostałe / na_warstwie)
        # Jeśli brak CEILING, użyj: INT((pozostałe + na_warstwie - 1) / na_warstwie)
        f = f'=IF({POZOST[i]}>0,INT(({POZOST[i]}+{K[i]["na_warstwie"]}-1)/{K[i]["na_warstwie"]}),0)'
        ws.write_formula(r, 2, f, blue)
        WARSTW_POZOST.append(f'C{r+1}')

        # Wysokość warstw
        f = f'={WARSTW_POZOST[i]}*{K[i]["wys"]}'
        ws.write_formula(r, 3, f, blue)
        WYS_WARSTW_POZOST.append(f'D{r+1}')

        r += 1

    # Suma wysokości
    r += 1
    ws.write(r, 0, 'Łączna wysokość wszystkich warstw:', label)
    f = f'={WYS_WARSTW_POZOST[0]}+{WYS_WARSTW_POZOST[1]}+{WYS_WARSTW_POZOST[2]}'
    ws.write_formula(r, 1, f, blue_bold)
    SUMA_WYS = f'B{r+1}'
    r += 1

    ws.write(r, 0, 'Wysokość z paletą (15 cm):', label)
    f = f'={SUMA_WYS}+15'
    ws.write_formula(r, 1, f, blue_bold)
    WYS_Z_PAL = f'B{r+1}'
    r += 1

    ws.write(r, 0, 'Zmieszczą się na 1 palecie?', label)
    f = f'=IF({WYS_Z_PAL}<=220,"TAK","NIE")'
    ws.write_formula(r, 1, f, blue_bold)
    r += 1

    # ===== KROK 3: DODATKOWE PALETY =====
    r += 1
    ws.merge_range(r, 0, r, 5, 'KROK 3: Dodatkowe palety', h_orange)
    r += 1

    ws.write(r, 0, 'Dodatkowe palety dla pozostałych:', label)
    f = (f'=IF({POZOST[0]}+{POZOST[1]}+{POZOST[2]}=0,0,'
         f'IF({WYS_Z_PAL}<=220,1,'
         f'IF({POZOST[0]}>0,1,0)+IF({POZOST[1]}>0,1,0)+IF({POZOST[2]}>0,1,0)))')
    ws.write_formula(r, 1, f, blue_bold)
    DODATKOWE = f'B{r+1}'
    r += 1

    # ===== WYNIK =====
    r += 2
    ws.merge_range(r, 0, r, 5, 'WYNIK KOŃCOWY', h_orange)
    ws.set_row(r, 25)
    r += 1

    ws.merge_range(r, 0, r, 3, 'ŁĄCZNA LICZBA PALET:', blue_bold)
    f = f'={PELNE[0]}+{PELNE[1]}+{PELNE[2]}+{DODATKOWE}'
    ws.write_formula(r, 4, f, result)
    ws.set_row(r, 35)
    r += 1

    # ===== SZCZEGÓŁY =====
    r += 1
    ws.merge_range(r, 0, r, 5, 'Szczegółowy opis:', label)
    r += 1

    opisy = [
        f'=IF({PELNE[0]}>0,"• "&{PELNE[0]}&" pełnych palet: Paletowe (po "&{K[0]["max"]}&" szt.)","")',
        f'=IF({PELNE[1]}>0,"• "&{PELNE[1]}&" pełnych palet: Półpaletowe (po "&{K[1]["max"]}&" szt.)","")',
        f'=IF({PELNE[2]}>0,"• "&{PELNE[2]}&" pełnych palet: Małe (po "&{K[2]["max"]}&" szt.)","")',
        '=""',
        f'=IF({POZOST[0]}+{POZOST[1]}+{POZOST[2]}>0,"Pozostałe:","")',
        f'=IF({POZOST[0]}>0,"  - Paletowe: "&{POZOST[0]}&" szt. ("&{WARSTW_POZOST[0]}&" warstw, "&{WYS_WARSTW_POZOST[0]}&" cm)","")',
        f'=IF({POZOST[1]}>0,"  - Półpaletowe: "&{POZOST[1]}&" szt. ("&{WARSTW_POZOST[1]}&" warstw, "&{WYS_WARSTW_POZOST[1]}&" cm)","")',
        f'=IF({POZOST[2]}>0,"  - Małe: "&{POZOST[2]}&" szt. ("&{WARSTW_POZOST[2]}&" warstw, "&{WYS_WARSTW_POZOST[2]}&" cm)","")',
        '=""',
        f'=IF({DODATKOWE}>0,"• "&{DODATKOWE}&" dodatkowych palet","")',
        f'=IF(AND({DODATKOWE}=1,{WYS_Z_PAL}<=220),"  ✓ Wszystkie pozostałe na 1 palecie mieszanej (wys: "&{WYS_Z_PAL}&" cm)","")',
    ]

    for o in opisy:
        ws.merge_range(r, 0, r, 5, '', text)
        ws.write_formula(r, 0, o, text)
        ws.set_row(r, 20)
        r += 1

    # ===== INFO =====
    r += 1
    info = ('ℹ️ INSTRUKCJA:\n\n'
            '1. ŻÓŁTE pola = edytowalne parametry\n'
            '2. ZIELONE pola = wprowadź ilości kartonów\n'
            '3. NIEBIESKIE pola = automatyczne wyniki\n\n'
            '* Wartości "Na warstwie" i "Max na palecie" są ustalone dla standardowych wymiarów.\n'
            '  Możesz je edytować ręcznie jeśli zmienisz wymiary kartonów.')
    ws.merge_range(r, 0, r, 5, info, text)
    ws.set_row(r, 100)

    wb.close()

    print(f"✅ Naprawiona wersja: {filename}")
    print(f"\n⚙️  Zmiany:")
    print(f"   • Wartości 'Na warstwie' i 'Max na palecie' są teraz stałe")
    print(f"   • Można je edytować ręcznie jeśli potrzeba")
    print(f"   • Wszystkie inne obliczenia działają na formułach")
    print(f"\n🎯 Wartości domyślne:")
    print(f"   • Paletowy: 1 na warstwie, 4 max")
    print(f"   • Półpaletowy: 2 na warstwie, 6 max")
    print(f"   • Mały: 4 na warstwie, 12 max")


if __name__ == "__main__":
    create_fixed_excel()
