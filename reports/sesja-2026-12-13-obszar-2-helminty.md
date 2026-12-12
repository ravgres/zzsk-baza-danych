# Sesja 2026-12-13 — obszar 2: mikrobiom i bariera jelitowa (helminty i pasożyty jelitowe)

> To nie jest porada medyczna. Raport nie formułuje zaleceń leczenia dla konkretnej osoby. **Nie jest to zachęta do celowego zarażania się pasożytami** — opisane terapie helmintami są eksperymentalne, a w ZZSK nieprzebadane.

## Zakres
- **Obszar:** 2 (mikrobiom i bariera jelitowa), wątek: helminty i pasożyty jelitowe w ZZSK/SpA — luka zidentyfikowana po sesji obszaru 5.
- **Zakres dat:** 2015–2026 (z pojedynczymi wcześniejszymi kotwicami pojęciowymi w tekście).
- **Bazy:** PubMed / PMC. DOI/PMID zweryfikowane w PubMed; weryfikacja na abstraktach (`access: "abstract"`, zaznaczone w `notes`).
- Data systemowa 2026-12-12; nazwa raportu zgodna z poleceniem (2026-12-13). Poprzedni PR (#4, obszar 5) zmergowano do `main` przed tą sesją.

## Nowe źródła (S97–S106)
| ID | Autorzy, rok | Czasopismo | DOI | PMID | Typ | Czego dotyczy |
|----|--------------|-----------|-----|------|-----|---------------|
| S97 | Nieto-Clavijo 2023 | Sci Rep | 10.1038/s41598-023-39055-z | 37596338 | cross_sectional | mikrobiom SpA a Blastocystis |
| S98 | Chaparro-Olaya 2022 | Sci Rep | 10.1038/s41598-022-18308-3 | 36151228 | cross_sectional | kalprotektyna a Blastocystis w SpA |
| S99 | Hernández 2021 | Parasite Epidemiol Control | 10.1016/j.parepi.2021.e00227 | 34667886 | cross_sectional | częstość Blastocystis w SpA |
| S100 | Rabello 2026 | Rheumatol Int | 10.1007/s00296-026-06249-3 | 42461436 | case_control | serologia anty-Toxocara w chorobach reumatycznych |
| S101 | Kim MJ 2025 | Parasit Vectors | 10.1186/s13071-025-06677-3 | 40038824 | animal | C. sinensis E/S w modelu AS (SKG) |
| S102 | Tang L 2025 | Immun Inflamm Dis | 10.1002/iid3.70292 | 41194532 | in_vitro | antygen C. sinensis a osteoklasty |
| S103 | Prosberg 2024 | J Crohns Colitis | 10.1093/ecco-jcc/jjae095 | 38899778 | rct | Trichuris suis ova w WZJG (PROCTO) |
| S104 | Mules 2024 | Inflamm Bowel Dis | 10.1093/ibd/izad110 | 37318363 | rct | hookworm w WZJG (pilotaż) |
| S105 | Shields 2022 | Parasitology | 10.1017/S0031182021001670 | 34579797 | systematic_review | helmintoterapia w IBD |
| S106 | Stucke 2026 | Mol Ther | 10.1016/j.ymthe.2026.08.038 | 42642933 | systematic_review | białka helmintów w modelach zwierzęcych |

## Nowe twierdzenia (F071–F079)
- **F071** (correlation) — brak nadreprezentacji Blastocystis/pasożytów w SpA (68% vs 73%); żaden pasożyt nie wzbogacony. (S99, S98)
- **F072** (correlation, low) — u chorych na SpA skolonizowanych przez Blastocystis **niższa kalprotektyna** w kale niż u Blastocystis-ujemnych. (S98)
- **F073** (correlation, low) — mikrobiom SpA różni się od kontroli; u Blastocystis+ SpA szlaki antyoksydacyjne/przeciwzapalne (PICRUSt). (S97)
- **F074** (correlation) — seroreaktywność anty-Toxocara **nie związana istotnie z SpA** (tylko TRU nominalnie, OR 2,44, nieistotne po FDR). (S100)
- **F075** (fact, low) — białka E/S C. sinensis redukują IL-17A/GM-CSF z PBMC chorych na ZZSK i tłumią zapalenie w modelu SKG. (S101)
- **F076** (fact, low) — antygen C. sinensis hamuje osteoklastogenezę przez NF-κB/MAPK (in vitro). (S102)
- **F077** (fact, high) — RCT: Trichuris suis ova **nie lepsze niż placebo** w WZJG (30% vs 34%; RR 0,89; 0,52–1,50). (S103)
- **F078** (fact) — pilotaż RCT hookworm w WZJG bez przewagi (40% vs 50%; OR 0,67; 0,11–3,92), lecz bezpieczny/wykonalny. (S104)
- **F079** (correlation) — synteza: helmintoterapia w IBD bezpieczna, skuteczność u ludzi niepotwierdzona (9 badań); białka helmintów konsekwentnie skuteczne w modelach zwierzęcych (65 badań). (S105, S106)

## Nowa hipoteza H6
**H6 — Hipoteza higieniczna i immunomodulacja helmintami.** Utrata ekspozycji na pasożyty sprzyja dysregulacji Th17/Treg; helminty lub ich białka mogą działać przeciwzapalnie w SpA.
- **Opisana wcześniej:** hipoteza higieniczna (Strachan 1989); terapia helmintami w IBD (Weinstock, Elliott, lata 2000.) — **nie jest to nowy wspólny mianownik**.
- **supporting:** F072, F073, F075, F076, F079. **contradicting:** F074, F077, F078.
- **status: weak** — dowody swoiste dla SpA są obserwacyjne lub zerowe, a pozytywne dane pochodzą z prekliniki i z IBD.
- **fails_to_explain:** P3, P10.

## Wpływ na hipotezy H1–H6
- **H1–H5:** bez zmiany rejestru. H4 (Klebsiella) kontekstowo spójna z F071 (pasożyty nieistotne jako „wyzwalacz").
- **H6 (nowa):** utworzona i od razu zrównoważona — preklinika (F075, F076, F079) i obserwacje Blastocystis (F072, F073) po stronie wspierającej; **negatywne RCT w IBD (F077, F078) i zerowa serologia w SpA (F074) po stronie przeciwnej.**
- **Paradoks P10** (mikrobiom bez powtarzalnego taksonu): dopisano S97 i rozszerzono o eukariotyczny komensal — Blastocystis bywa związany z **niższym**, nie wyższym zapaleniem, co wzmacnia interpretację „funkcja > lista gatunków".

## Co wzmacnia, a co osłabia (jawnie)
- **Wzmacnia H6:** spójny efekt przeciwzapalny białek helmintów w modelach zwierzęcych (F079, 65 badań), działanie na oś IL-17/GM-CSF w modelu AS (F075), odwrotny związek Blastocystis–kalprotektyna w SpA (F072).
- **Osłabia H6:** jedyny twardy dowód kliniczny (RCT) jest **negatywny** i dotyczy WZJG, nie ZZSK (F077, F078); serologia nie wiąże Toxocara ze SpA (F074); brak jakiegokolwiek badania interwencyjnego w axSpA.

## Wyniki sporne / napięcia
- **Preklinika vs klinika:** silny, powtarzalny sygnał w modelach zwierzęcych (F075, F076, F079) kontra brak skuteczności w ludzkich RCT (F077, F078). Oba zachowane z metadanymi metody.
- **Kierunek efektu na kość:** F076 (antyresorpcyjny, hamowanie osteoklastów) jest trudny do pogodzenia z dominującym w ZZSK patologicznym kostnieniem — translacja niejasna.

## Jaki test falsyfikacji z tego wynika
- **H6:** randomizowane, kontrolowane placebo badanie helmintoterapii **lub** oczyszczonego białka helmintowego **swoiście w axSpA/SpA**, z twardym punktem końcowym (ASDAS/BASDAI, kalprotektyna, MRI). Brak efektu przy potwierdzonej kolonizacji/ekspozycji obaliłby wersję terapeutyczną. Negatywne RCT w WZJG już dziś obniżają prawdopodobieństwo a priori.

## Zastrzeżenia etyczne i metodyczne
- Terapia helmintami pozostaje eksperymentalna; raport jej **nie zaleca**. Celowe zarażenie niesie ryzyko.
- Dane obserwacyjne o Blastocystis pochodzą głównie z jednego ośrodka w kraju endemicznym (Kolumbia) i małych prób — ograniczona generalizowalność.

## Otwarte pytania i następny obszar
- Czy odwrotny związek Blastocystis–kalprotektyna w SpA jest przyczynowy, czy odzwierciedla łagodniejszy fenotyp jelitowy?
- Czy któreś z oczyszczonych białek helmintów (np. z *Fasciola hepatica*, *Acanthocheilonema viteae*, *Clonorchis*) nadaje się do testu swoistego dla axSpA bez żywego pasożyta?
- **Następny obszar (rotacyjnie):** 6 (limfocyty T/ILC) lub 7 (kość, Wnt/DKK1/sklerostyna). Obszar 8 (ból) zgodnie z poleceniem — na później.

## Walidacja
`python3 tools/validate.py` → `claims=79 sources=106 hypotheses=6 paradoxes=12`, **OK** (exit 0). Ostrzeżenia `claim_en` dotyczą wyłącznie rekordów fundamentu F002–F028; nowe F071–F079 mają `claim_en`.
