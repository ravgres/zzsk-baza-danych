# Sesja 2026-12-12 — obszar 9: palenie i czynniki środowiskowe

**Zastrzeżenie:** to nie jest porada medyczna. Zestawienie nie zawiera zaleceń leczenia dla konkretnej osoby.

## Obszar, zakres, bazy
- Obszar 9 wybrano jako najsłabiej pokryty: przed sesją miał 2 źródła (S36, S37) i 1 twierdzenie (F25), a o środowisku poza paleniem nie miał żadnych danych.
- Wyszukiwanie: PubMed (E-utilities) 2026-12-12, publikacje głównie z lat 2015-2026. Jedna starsza praca (S46, HUNT 2014) jest jedyną prospektywną kohortą populacyjną o paleniu i zachorowaniu.
- Hasła: smoking, obesity/BMI, alcohol, air pollution/PM2.5, vitamin D, physical activity, Mendelian randomization, smoking cessation; w połączeniu z ankylosing spondylitis i axial spondyloarthritis.
- Poziom weryfikacji: abstrakty PubMed (`access: abstract`). Pełnych tekstów nie czytano.

## Nowe źródła (S46-S67) i uzupełnione (S36, S37)
| ID | Praca | Typ | DOI | PMID |
|---|---|---|---|---|
| S36 | Akar 2019, Eur J Rheumatol | MA | 10.5152/eurjrheum.2019.19073 | 31657701 |
| S37 | Villaverde-García 2017, Semin Arthritis Rheum | SR | 10.1016/j.semarthrit.2016.11.004 | 27979416 |
| S46 | Videm 2014, J Rheumatol (HUNT) | kohorta | 10.3899/jrheum.140353 | 25128509 |
| S47 | Su 2021, Clin Exp Rheumatol (Kailuan) | kohorta | 10.55563/clinexprheumatol/a6bvty | 32301434 |
| S48 | Ciurea 2016, Ann Rheum Dis (SCQM) | kohorta | 10.1136/annrheumdis-2013-205133 | 25667205 |
| S49 | Glintborg 2016, Rheumatology (DANBIO) | kohorta | 10.1093/rheumatology/kev392 | 26628579 |
| S50 | Zhao 2019, Arthritis Res Ther (BSRBR-AS) | kohorta | 10.1186/s13075-019-1958-z | 31331375 |
| S51 | Zurita Prada 2021, Clin Rheumatol | SR | 10.1007/s10067-020-05319-6 | 32880827 |
| S52 | Roelsgaard 2019, Cochrane | SR | 10.1002/14651858.CD012958.pub2 | 31476270 |
| S53 | Ogdie 2024, Rheumatol Ther (tofacytynib) | RCT post hoc | 10.1007/s40744-024-00711-z | 39320582 |
| S54 | Nam 2022, Front Med | kohorta | 10.3389/fmed.2022.994797 | 36325390 |
| S55 | Zhao 2020, Rheumatology | przegląd | 10.1093/rheumatology/keaa093 | 32236486 |
| S56 | Liew 2020, RMD Open | MA | 10.1136/rmdopen-2020-001225 | 32434828 |
| S57 | Ortolan 2021, Arthritis Care Res | MA | 10.1002/acr.24416 | 32799405 |
| S58 | Shan 2019, Joint Bone Spine | MA | 10.1016/j.jbspin.2018.03.007 | 29635017 |
| S59 | Gialouri 2023, Autoimmun Rev | SR | 10.1016/j.autrev.2023.103357 | 37150489 |
| S60 | Zhao 2022, RMD Open (MR) | MR | 10.1136/rmdopen-2022-002321 | 35995490 |
| S61 | Guanghua 2025, Medicine (MR) | MR | 10.1097/MD.0000000000042559 | 40419923 |
| S62 | Gendron 2025, Joint Bone Spine (alkohol) | MA | 10.1016/j.jbspin.2024.105794 | 39461411 |
| S63 | Kao 2023, Arthritis Res Ther (Tajwan) | nested case-control | 10.1186/s13075-023-03060-4 | 37147678 |
| S64 | Qin 2025, Int J Biometeorol (PM2,5) | ekologiczne | 10.1007/s00484-025-02978-5 | 40658207 |
| S65 | Adami 2021, ACR Open Rheumatol | case-crossover | 10.1002/acr2.11270 | 34060251 |
| S66 | Diao 2022, Front Med (wit. D) | MA | 10.3389/fmed.2022.972586 | 36091702 |
| S67 | Chen 2022, Medicine (wit. D) | MA | 10.1097/MD.0000000000031764 | 36401455 |

Uwaga do schematu: `study_type` nie ma wartości dla randomizacji mendlowskiej, ekologicznej ani case-crossover. S60 i S61 zapisano jako `case_control` (dane GWAS przypadek-kontrola), S64 jako `cross_sectional`, a S65 jako `case_control`. Szczegóły są w polu `population`. Do decyzji właściciela: czy rozszerzyć słownik w SCHEMA.md.

