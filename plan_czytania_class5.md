# Plan Czytania — Class 5 (wersja do czytania wprost ze slajdów)

Ten plik pasuje **1:1** do nowej kopii prezentacji **`prezentacja_do_czytania.html`** (slajdy **12–15**, możesz otworzyć prosto od `prezentacja_do_czytania.html#slide-12`).

* **Nie musisz się niczego uczyć na pamięć** — każde zdanie angielskie poniżej jest **dokładnie napisane na slajdzie**.
* Oryginalne pliki (`prezentacja.html` i `plan_prezentacji_class5.md`) pozostały **nietknięte**.
* W nawiasach `[takich]` podaję opcjonalne pojedyncze słowa-łączniki (np. `[So,]`, `[Next,]`), które możesz dorzucić od siebie, żeby brzmiało jeszcze naturalniej.
* **Dopiski pod tytułem u góry** i **paski Takeaway na dole** są wplecione dokładnie w tych miejscach (czasem w połowie slajdu!), gdzie działają jak naturalne przejście między ramkami lub wykresami.
* Pod każdym zdaniem jest **dokładne tłumaczenie na polski**, żebyś wiedział, co mówisz.

---

## Mini-ściąga wymowy (tylko słowa, które faktycznie są na slajdach 12–15)

| Słowo na slajdzie | Jak przeczytać (prosto) |
|---|---|
| `Entropy` | *entropi* |
| `Margin` | *mardżyn* |
| `QBC` | po literach: *kju-bi-si* |
| `AULC` | po literach: *ej-ju-el-si* |
| `Hypothesis H1` | *hajpotesis ejcz-łan* |
| `binary` | *bajnari* |
| `confirm` / `confirmed` | *konferm* / *konfermd* |
| `spread` | *spred* (rozrzut / odchylenie) |
| `consistency` | *konsystensi* (powtarzalność) |
| `committee` | *komiti* (komitet) |
| `boundary` | *baundari* (granica decyzyjna) |
| `outlier` | *autlajer* (wartość odstająca / błąd) |
| `troponin` | *troponin* |
| `skew` | *skju* (skośność danych) |
| `ignores` | *ignors* |

---

## Jedno zdanie na start (opcjonalne, zanim zaczniesz czytać Slajd 12)

> **ENG:** *"Good morning. Today for Class 5, I am presenting my first Active Learning results."*  
> **PL:** *(Dzień dobry. Dzisiaj na Class 5 przedstawiam moje pierwsze wyniki Active Learning.)*

---

## SLAJD 12: First Active Learning Results: Testing Hypothesis H₁

**Kolejność czytania na ekranie:** Lewy boks → **Dopisek pod tytułem u góry (w połowie!)** → Prawy boks *(wskazując liczby w tabeli)* → Pasek Takeaway na dole.

### KROK 1 — Lewy fioletowy boks (`How I Ran the Experiment`)
> **Czytasz prosto z lewego boksu:**  
> *"[First,] I added three active methods to my Class 4 loop: Entropy Sampling, Margin Sampling, and QBC using three models — LogReg, Random Forest, and MLP."*  
> *(Najpierw dodałem trzy metody aktywne do mojej pętli z Class 4: Entropy Sampling, Margin Sampling i QBC z użyciem trzech modeli — LogReg, Random Forest i MLP.)*
>
> *"In binary classification, Entropy and Margin rank patients in the exact same order, which directly confirms Settles Section 3.1."*  
> *(W klasyfikacji binarnej Entropy i Margin ustawiają pacjentów w dokładnie tej samej kolejności, co bezpośrednio potwierdza sekcję 3.1 z pracy Settlesa.)*

### KROK 2 — W POŁOWIE SLAJDU: dopisek pod tytułem u góry *(dopełnienie o uczciwości porównania)*
> **Zerkasz pod tytuł na samej górze i czytasz:**  
> *"Every method starts from the same 20 patients and uses the same 330 test patients, so the comparison is completely fair."*  
> *(Każda metoda zaczyna od tych samych 20 pacjentów i używa tych samych 330 pacjentów testowych, więc porównanie jest w pełni uczciwe.)*

