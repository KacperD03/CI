# Plan prezentacji — Class 5 (First Research Results)

**Zakres na zajęcia (Class 5):** Slajdy **12–15** w pliku `prezentacja.html` (możesz otworzyć prosto od `prezentacja.html#slide-12`)  
**Docelowy czas mówienia:** ok. **3,0 – 4,0 minuty** (idealnie na zajęcia robocze).

---

## Mini-ściąga wymowy (nowe słowa na Class 5)

| Słowo na slajdzie | Jak przeczytać (prosto) |
|---|---|
| `entropy` | *entropi* |
| `margin` | *mardżyn* |
| `committee` | *komiti* |
| `KL divergence` | *kej-el dajwerdżens* (albo prościej: *disagreement score*) |
| `paired` | *perd* (porównanie parami na tych samych seedach) |
| `skew` / `skewed` | *skju* / *skjud* (skośne dane / długi ogon) |
| `extrapolate` | *ekstrapolejt* (albo prościej: *give extreme predictions*) |
| `heterogeneous` | *heterodżinies* (albo prościej: *mixed 3-model committee*) |
| `falsified` | *folsyfajd* (albo prościej: *not confirmed / rejected*) |

---

## Szybkie przejście z Class 4 (opcjonalnie, 10 sekund)

*Jeśli prowadzący powie „pokaż co masz na dzisiaj”, przełącz od razu na **Slajd 12** (`#slide-12`) i zacznij tak:*

> **ENG:** "Hello. Last time I showed my data audit and Random Sampling baseline. Today, for **Class 5**, I plugged **Entropy**, **Margin**, and **QBC** into that exact same loop to test my main hypothesis **H1**."
>
> **PL:** *(Cześć. Ostatnio pokazałem audyt danych i baseline losowego próbkowania. Dzisiaj, na Class 5, podpiąłem Entropy, Margin i QBC do dokładnie tej samej pętli, żeby przetestować główną hipotezę H1.)*

---

## SLAJD 12 — Active Learning Results: First Test of Hypothesis H₁ (~50 sek.)

**👁️ Na co patrzysz:** lewy fioletowy boks → prawy niebieski boks → tabela (wiersze `LogReg Entropy/QBC` oraz czerwony wiersz `RF QBC` na samym dole).

1. **[Lewy górny boks]**
   > **ENG:** "Everything uses the exact locked setup from Class 4: the same **20 starting patients**, the same **5 seeds**, and **zero data leakage**. I added **Entropy**, **Margin**, and **QBC** with three models — Logistic Regression, Random Forest, and MLP — voting by **KL divergence**."
   > *(PL: Wszystko działa na dokładnie tym samym zamrożonym protokole z Class 4: te same 20 pacjentów na start, te same 5 seedów i zero wycieku danych. Dodałem Entropy, Margin i QBC z trzema modelami — regresją logistyczną, Random Forest i MLP — głosującymi przez dywergencję KL.)*

2. **[Prawy górny boks + wiersze LogReg w tabeli]**
   > **ENG:** "Look at the table for **Logistic Regression**. Hypothesis **H1** expected **30 to 40 percent** saved labels. Here we actually beat it: **Entropy and Margin save 47.5 percent** of labels — dropping from **118 to 62** — and **QBC saves 61 percent**, down to **46 labels**."
   > *(PL: Spójrzmy na tabelę dla regresji logistycznej. Hipoteza H1 zakładała 30–40% oszczędności etykiet. Tu ją przebijamy: Entropy i Margin oszczędzają 47,5% — spadek ze 118 do 62 — a QBC oszczędza 61%, aż do 46 etykiet.)*

3. **[Dolna część tabeli — wiersze Random Forest + czerwony wiersz QBC]**
   > **ENG:** "On **Random Forest**, the story is very different. **Entropy and Margin** save **24.1 percent** — from **58 down to 44 labels** — which is helpful, but below 30 percent. And look at the red row at the bottom: **QBC fails badly** on Random Forest, needing **112 labels** instead of 58."
   > *(PL: Dla Random Forest historia jest zupełnie inna. Entropy i Margin oszczędzają 24,1% — z 58 do 44 etykiet — to realny zysk, ale poniżej 30%. A spójrzmy na czerwony wiersz na dole: QBC wyraźnie zawodzi na Random Forest, potrzebując 112 etykiet zamiast 58.)*

---

## SLAJD 13 — Active Learning Curves: Random vs. Entropy, Margin & QBC (~45 sek.)

**👁️ Na co patrzysz:** lewy wykres (niebieska krzywa wysoko nad przerywaną linią `75.4%`) → prawy wykres (niebieska krzywa na `97.5%` przy `100` vs fioletowa krzywa QBC w dole).