## Twierdzenia
- **F025** (uzupełniony z raportu, dodane S54): palenie wiąże się z kostnieniem, także w trakcie leczenia anty-TNF (aOR 1,69; 1,01-2,82).
- **F029 / F030** (contested): palenie a zachorowanie. W HUNT OR 1,99 (1,28-3,11), w Kailuan brak związku. Oba wyniki zachowane.
- **F031**: aktywność fizyczna a zachorowanie, HR 0,21 (0,05-0,89). Pewność bardzo niska.
- **F032 / F033** (contested): palenie a odpowiedź na TNFi. W SCQM ASAS40 OR 0,43 (0,24-0,76), w DANBIO BASDAI50 OR 0,48 (0,35-0,65). W BSRBR-AS z IPW: HR przerwania leczenia 0,79 (0,53-1,20); przegląd systematyczny ocenia dane jako niespójne.
- **F034**: tofacytynib działa porównywalnie u palaczy i niepalących (analiza post hoc RCT).
- **F035** (hypothesis): palenie może wpływać na kostnienie drogą częściowo niezależną od TNF.
- **F036** (fact): nie ma żadnego RCT rzucania palenia w SpA.
- **F037**: otyłość wiąże się z wyższym BASDAI i ASDAS; efekt jest większy dla BASDAI. Dwie zgodne metaanalizy.
- **F038**: otyłość wiąże się z gorszą odpowiedzią na TNFi, BASDAI50 OR 0,41 (0,21-0,83).
- **F039**: na odpowiedź na IL-17i i IL-23i BMI nie wydaje się wpływać (synteza jakościowa).
- **F040**: w MR masa ciała nie jest przyczyną ZZSK, OR 0,96 (0,61-1,52) i 0,95 (0,76-1,19).
- **F041**: alkohol wiąże się z niższym BASDAI i bólem, ale z większą progresją mSASSS (jedna kohorta).
- **F042** (contested) i **F043**: zanieczyszczenie powietrza. Dane są sprzeczne kierunkowo lub pochodzą z analiz ekologicznych; pewność bardzo niska.
- **F044**: niższe stężenie 25(OH)D w ZZSK. Dane przekrojowe, prawdopodobna odwrotna przyczynowość.
- **F045** (hypothesis): czynniki środowiskowe wiążą się spójniej z przebiegiem choroby niż z zachorowaniem.

## Wpływ na hipotezy
- **H1, słabe wzmocnienie.** Otyłość (mechaniczne obciążenie przyczepów) i palenie (uszkodzenie barier) są związane z gorszym przebiegiem. Otyłość osłabia odpowiedź na TNFi, ale prawdopodobnie nie na IL-17i (F038, F039). To pasuje do roli IL-17 w naprawie przyczepu, ale dowody są pośrednie. Nowy test falsyfikacji: zmiany MRI u otyłych i palaczy przy tym samym CRP.
- **H2, brak zmiany.** Nie znaleziono danych o interakcji palenie × HLA-B27/ERAP spełniających kryteria. Wyjątkiem jest małe badanie z 2022 r. (Mol Biol Rep, PMID 35430705), którego nie włączono.
- **H3, słabe wzmocnienie.** Palenie wiąże się z kostnieniem mimo leczenia TNFi (F025, F035), a wpływ czynników środowiskowych dotyczy raczej przebiegu niż zachorowania (F040, F045). Nowy test: emulacja badania docelowego (target trial) rzucania palenia z punktem końcowym mSASSS/CT.
- **H4, brak zmiany.**
- **H5, słabe wzmocnienie.** Przewaga BASDAI nad ASDAS u otyłych i niższy ból u pijących alkohol wskazują na komponentę niezapalną w miarach aktywności. Uwaga: dane DANBIO pokazują, że palacze mają gorsze także objawy, co osłabia sformułowanie paradoksu P11, że palenie działa „bardziej na kość niż na objawy”.

## Wspólny mianownik
Nie ogłaszamy nowego. Wzorzec F045 („środowisko modyfikuje przebieg, a nie inicjację”) jest częściowo opisany: niespójności i paradoksy palenia omówili Zhao SS i wsp. w 2020 r. (S55), a modyfikatory odpowiedzi opisują przeglądy z lat 2021-2023 (S51, S59). Asymetria może być artefaktem mniejszej liczby badań nad zachorowaniem.

## Otwarte pytania
1. Czy po dokładnym zrównoważeniu nasilenia choroby palenie nadal osłabia odpowiedź na TNFi, czy był to efekt zakłócania (F032 vs F033)?
2. Czy rzucenie palenia spowalnia kostnienie? Potrzebne dane interwencyjne albo emulacja badania docelowego.
3. Czy wpływ BMI zależy od klasy leku (TNFi vs IL-17i)? Potrzebna metaanaliza IPD z testem interakcji.
4. MR inicjacji palenia dla ZZSK. W tej sesji nie znaleziono dedykowanej pracy.
5. Do uzupełnienia w rejestrze: S01 i S02, do których odwołuje się F001, nie mają jeszcze rekordów w sources.jsonl.

## Następny obszar
Proponowany obszar 4 (przyczepy i biomechanika): 2 źródła i bezpośrednie powiązanie z F037-F039 oraz testem H1. Alternatywa: obszar 5 (infekcje i mimikra), też z 2 źródłami.