### KROK 3 — Prawy niebieski boks (`Main Result for Hypothesis H₁`) + wskaż liczby w tabeli
> **Czytasz prosto z prawego boksu (możesz pokazać kursorem `62`, `46`, `44` i czerwony wiersz `112` w tabeli pod spodem):**  
> *"[Now look at the table.] On Logistic Regression, Active Learning beats my hypothesis: Entropy and Margin save 47.5 percent of labels — 118 down to 62 — and QBC saves 61 percent, down to 46."*  
> *(Spójrzmy teraz na tabelę. Dla regresji logistycznej Active Learning przebija moją hipotezę: Entropy i Margin oszczędzają 47,5% etykiet — spadek ze 118 do 62 — a QBC oszczędza 61%, do 46.)*
>
> *"On Random Forest, Entropy and Margin save 24.1 percent — 58 down to 44 — which is below 30 percent. However, QBC fails and needs 112 labels — almost twice as many as Random."*  
> *(Dla Random Forest Entropy i Margin oszczędzają 24,1% — z 58 do 44 — czyli poniżej 30%. Natomiast QBC zawodzi i potrzebuje 112 etykiet — prawie dwa razy więcej niż losowanie.)*

### KROK 4 — Pasek Takeaway na dole *(podsumowanie slajdu)*
> **Czytasz z paska Takeaway:**  
> *"[So,] Active Learning wins strongly on LogReg, helps moderately on RF, and fails with QBC on RF."*  
> *(A więc Active Learning wyraźnie wygrywa na LogReg, umiarkowanie pomaga na RF i zawodzi z QBC na RF.)*

---

## SLAJD 13: Learning Curves: Random vs. Entropy, Margin & QBC

**Kolejność czytania na ekranie:** Dopisek pod tytułem u góry → Lewy niebieski boks *(patrząc na lewy wykres)* → Prawy zielony boks *(patrząc na prawy wykres)* → Pasek Takeaway na dole.

### KROK 1 — Dopisek pod tytułem u góry *(wprowadzenie do wykresów)*
> **Czytasz spod tytułu:**  
> *"Here we see test Macro F1 from 20 to 300 labels: solid lines are Active Learning, and the gray dashed line is passive Random Sampling."*  
> *(Tutaj widzimy testowe Macro F1 od 20 do 300 etykiet: linie ciągłe to Active Learning, a szara przerywana linia to pasywne losowe próbkowanie.)*

### KROK 2 — Lewy niebieski boks (`Left Chart: Logistic Regression Beats Full Data`)
> **Wskaż niebieską krzywą wysoko nad przerywaną linią `75.4%` i czytasz z lewego boksu:**  
> *"With Entropy and Margin, Logistic Regression climbs from 62.5 percent to 93.6 percent at 300 labels — that is 18.2 percent higher than training on all 989 rows, which gets 75.4 percent."*  
> *(Z Entropy i Margin regresja logistyczna rośnie z 62,5% do 93,6% przy 300 etykietach — to o 18,2% więcej niż trenowanie na wszystkich 989 wierszach, które daje 75,4%.)*
>
> *"QBC also beats Random and reaches 84.3 percent, though with larger spread across seeds."*  
> *(QBC też bije Random i dochodzi do 84,3%, choć ma większy rozrzut między seedami.)*

### KROK 3 — Prawy zielony boks (`Right Chart: Fast Ceiling vs. QBC Drop`)
> **Wskaż prawy wykres (niebieska linia na `97.5%` przy 100 i fioletowy dołek `88.8%`) i czytasz z prawego boksu:**  
> *"On Random Forest, Entropy and Margin hit 97.5 percent at just 100 labels, matching the full 989-row model with 90 percent fewer labels and 2.5 times lower spread."*  
> *(Na Random Forest Entropy i Margin trafiają 97,5% już przy 100 etykietach, dorównując pełnemu modelowi na 989 wierszach przy 90% mniejszej liczbie etykiet i 2,5 razy mniejszym rozrzucie.)*
>
> *"In contrast, the purple QBC line drops to 88.8 percent and stays below Random."*  
> *(Dla kontrastu, fioletowa linia QBC spada do 88,8% i zostaje poniżej losowania.)*

### KROK 4 — Pasek Takeaway na dole
> **Czytasz z paska Takeaway:**  
> *"[In short,] Entropy and Margin win on both models — beating full data on LogReg and matching it on RF in 100 labels."*  
> *(W skrócie: Entropy i Margin wygrywają na obu modelach — bijąc pełne dane na LogReg i dorównując im na RF w 100 etykietach.)*

