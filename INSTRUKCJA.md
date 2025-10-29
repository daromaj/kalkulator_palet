# Instrukcja Obsługi - Kalkulator Palet

## 🚀 Szybki start (3 kroki!)

### 1️⃣ Otwórz plik Excel
- Otwórz **[kalkulator_palet.xlsx](kalkulator_palet.xlsx)** w Excel lub LibreOffice

### 2️⃣ Wprowadź dane
- Znajdź sekcję **"DANE WEJŚCIOWE"** (zielone tło)
- Wpisz ilości w komórki B18-B20:
  - **B18**: Ilość kartonów paletowych
  - **B19**: Ilość kartonów półpaletowych
  - **B20**: Ilość kartonów małych

### 3️⃣ Zobacz wyniki!
- Excel automatycznie obliczy wyniki
- Sprawdź sekcję **"WYNIK KOŃCOWY"** - zobaczysz łączną liczbę palet
- Poniżej znajdziesz szczegółowy opis rozkładu

---

## 📊 Przykład krok po kroku

### Przykład: 6 + 8 + 13 kartonów

**1. Otwórz Excel**

**2. Wprowadź dane:**
```
B18 = 6   (kartony paletowe)
B19 = 8   (kartony półpaletowe)
B20 = 13  (kartony małe)
```

**3. Wynik:**
```
ŁĄCZNA LICZBA PALET: 4

Szczegóły:
• 1 pełna paleta: Paletowe (po 4 szt.)
• 1 pełna paleta: Półpaletowe (po 6 szt.)
• 1 pełna paleta: Małe (po 12 szt.)

Pozostałe:
  - Paletowe: 2 szt. (2 warstwy, 90 cm)
  - Półpaletowe: 2 szt. (1 warstwa, 55 cm)
  - Małe: 1 szt. (1 warstwa, 55 cm)

• 1 dodatkowa paleta
  ✓ Wszystkie pozostałe na 1 palecie mieszanej (wys: 215 cm)
```

---

## 🎨 Kolorowy przewodnik

### 🟨 ŻÓŁTE pola = Konfiguracja
- Możesz edytować jeśli potrzebujesz
- Domyślne wartości są już ustawione
- **Najważniejsze:**
  - Wysokość palety: 15 cm
  - Max wysokość: 220 cm
  - Parametry kartonów (wymiary, ile na warstwie, max na palecie)

### 🟩 ZIELONE pola = Twoje dane
- **TU WPROWADZASZ ILOŚCI KARTONÓW**
- Tylko 3 komórki do wypełnienia (B18-B20)
- Wpisz liczby całkowite (np. 6, 8, 13)

### 🟦 NIEBIESKIE pola = Wyniki
- Nie edytuj tych pól!
- Excel automatycznie oblicza wartości
- Pokazują:
  - Ile pełnych palet każdego typu
  - Ile kartonów pozostało
  - Czy pozostałe zmieszczą się na 1 palecie
  - Łączną liczbę palet

---

## 🔧 Zaawansowane: Zmiana parametrów

### Jeśli chcesz zmienić wymiary kartonów:

**1. Edytuj wymiary** (komórki B11-D13):
- Długość, Szerokość, Wysokość każdego typu kartonu

**2. Przelicz wartości "Na warstwie"**:
- Karton paletowy (E11): ile zmieści się na powierzchni 120×80 cm
- Karton półpaletowy (E12): ile zmieści się obok siebie
- Karton mały (E13): ile zmieści się obok siebie

**3. Przelicz wartości "Max na palecie"**:
- Ile warstw się zmieści (wysokość) × ile na warstwie
- Przykład: 3 warstwy × 4 szt/warstwa = 12 szt max

**4. Gotowe!** Excel zaktualizuje wszystkie obliczenia

---

## ❓ Najczęstsze pytania

### Q: Czy mogę zmienić wymiary palety?
**A:** Tak! Edytuj wartości w sekcji KONFIGURACJA PALETY (komórki B4-B7). Pamiętaj żeby zaktualizować również wartości "Max na palecie".

### Q: Dlaczego wartości "Na warstwie" i "Max na palecie" nie zmieniają się automatycznie?
**A:** To świadoma decyzja projektowa. Formuły automatyczne nie działały we wszystkich wersjach Excel. Teraz możesz je edytować ręcznie - jest to prostsze i bardziej niezawodne.

### Q: Co jeśli mam więcej niż 3 typy kartonów?
**A:** Możesz:
1. Dodać nowe wiersze i formuły (wymaga znajomości Excel)
2. Użyć skryptu Python ([algorytm_3d.py](algorytm_3d.py))
3. Liczyć każdy dodatkowy typ osobno

### Q: Czy Excel optymalnie układa kartony?
**A:** Excel używa uproszczonego algorytmu MVP, który działa w większości przypadków. Dla idealnej optymalizacji 3D użyj [algorytm_3d.py](algorytm_3d.py).

### Q: Wynik wydaje się niepoprawny. Co robić?
**A:** Sprawdź:
1. Czy wprowadzone wartości są liczbami (nie tekstem)
2. Czy wartości "Na warstwie" i "Max na palecie" są poprawne dla wymiarów kartonów
3. Czy wysokości się zgadzają (paleta + warstwy <= 220 cm)

---

## 📞 Pomoc

### Potrzebujesz pomocy?

1. **Przeczytaj** [README.md](README.md) - pełna dokumentacja
2. **Zobacz** [wymagania.txt](wymagania.txt) - oryginalne wymagania
3. **Uruchom** [test.py](test.py) - przykłady i testy

### Chcesz więcej?

- **Pełny algorytm 3D**: uruchom `python algorytm_3d.py`
- **Nowy Excel**: uruchom `python generator.py`

---

## 💾 Zapisywanie i udostępnianie

### Zapisz swoją konfigurację:
```
Plik → Zapisz jako → "kalkulator_palet_MOJA_FIRMA.xlsx"
```

### Udostępnij innym:
- Po prostu wyślij plik .xlsx
- Nie potrzebują Pythona ani żadnych dodatkowych programów
- Działa w Excel i LibreOffice

---

## ✅ Checklist przed pierwszym użyciem

- [ ] Otworzyłem plik kalkulator_palet.xlsx
- [ ] Widzę kolorowe sekcje (żółte, zielone, niebieskie)
- [ ] Znalazłem sekcję DANE WEJŚCIOWE (zielone pola)
- [ ] Wprowadzam liczby w komórki B18-B20
- [ ] Widzę automatyczne wyniki w sekcji WYNIK KOŃCOWY
- [ ] Rozumiem szczegółowy opis poniżej

**Gotowe! Możesz korzystać z kalkulatora!** 🎉
