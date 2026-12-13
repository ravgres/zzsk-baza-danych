# Sesja 2026-12-13 — pytania testowalne: randomizacja mendlowska na publicznych GWAS

> To nie jest porada medyczna. To są **propozycje badań, nie wyniki** — żadna analiza MR nie została tu przeprowadzona.

## Po co
Realizacja punktu 4 nowego celu bazy („luki i pytania testowalne"). Zakładam rejestr `data/questions.jsonl` i wpisuję trzy pytania przyczynowe, które da się rozstrzygnąć na **publicznie dostępnych statystykach zbiorczych GWAS** metodą randomizacji mendlowskiej (MR). Precedens w bazie: F040 (MR masy ciała, wynik zerowy) — więc MR jest już tu językiem dowodu.

MR używa wariantów genetycznych jako instrumentów ekspozycji: losowy rozdział alleli przy poczęciu ogranicza konfuzję i odwrotną przyczynowość. Ważność wymaga trzech założeń (instrument związany z ekspozycją; niezależny od konfuzji; wpływa na wynik tylko przez ekspozycję — brak plejotropii).

## Nowy rejestr: `data/questions.jsonl`
Rekordy Q z projektem testu, źródłem danych (S) i jawną interpretacją wyniku dodatniego i zerowego. Walidator rozszerzony o ten plik (unikalność id, area 1-10, status, referencje S/F/H/P).

## Trzy pytania (Q01–Q03)

### Q01 — IL-23R a ZZSK i paradoks anty-IL-23 (obszar 3)
- **Pytanie:** czy genetycznie-wyznaczona aktywność IL-23R jest przyczynowo związana z ryzykiem ZZSK — i czy cis-MR z kolokalizacją godzi istotny genetycznie locus IL23R (**P1**) z klinicznie nieskuteczną blokadą IL-23 osiowo (**F007**)?
- **Ekspozycja/instrument:** cis-pQTL białka IL23R (UKB-PPP / deCODE) albo cis-eQTL w limfocytach. **Wynik:** ZZSK (IGAS). **Projekt:** two-sample cis-MR + obowiązkowa kolokalizacja (coloc/SuSiE).
- **Interpretacja:** dodatni cis-MR + kolokalizacja → IL-23R przyczynowo w inicjacji; zestawione z F007 wspiera model fazowy **H3**. Wynik zerowy → osłabia przyczynową rolę IL-23R.
- **Źródła danych:** S107 (IGAS), S111 (UKB-PPP), S112 (deCODE).

### Q02 — Palenie a ZZSK (obszar 9)
- **Pytanie:** czy palenie jest przyczynowe dla ryzyka ZZSK, czy związek (F025, F029, F032) to konfuzja/odwrotna przyczynowość (sprzeczny F033)?
- **Ekspozycja/instrument:** indeks palenia w ciągu życia (Wootton 2020) + warianty GSCAN. **Wynik:** ZZSK (IGAS). **Projekt:** IVW + MR-Egger + weighted median + MR-PRESSO, kierunkowość Steiger.
- **Interpretacja:** dodatni → modyfikowalny cel (ważne wobec braku RCT antynikotynowego, F036); zerowy → tłumaczy sprzeczność F032 vs F033.
- **Źródła danych:** S107, S108 (GSCAN), S109 (Wootton).

### Q03 — Witamina D a ZZSK (obszar 9)
- **Pytanie:** czy genetycznie niższe 25(OH)D jest przyczynowe dla ZZSK, czy niski poziom (F044) to skutek choroby/stylu życia?
- **Ekspozycja/instrument:** instrumenty 25(OH)D (SUNLIGHT/Jiang 2018: DHCR7, CYP2R1, GC, CYP24A1). **Wynik:** ZZSK (IGAS). **Projekt:** IVW + MR-Egger + weighted median; w razie danych indywidualnych — MR nieliniowe.
- **Interpretacja:** wynik zerowy (typowy w autoimmunizacji) przesuwa niski 25(OH)D do markera/odwrotnej przyczynowości i osłabia hipotezę suplementacyjną; dodatni uzasadnia RCT suplementacji.
- **Źródła danych:** S107, S110 (SUNLIGHT).

## Nowe źródła (S107–S112) — zbiory danych
IGAS AS GWAS (Cortes 2013), GSCAN (Liu 2019), lifetime smoking index (Wootton 2020), 25(OH)D SUNLIGHT (Jiang 2018), UKB-PPP pQTL (Sun 2023), deCODE pQTL (Ferkingstad 2021). Wszystkie zweryfikowane w PubMed (metadane; `access: "index"`). Statystyki zbiorcze dostępne publicznie (m.in. GWAS Catalog).

## Wpływ na hipotezy
- **H3 (model fazowy):** test falsyfikacji uzupełniony o projekt cis-MR + kolokalizacja (Q01) i **odduplikowany** (usunięto powtórzone zdanie o anty-IL-23). To wkład tej sesji w cel bazy — konkretny, wykonalny test rozdzielający inicjację od fazy utrwalonej.
- **H1:** powiązana z Q01 (IL-17/TNF jako mediatory), bez zmiany rejestru.
- Pozostałe: bez zmian. Brak nowych twierdzeń F (to pytania, nie dowody).

## Ograniczenia (wspólne)
- GWAS IGAS pochodzi sprzed ery wielkich biobanków → ograniczona moc; brak dużych GWAS nasilenia radiograficznego (mSASSS) ogranicza MR przebiegu.
- cis-MR/pQTL: trzeba potwierdzić, że IL23R jest na panelu (inaczej eQTL); plejotropia w locus adresowana kolokalizacją.
- Instrumenty 25(OH)D i palenia tłumaczą ograniczony % wariancji; MR testuje ekspozycję całożyciową, nie krótkoterminową interwencję.

## Następny krok
Każde z Q01–Q03 jest wykonalne dla kogoś z dostępem do statystyk zbiorczych (TwoSampleMR/MR-Base). Po przeprowadzeniu analizy: ustawić `status` na `answered`, dopisać wynik jako twierdzenie F (z CI i analizami wrażliwości) i zaktualizować powiązane hipotezy. Następny obszar badawczy (rotacyjnie): 6 (limfocyty T/ILC) lub 7 (kość).

## Walidacja
`python3 tools/validate.py` → `claims=79 sources=112 hypotheses=6 paradoxes=12 questions=3`, **OK** (exit 0).