---

## SLAJD 14: Hypothesis H₁ Verdict: Saved Labels & 5-Seed Consistency

**Kolejność czytania na ekranie:** Karta 1 *(lewy wykres)* → **Dopisek pod tytułem u góry (w połowie — przejście na prawy wykres!)** → Karta 2 → Karta 3 → Pasek Takeaway na dole.

### KROK 1 — Lewa zielona karta (`1. Confirmed on Logistic Regression`)
> **Wskaż słupki Logistic Regression na lewym wykresie i czytasz z karty 1:**  
> *"[On the left chart,] Hypothesis H1 is clearly confirmed here. Entropy and Margin save 47.5 percent of labels, QBC saves 61 percent, and both beat Random on all 5 out of 5 seeds."*  
> *(Na lewym wykresie hipoteza H1 jest wyraźnie potwierdzona. Entropy i Margin oszczędzają 47,5% etykiet, QBC oszczędza 61%, a obie metody biją Random na wszystkich 5 z 5 seedów.)*

### KROK 2 — W POŁOWIE SLAJDU: dopisek pod tytułem u góry *(idealne przejście na prawy wykres z kropkami!)*
> **Zerkasz pod tytuł i czytasz:**  
> *"To make sure these results are not seed luck, the right chart checks if each active method beats Random on the exact same 5 seeds."*  
> *(Żeby mieć pewność, że te wyniki nie są kwestią szczęśliwego losowania seeda, prawy wykres sprawdza, czy każda aktywna metoda bije Random na dokładnie tych samych 5 seedach.)*

### KROK 3 — Środkowa niebieska karta (`2. Smaller Gain on Random Forest`) i prawa czerwona karta (`3. Clear Negative Result for QBC`)
> **Czytasz z karty 2:**  
> *"On Random Forest, Entropy and Margin beat Random on 4 out of 5 seeds, but save only 24.1 percent. Because troponin is so strong, passive RF already learns fast."*  
> *(Dla Random Forest Entropy i Margin biją Random na 4 z 5 seedów, ale oszczędzają tylko 24,1%. Ponieważ troponina jest tak silna, pasywny RF i tak uczy się szybko.)*
>
> **Czytasz z karty 3 (wskaż czerwony słupek pod zerem na prawym wykresie):**  
> *"For Random Forest, QBC loses on all 5 seeds — 0 out of 5 wins, p equals 0.020 — and needs 112 labels instead of 58. This is a strong, consistent negative result."*  
> *(Dla Random Forest QBC przegrywa na wszystkich 5 seedach — 0 z 5 wygranych, p równe 0,020 — i potrzebuje 112 etykiet zamiast 58. To mocny, powtarzalny wynik negatywny.)*

### KROK 4 — Pasek Takeaway na dole
> **Czytasz z paska Takeaway:**  
> *"Across all 5 seeds, H1 holds on LogReg, is partial on Random Forest, and fails for QBC on RF."*  
> *(Na przestrzeni wszystkich 5 seedów H1 sprawdza się dla LogReg, częściowo dla Random Forest i nie sprawdza się dla QBC na RF.)*

---

## SLAJD 15: Why QBC Failed, Why LogReg Won & Plan for Class 6

**Kolejność czytania na ekranie:** Dopisek pod tytułem u góry → Karta 1 *(Panel 1)* → Karta 2 *(Panel 2 i 3)* → **Pasek Takeaway na dole (w połowie — jako zapowiedź Class 6!)** → Karta 3 *(szczegóły Class 6 + Thank you!)*.

### KROK 1 — Dopisek pod tytułem u góry *(wprowadzenie)*
> **Czytasz spod tytułu:**  
> *"By checking which patients each strategy actually selected, I found clear reasons for both surprises and designed three tests for Class 6."*  
> *(Sprawdzając, jakich dokładnie pacjentów wybierała każda strategia, znalazłem jasne powody obu niespodzianek i zaprojektowałem trzy testy na Class 6.)*

