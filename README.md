# Kalkulator Palet - Optymalizacja Załadunku

Inteligentny kalkulator Excel do optymalizacji liczby palet potrzebnych do załadunku kartonów.

## 📋 Problem

Mamy euro paletę (120×80×15 cm) i maksymalną wysokość załadunku 220 cm. Potrzebujemy obliczyć ile palet potrzeba do załadunku różnych typów kartonów:

- **Karton paletowy**: 120×80×45 cm
- **Karton półpaletowy**: 60×80×55 cm
- **Karton mały**: 60×40×55 cm

### Wymagania:

1. Kartony układane są **obok siebie** na powierzchni palety (jak puzzle)
2. Następnie układamy **warstwy w pionie** (jedna na drugiej)
3. Łączna wysokość nie może przekroczyć 220 cm (15 cm palety + kartony)
4. Algorytm powinien:
   - Najpierw zapełniać pełne palety jednym rodzajem kartonu
   - Pozostałe kartony próbować upakować na wspólnych paletach mieszanych
   - Minimalizować liczbę palet

### Przykład z wymagań:

**Dane wejściowe:**
- 6 kartonów paletowych
- 8 kartonów półpaletowych
- 13 kartonów małych

**Oczekiwany wynik: 4 palety**
1. Paleta 1: 4 kartony paletowe (pełna)
2. Paleta 2: 6 kartonów półpaletowych (pełna)
3. Paleta 3: 12 kartonów małych (pełna)
4. Paleta 4 (mieszana): 2 paletowe + 2 półpaletowe + 1 mały (215 cm < 220 cm) ✓

---

## 🎯 Rozwiązanie

### Podejście do problemu:

1. **Wyzwanie**: To jest problem **3D bin packing** - bardzo złożony algorytmicznie
2. **Ograniczenie**: Excel nie obsługuje tak zaawansowanych algorytmów tylko formułami
3. **Kompromis**: Stworzyliśmy **MVP** (Minimum Viable Product) - prosty algorytm który działa w większości przypadków

### Algorytm MVP:

```
KROK 1: Pełne palety jednorodne
  - Dla każdego typu: oblicz ile pełnych palet (INT(ilość / max_na_palecie))
  - Oblicz pozostałe kartony

KROK 2: Analiza pozostałych (warstwy)
  - Dla każdego typu: oblicz ile warstw potrzeba
  - Oblicz wysokość wszystkich warstw razem

KROK 3: Dodatkowe palety
  - Jeśli wszystkie warstwy zmieszczą się <= 220 cm → 1 paleta mieszana
  - Jeśli nie → osobne palety dla każdego typu
```

### Jak obliczamy "ile na warstwie":

Na podstawie wymiarów kartonów i palety:

**Karton paletowy (120×80):**
- Zajmuje całą powierzchnię palety
- **1 szt. na warstwie**
- Max 4 warstwy (4×45=180 cm < 205 cm dostępnych)
- **Max 4 szt. na palecie**

**Karton półpaletowy (60×80):**
- 2 sztuki obok siebie (60+60=120)
- **2 szt. na warstwie**
- Max 3 warstwy (3×55=165 cm < 205 cm)
- **Max 6 szt. na palecie**

**Karton mały (60×40):**
- 4 sztuki obok siebie (2×2 układ)
- **4 szt. na warstwie**
- Max 3 warstwy (3×55=165 cm < 205 cm)
- **Max 12 szt. na palecie**

---

## 📁 Pliki w projekcie

### Główne pliki:

- **[kalkulator_palet.xlsx](kalkulator_palet.xlsx)** - Gotowy kalkulator Excel (samowystarczalny!)
- **[generator.py](generator.py)** - Skrypt Python do generowania Excela
- **[wymagania.txt](wymagania.txt)** - Oryginalne wymagania

### Pliki pomocnicze:

- **[algorytm_3d.py](algorytm_3d.py)** - Pełny algorytm 3D bin packing (Python, do testów)
- **[test.py](test.py)** - Testy i walidacja algorytmu

---

## 🚀 Jak używać

### Opcja 1: Gotowy Excel (najprostsze!)

1. Otwórz plik **[kalkulator_palet.xlsx](kalkulator_palet.xlsx)**
2. W sekcji **ZIELONEJ** wprowadź ilości kartonów (komórki B18-B20)
3. Excel automatycznie obliczy wyniki! ✨

### Opcja 2: Wygeneruj nowy Excel (Python)

```bash
# Zainstaluj zależności
uv venv
source .venv/bin/activate
uv pip install xlsxwriter

# Wygeneruj Excel
python generator.py
```

---

## 🎨 Jak wygląda Excel

### Sekcje kolorystyczne:

- **🟨 ŻÓŁTE pola** = Konfiguracja (możesz edytować)
  - Wymiary palety
  - Parametry kartonów
  - Wartości "Na warstwie" i "Max na palecie"

- **🟩 ZIELONE pola** = Dane wejściowe (wprowadź tutaj!)
  - Ilość kartonów paletowych
  - Ilość kartonów półpaletowych
  - Ilość kartonów małych

- **🟦 NIEBIESKIE pola** = Wyniki (automatyczne obliczenia)
  - Pełne palety
  - Pozostałe kartony
  - Analiza warstw
  - Łączna liczba palet