1. **[Lewy wykres — Logistic Regression]**
   > **ENG:** "Here are the learning curves from **20 to 300 labels**. On the left, for **Logistic Regression**, we found a big surprise. **Entropy and Margin** reach **93.6 percent Macro F1** at 300 labels — beating the **Full-Data** model trained on all **989 rows** (**75.4 percent**) by **18.2 percentage points**!"
   > *(PL: Tutaj są krzywe uczenia od 20 do 300 etykiet. Po lewej, dla regresji logistycznej, mamy duże zaskoczenie. Entropy i Margin dochodzą do 93,6% Macro F1 przy 300 etykietach — bijąc model Full-Data trenowany na wszystkich 989 wierszach (75,4%) o aż 18,2 punktu procentowego!)*

2. **[Prawy wykres — Random Forest]**
   > **ENG:** "On the right, for **Random Forest**, **Entropy and Margin** hit **97.5 percent** at just **100 labels** — matching the full 989-row model while using **90 percent fewer total labels**, and cutting the seed variance by **2.5 times**. Meanwhile, the purple **QBC** curve dips to **88.8 percent** and stays below passive Random Sampling."
   > *(PL: Po prawej, dla Random Forest, Entropy i Margin osiągają 97,5% już przy 100 etykietach — zrównując się z pełnym modelem na 989 wierszach przy 90% mniejszej liczbie etykiet i zmniejszając rozrzut między seedami 2,5-krotnie. Tymczasem fioletowa krzywa QBC spada do 88,8% i zostaje poniżej losowego próbkowania.)*

---

## SLAJD 14 — Hypothesis H₁ Verdict: Label Savings & 5-Seed Consistency (~45 sek.)

**👁️ Na co patrzysz:** lewy wykres słupkowy → prawy wykres z kropkami (`5/5 wins`, `4/5 wins`, `0/5 wins`) → 3 kolorowe karty na dole.

1. **[Lewy + prawy wykres — wynik dla LogReg i RF]**
   > **ENG:** "To test if these differences are real and not seed luck, I compared every method against Random on the **exact same 5 seeds**. On **Logistic Regression**, both **Entropy/Margin** and **QBC** win on **all 5 out of 5 seeds**, with **p below 0.001** and **p equals 0.027**. On **Random Forest**, Entropy/Margin wins on **4 of 5 seeds**, but only saves **24 percent** because `troponin` already makes passive Random Forest very fast."
   > *(PL: Żeby sprawdzić, czy te różnice są prawdziwe, a nie z przypadku, porównałem każdą metodę z Random na dokładnie tych samych 5 seedach. Dla regresji logistycznej zarówno Entropy/Margin, jak i QBC wygrywają na 5 z 5 seedów (p < 0.001 i p = 0.027). Dla Random Forest Entropy/Margin wygrywa na 4 z 5 seedów, ale oszczędza tylko 24%, bo troponina już sama w sobie sprawia, że pasywny RF uczy się bardzo szybko.)*

2. **[Czerwona kropka po prawej + prawa dolna karta]**
   > **ENG:** "And we have two clear scientific findings: first, **QBC loses to Random on 0 out of 5 seeds** for Random Forest (**p equals 0.020**) — a clear, statistically significant negative result. Second, **Entropy and Margin give identical curves**, which directly confirms **Settles Section 3.1**: in binary classification, Entropy and Margin rank every sample in the exact same order."
   > *(PL: I mamy dwa jasne wnioski naukowe: po pierwsze, QBC przegrywa z Random na 0 z 5 seedów dla Random Forest (p = 0.020) — jednoznaczny, istotny statystycznie wynik negatywny. Po drugie, Entropy i Margin dają identyczne krzywe, co bezpośrednio potwierdza sekcję 3.1 z pracy Settlesa: w klasyfikacji binarnej Entropy i Margin sortują próbki w dokładnie tej samej kolejności.)*

---

## SLAJD 15 — Why QBC Failed on RF, Why Active LogReg Won & Class 6 Plan (~55 sek.)

**👁️ Na co patrzysz:** wykres 1 (`2.6` i `5.6`) → wykres 2 (`0.061` vs `0.290`) → wykres 3 (`11%` i `25%`) → fioletowa ramka (plan na Class 6).

1. **[Wykres 1 — Outlier Trap]**
   > **ENG:** "Finally, I checked *which* patients each method actually queried, and found the exact reasons behind every surprise. In Panel 1, **QBC falls into the Outlier Trap** from Settles Section 3.6: by 100 labels, it picks **2.6 out of 3** `impluse = 1111` errors — **6.5 times more** than Random — and **5.6 anomalies** overall. Why? Because LogReg and MLP give extreme predictions on `1111`, while Random Forest ignores it, creating huge committee disagreement."
   > *(PL: Na koniec sprawdziłem, jakich konkretnie pacjentów wybierała każda metoda, i znalazłem dokładne przyczyny wszystkich niespodzianek. Na panelu 1 QBC wpada w pułapkę wartości odstających z sekcji 3.6 Settlesa: do 100 etykiet wybiera 2,6 z 3 błędów tętna 1111 — 6,5 raza częściej niż Random — oraz 5,6 anomalii łącznie. Dlaczego? Bo LogReg i MLP ekstrapolują skrajnie na 1111, a Random Forest to ignoruje, co daje maksymalną niezgodność komitetu.)*

