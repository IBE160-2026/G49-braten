# Statusrydding for levering

## 2026-12-02 kl. 08:45 — Mathias Bråten

### Oppgave
Mathias vil bli ferdig med prosjektet før leveringen 7. desember. Uten API-nøkkel skal Real mode ikke måles. I stedet skal README si tydelig at det ikke er målt, og `issues.md` skal ryddes.

### Plan
- Gikk gjennom sprint-status, PRD §7.1 og `issues.md`. Alle Must-krav er bygget og testet. Should-funksjonene (epic 3), 1-9b, 13b, 13c og SM-1/SM-4-rapporten trengs ikke for leveringen.
- README peker til notatet om Real mode.
- Små dokumentpunkter fra `issues.md` rettes, og utdaterte punkter lukkes med begrunnelse.

### Resultat
- README, «Ekte modus»: nytt avsnitt om at Real mode ikke er målt, med lenke til `docs/quality/real-mode-not-measured.md`.
- `PRODUCT.md`: Stack-feltet viser nå den valgte stakken.
- Arkitekturspinen, AD-13: unntaket for `hx-trigger="load"` gjelder nå også en `pending` kilderad.
- `sprint-status.yaml`: retrotiltak 3 (målinger i Real mode) er `done`. Det er ingen nøkkel, så notatet beholdes.
- Commit `ffb2896`. `uv run pytest` ga 902 bestått og 20 valgt bort.
- `issues.md`: 16 punkter er lukket, de fleste som «utgår» med begrunnelse (planleggingsfase, Should-funksjoner, etter v1). Målingene i Real mode og OQ-2 er lukket som «ikke målt, dokumentert».

- Pushet `ffb2896` og loggcommiten.
- SM-2 er kjørt. Det ble gjort mot en fersk klone fra GitHub (`07401c1`) uten nøkkel. README-stegene 1–8 og ut- og innlogging ble fulgt i Chromium med et Playwright-skript i scratchpad. Alle ti sjekkene består, og de 21 testene i README-tabellen består. Rapport i `docs/quality/sm2-run-2026-12-02.md` (commit `2b5fcba`).
- Bekreftet i nettleseren at en ny kilde starter genereringen selv og blir «Klar · 1 element fjernet» (punktet fra 2026-11-16 er lukket).
- Funn, ikke en feil i sjekklista: fanetallene «Quiz · 0» og «Test deg selv · 0 kort» oppdateres ikke når kilden blir Klar på Kilder-fanen, først ved neste sidelasting eller klikk på en fane.
- Fanetallene er rettet (commit `1e6c120`). Genererings-POST-en sender nå fanene med på nytt (`hx-swap-oob`). Tallene og fanene kommer fra én hjelper i `studymat.services`, som begge viewene bruker. Det er to nye enhetstester og én nettlesertest, og nettlesertesten feiler uten rettingen. `uv run pytest` ga 904 bestått, og `-m browser` ga 21 bestått.
- Mathias klikket seg gjennom sensorstien (UJ-5) for hånd i nettleseren (lokal server, demomodus). Alt så bra ut.
- Opprydning (commit `dcc8ca0`):
  - `sprint-status.yaml`: epic 1 og 2 er satt til `done` for v1. 1-9b, 2-13b og 2-13c står i backlog med merknaden «after v1».
  - `deferred-work.md`: alle 24 punktene er merket. 11 er løst og 13 er satt til `after-v1`.
  - Ny `docs/quality/known-limitations.md` med kjente begrensninger og hva som kommer etter v1, lenket fra README.
  - `uv run pytest` ga 904 bestått.

- NFR-2 på en annen maskin utgår, fordi Mathias ikke har tilgang til en annen maskin. Det er notert i `docs/quality/nfr2-fresh-clone.md` og `known-limitations.md`. Alle kjøringene med fersk klone er gjort på utviklerens Mac.

### Åpne punkter
Ingen. Prosjektet er klart til levering. Rapporten skrives i en egen økt.