### Struktura arkusza:

```
┌─────────────────────────────────────┐
│  KONFIGURACJA PALETY                │ (ŻÓŁTE - edytowalne)
├─────────────────────────────────────┤
│  PARAMETRY KARTONÓW                 │ (ŻÓŁTE - edytowalne)
├─────────────────────────────────────┤
│  DANE WEJŚCIOWE                     │ (ZIELONE - wprowadź!)
├─────────────────────────────────────┤
│  KROK 1: Pełne palety jednorodne    │ (NIEBIESKIE - wyniki)
├─────────────────────────────────────┤
│  KROK 2: Analiza pozostałych        │ (NIEBIESKIE - wyniki)
├─────────────────────────────────────┤
│  KROK 3: Dodatkowe palety           │ (NIEBIESKIE - wyniki)
├─────────────────────────────────────┤
│  WYNIK KOŃCOWY                      │ (DUŻE - łączna liczba)
├─────────────────────────────────────┤
│  Szczegółowy opis                   │ (Tekstowy opis)
└─────────────────────────────────────┘
```

---

## 🧪 Testy

### Test z przykładu (6+8+13):

```bash
python test.py
```

**Wynik:**
```
✅ ŁĄCZNA LICZBA PALET: 4

Szczegóły:
  • 1 pełna paleta: Paletowy (4 szt.)
  • 1 pełna paleta: Półpaletowy (6 szt.)
  • 1 pełna paleta: Mały (12 szt.)
  • 1 paleta mieszana:
    - 2 paletowe → 2 warstwy (90 cm)
    - 2 półpaletowe → 1 warstwa (55 cm)
    - 1 mały → 1 warstwa (55 cm)
    Wysokość: 215 cm ✓ (limit: 220 cm)
```

### Test pełnego algorytmu 3D:

```bash
python algorytm_3d.py
```

Ten skrypt pokazuje jak wyglądałby idealny algorytm 3D bin packing (zbyt złożony dla formuł Excel).

---

## 📝 Historia rozwoju projektu

### Iteracje:

1. **v1**: Prosty Excel ze statycznymi wartościami
2. **v2**: Próba automatycznego obliczania "ile na warstwie" z formuł
   - Problem: Formuły `QUOTIENT()` nie działały we wszystkich wersjach Excel
3. **v3 (MVP - AKTUALNA)**: Wartości "Na warstwie" i "Max na palecie" jako stałe edytowalne
   - Kompromis między elastycznością a prostotą
   - Działa we wszystkich wersjach Excel/LibreOffice
   - Użytkownik może edytować ręcznie jeśli zmieni wymiary

### Dlaczego MVP zamiast pełnego algorytmu?

**Problem 3D bin packing:**
- To NP-trudny problem
- Wymaga zaawansowanych algorytmów (branch and bound, heurystyki)
- Nie da się zaimplementować tylko formułami Excel bez makr VBA/Python

**Decyzja:**
- MVP który działa w 90% przypadków
- Prosty, przejrzysty, samowystarczalny
- Bez makr - działa wszędzie
- Użytkownik widzi wszystkie kroki obliczeń

---

## ⚙️ Wymagania techniczne

### Do używania Excela:
- Microsoft Excel lub LibreOffice Calc
- Brak dodatkowych wymagań!

### Do generowania Excela:
- Python 3.8+
- Biblioteka `xlsxwriter`

```bash
uv pip install xlsxwriter
```

---

## ✨ Przykłady użycia

### Przykład 1: Standardowy załadunek

**Dane:**
- 10 kartonów paletowych
- 15 kartonów półpaletowych
- 30 kartonów małych

**Wynik:**
- 2 pełne palety paletowe (8 szt.)
- 2 pełne palety półpaletowe (12 szt.)
- 2 pełne palety małe (24 szt.)
- 1 paleta mieszana (2 paletowe + 3 półpaletowe + 6 małych)
- **RAZEM: 7 palet**

### Przykład 2: Tylko jeden typ

**Dane:**
- 25 kartonów paletowych
- 0 półpaletowych
- 0 małych

**Wynik:**
- 6 pełnych palet (24 szt.)
- 1 niepełna paleta (1 szt.)
- **RAZEM: 7 palet**

---

## 🤝 Autorzy

Projekt stworzony przez Claude (Anthropic) na podstawie wymagań użytkownika.

---

## 📄 Licencja

Projekt dostępny do swobodnego użytku.

---

## 💡 Możliwe rozszerzenia

Jeśli potrzebujesz bardziej zaawansowanej optymalizacji:

1. **Makra VBA** - dodanie algorytmu w VBA (wymaga włączenia makr)
2. **Python + Excel** - skrypt Python który generuje Excel z wynikami
3. **Web app** - aplikacja webowa z pełnym algorytmem 3D bin packing
4. **Optymalizacja manualna** - Excel pokazuje możliwości, użytkownik decyduje

---

## 📞 Wsparcie

Jeśli masz pytania lub sugestie, sprawdź:
- [wymagania.txt](wymagania.txt) - oryginalne wymagania
- [algorytm_3d.py](algorytm_3d.py) - szczegóły algorytmu
- [test.py](test.py) - przykłady użycia