### KROK 2 — Karta 1 (`1. QBC Falls Into the Outlier Trap`) i Karta 2 (`2. Committee Mismatch & Skew Fix`)
> **Wskaż Panel 1 (czerwony słupek `2.6`) i czytasz z karty 1:**  
> *"In Panel 1, QBC picks 2.6 out of 3 heart-rate 1111 errors by 100 labels — 6.5 times more than Random. LogReg and MLP give extreme predictions on 1111 while RF ignores it."*  
> *(Na panelu 1 QBC wybiera 2,6 z 3 błędów tętna 1111 do 100 etykiet — 6,5 raza częściej niż losowanie. LogReg i MLP dają skrajne predykcje dla 1111, podczas gdy RF to ignoruje.)*
>
> **Wskaż Panel 2 (`0.290` vs `0.061`) oraz Panel 3 (`11%` i `25%`) i czytasz z karty 2:**  
> *"In Panel 2, weak LogReg pulls QBC 4.8 times farther from RF's boundary — 0.29 versus 0.06. In Panel 3, Active LogReg skips extreme troponin and kcm values — spread drops to 11 percent and 25 percent — jumping from 75.4 percent to 93.6 percent."*  
> *(Na panelu 2 słabszy LogReg odciąga QBC 4,8 raza dalej od granicy RF — 0,29 wobec 0,06. Na panelu 3 aktywny LogReg pomija skrajne wartości troponiny i kcm — rozrzut spada do 11% i 25% — skacząc z 75,4% na 93,6%.)*

### KROK 3 — W POŁOWIE PRZED PLANEM: Pasek Takeaway na dole *(naturalne przejście do Class 6!)*
> **Zerkasz na dół na pasek Takeaway i czytasz:**  
> *"[So,] both surprises have clear causes in the data, giving me three focused tests for Class 6."*  
> *(A więc obie niespodzianki mają jasne przyczyny w danych, co daje mi trzy konkretne testy na Class 6.)*

### KROK 4 — Finał: Karta 3 (`3. Three Controlled Tests for Class 6`)
> **Czytasz prosto z fioletowej karty 3 i kończysz:**  
> *"Next week I will test three fixes: first, remove 1111 and blood-pressure errors for Hypothesis H2; second, drop troponin for a harder RF task; third, test a Random-Forest-only committee. Thank you!"*  
> *(W przyszłym tygodniu przetestuję trzy poprawki: po pierwsze usunę błędy 1111 i błędnego ciśnienia dla hipotezy H2; po drugie usunę troponinę dla trudniejszego zadania RF; po trzecie przetestuję komitet złożony wyłącznie z Random Forest. Dziękuję!)*

---

## 4 krótkie odpowiedzi (na wszelki wypadek, gdyby prowadzący dopytał)

1. **Why did Active LogReg beat Full-Data LogReg (93.6% vs. 75.4%)?** *(Czemu aktywny LogReg pobił pełne dane?)*
   > *"Because extreme `troponin` and `kcm` values stretch the scaler on all 989 rows. Entropy Sampling skips those extreme points and focuses near the real cutoff."*  
   > *(Bo skrajne wartości troponiny i kcm rozciągają skaler na wszystkich 989 wierszach. Entropy omija te skrajne punkty i skupia się blisko właściwego progu.)*

2. **Why are Entropy and Margin identical?** *(Czemu Entropy i Margin są identyczne?)*
   > *"Because this is binary classification — only two classes — so both formulas sort uncertain patients in the exact same order, just like Settles Section 3.1 says."*  
   > *(Bo to klasyfikacja binarna — tylko dwie klasy — więc oba wzory sortują niepewnych pacjentów dokładnie tak samo, zgodnie z sekcją 3.1 Settlesa.)*

3. **Why did QBC fail on Random Forest?** *(Czemu QBC zawiodło na Random Forest?)*
   > *"Two reasons: first, it picks the `1111` heart-rate errors very early; second, weak LogReg disagrees with strong RF and pulls queries away from RF's boundary."*  
   > *(Dwa powody: po pierwsze bardzo wcześnie wybiera błędy tętna 1111; po drugie słabszy LogReg nie zgadza się z silnym RF i odciąga zapytania od granicy RF.)*

4. **Why didn't you clean the `1111` errors yet?** *(Czemu jeszcze nie usunąłeś błędów 1111?)*
   > *"I kept the raw pool on purpose for Class 5 so we can compare Raw versus Cleaned in Class 6 to test Hypothesis H2."*  
   > *(Celowo zostawiłem surowe dane na Class 5, żeby porównać surowe kontra oczyszczone na Class 6 i przetestować hipotezę H2.)*
