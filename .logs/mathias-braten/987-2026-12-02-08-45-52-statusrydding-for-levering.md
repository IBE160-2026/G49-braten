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

### Åpne punkter
- Kjør SM-2-sjekklista i README i Mock mode før levering.
- Gå gjennom sensorstien (UJ-5) for hånd i nettleseren. Sjekk samtidig at en ny kilde starter genereringen selv (eksisterende punkt fra 2026-11-16).
- NFR-2: fersk klone på en annen maskin enn utviklerens.
