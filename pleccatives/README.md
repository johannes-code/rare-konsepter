# Pleccatives: en tredje type tall 🔱

30. november 2026 tegnet Snowval ([@kittenfacerb på X](https://x.com/kittenfacerb)) en tallinje med tre armer og skrev «i made a third type of number». Rød er positiv, blå er negativ og grønn er *pleccativ* (skrevet `|5`).

Her er modellene som ble laget for å utforske hvor langt spøken holder, og hva som skal til for at den virker.

## Modellene

**Prøv dem live:** [3D-modeller](https://johannes-code.github.io/rare-konsepter/pleccatives/) · [kalkulator](https://johannes-code.github.io/rare-konsepter/pleccatives/calc.html)

**[index.html](index.html): fem 3D-modeller du kan rotere**

| | | |
|---|---|---|
| ![2D](bilder/1-2d.png) | ![3D](bilder/2-3d.png) | ![Metan](bilder/3-metan.png) |
| **1 · 2D:** tre armer på 120°, prikkene er Eisenstein-gitteret | **2 · 3D:** fire armer mot hjørnene i et tetraeder, 109,5° mellom alle par | **3 · Metan (CH₄):** samme form |
| ![Sammen](bilder/4-sammen.png) | ![Alle plan](bilder/5-alleplan.png) | |
| **4 · Oppå hverandre:** armene går rett gjennom hydrogenatomene | **5 · «120° i alle plan»:** tre separate 2D-systemer, ikke ett felles system | |

**[calc.html](calc.html): regn selv i 2D eller 3D**
- **Pluss:** skriv for eksempel `-3 + 5 + |4` (`*` er det fjerde fortegnet ⋆, bare i 3D). Du ser veien pilene går, svaret ute i planet eller rommet, og tautrekkingen på armene med begge parentesvalgene.
- **Gange:** A, B og A·B. I 3D gir A = `1 + -1` og B = `1 + |1` produktet **0**, selv om verken A eller B er null.

**[verifiser.py](verifiser.py)** sjekker tallene i posten.

## Hovedfunn

- **Tautrekking** (ulike fortegn trekker hverandre mot null) er ikke assosiativ: (-3 + 5) + |4 = |2, men -3 + (5 + |4) = -2. Av 4 096 summer av tre tall med størrelse opp til 5 avhenger 630 (15,4 %) av parentesene.
- **Gå ut av armene:** skriv hvor mye du har langs hver arm, og trekk det minste tallet fra alle armene (alle armene sammen er null). Da får du ett entydig svar, uansett rekkefølge. -3 + 5 + |4 blir 2 + |1, som er Eisenstein-heltallet 1 − ω (Eisenstein, 1844).
- **Gange med dreiehjul:** størrelsene ganges og fortegnene legges sammen i klikk på 120°. Det er nøyaktig gange med ω, altså vanlig kompleks multiplikasjon, så -1 · -1 = |1.
- **Hvis minus ganger minus skal være pluss**, finnes det 9 kommutative fortegnstabeller. 8 bryter assosiativiteten, og alle 9 bryter distributiviteten.
- **Ordning er umulig:** 0 < |1, legg til 1, så får du 1 < 0. Legg til -1, så får du 0 < -1. Legg til |1, så får du |1 < 0. Det er en selvmotsigelse.
- **I 3D** er det riktige motstykket fire armer på 109,5° (tetraeder og metan), og gitteret blir FCC (A₃). Pluss virker fint, men ved gange kan to tall som ikke er null gi null. Det er Frobenius-teoremet: det finnes ikke noe ordentlig tallsystem i tre dimensjoner.
- **Fargene** rød, grønn og blå er også lysets tre grunnfarger. Summen av alle tre er nøytral (hvit), akkurat som summen av de tre armene er null.

## Kilder og videre lesning

- Den opprinnelige posten: Snowval, [@kittenfacerb](https://x.com/kittenfacerb), «i made a third type of number», X, 30. november 2026
- [What Are Pleccative Numbers? How a Meme Trend Ended Up in Math](https://www.mayhemcode.com/2026/12/what-are-pleccative-numbers-how-meme.html), Mayhem Code
- [let's do the pleccatives](https://www.lesswrong.com/posts/eSy2u8CHaXKtRaQXH/lets-do-the-pleccatives), LessWrong
- [Pleccative numbers and every third option invented so far](https://www.talkesport.com/guides/pleccative-numbers-and-every-third-option-invented-so-far/), TalkEsport
- Beslektet seriøs matematikk og fysikk: Eisenstein-heltall, trefase-strøm (Fortescue, 1918), kvarkfarger (SU(3)), hyperfelt (Krasner, Viro, Baker–Bowler)