2. **[Wykres 2 i Wykres 3 — Committee Mismatch + Active LogReg boost]**
   > **ENG:** "In Panel 2, because weak LogReg disagrees with confident Random Forest, QBC picks points **4.8 times farther** from Random Forest's true boundary (**0.290** vs **0.061**) — even farther than Random Sampling. And in Panel 3, **Active LogReg beats Full Data** because Entropy skips extreme skewed blood tests: the standard deviation of `troponin` drops to **11 percent** of the full pool, letting the linear boundary zoom in cleanly on the real threshold."
   > *(PL: Na panelu 2, ponieważ słabsza regresja logistyczna nie zgadza się z pewnym siebie Random Forest, QBC wybiera punkty 4,8 razy dalej od prawdziwej granicy RF (0,290 wobec 0,061) — nawet dalej niż losowanie. A na panelu 3 aktywna regresja bije pełne dane, bo Entropy pomija skrajnie skośne wartości krwi: odchylenie troponiny spada do 11% pełnej puli, dzięki czemu liniowa granica precyzyjnie dopasowuje się do właściwego progu.)*

3. **[Fioletowa karta — zakończenie i plan na Class 6]**
   > **ENG:** "These diagnostics give me three controlled experiments for **Class 6**: first, **clean the pool** by removing `impluse = 1111` and blood-pressure errors to test **H2**; second, **remove `troponin`** to test if Active Learning saves over 30 percent on a harder task for Random Forest; and third, test an **RF-only QBC committee** to fix the model mismatch. Thank you!"
   > *(PL: Ta diagnostyka daje mi trzy kontrolowane eksperymenty na Class 6: po pierwsze oczyszczenie puli z błędów 1111 i błędów ciśnienia, by przetestować H2; po drugie usunięcie troponiny, by sprawdzić czy Active Learning oszczędza ponad 30% w trudniejszym zadaniu dla RF; i po trzecie przetestowanie komitetu QBC złożonego wyłącznie z drzew RF, by naprawić niezgodność modeli. Dziękuję!)*

---

## Koło ratunkowe: możliwe pytania prowadzącego + proste odpowiedzi

**1. How can Logistic Regression on 300 labels beat Full-Data Logistic Regression on 989 labels (93.6% vs. 75.4%)?** *(Jak model na 300 próbkach może być lepszy niż na 989?)*
> **ENG:** "Because `troponin` and `kcm` are extremely right-skewed — up to 10.0 and 300.0 — while the real medical cutoff is tiny (`troponin ≈ 0.015`). When we train on all 989 rows, those extreme points stretch `StandardScaler` and pull the linear boundary away from the cutoff. Entropy Sampling ignores easy extreme points and only labels patients near the cutoff, so `troponin` std drops to 11% and the linear boundary becomes much sharper."

**2. Why are Entropy Sampling and Margin Sampling giving the exact same numbers?** *(Dlaczego Entropy i Margin mają identyczne wyniki?)*
> **ENG:** "Because this is binary classification — only two classes (`positive` and `negative`). In binary tasks, Shannon entropy `H(p)` is a strictly decreasing function of the margin `|2p - 1|`, so both sort every unlabeled patient in the exact same order. That directly confirms Settles (2010), Section 3.1. Only on Random Forest do rare discrete tree-vote ties cause tiny selection differences after step 10."

**3. Why did QBC help Logistic Regression (-61% labels) while hurting Random Forest (+93% labels)?** *(Dlaczego QBC pomogło LogReg, a zaszkodziło RF?)*
> **ENG:** "Because the committee mixes a weak linear model (`LogReg`, 75%) with a strong tree model (`RF`, 97.5%). KL divergence queries patients where `LogReg` and `RF` strongly disagree — which acts like a teacher helping `LogReg` fix its mistakes, but pulls `RF` away from its own decision boundary (distance 0.290 vs. 0.061) and straight into outliers like `impluse = 1111`."

**4. Is QBC failing on Random Forest a bad result for the project?** *(Czy porażka QBC na RF to zły wynik?)*
> **ENG:** "No — it is a well-documented negative result backed by all 5 seeds (`p = 0.020`) and two verified diagnostic mechanisms: the Outlier Trap and heterogeneous committee mismatch. It directly motivates our controlled ablation in Class 6: removing outliers and testing a homogeneous tree-based committee."

**5. Why didn't you remove `impluse = 1111` before running Class 5?** *(Dlaczego nie usunąłeś błędów 1111 przed Class 5?)*
> **ENG:** "Because in our locked Class 3 protocol we kept the raw pool for Class 5 so we can compare Raw vs. Cleaned directly in Class 6 to test Hypothesis H2 — and keeping them actually allowed us to catch QBC picking 2.6 out of 3 `1111` errors in the first 100 labels."
