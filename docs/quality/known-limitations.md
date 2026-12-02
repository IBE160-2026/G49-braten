# Known limitations of v1 (2026-12-02)

What v1 does not do, and why. Each item comes from `_bmad-output/implementation-artifacts/deferred-work.md` (marked `after-v1`) or from `sprint-status.yaml`.

## Not measured

- **Real mode.** Response times (NFR-3), the content check (NFR-5) and SM-3 need a paid Key and were not run. Real mode is tested against a faked API. See [real-mode-not-measured.md](real-mode-not-measured.md).

- **NFR-2 on another machine.** Every fresh-clone run used the developer's Mac with uv already installed; no other machine was available. See [nfr2-fresh-clone.md](nfr2-fresh-clone.md).

## Security and robustness (matter mainly for a Hosted instance, which v1 does not have)

- **HTTPS hardening** (SSL redirect, HSTS, proxy header) is not set, because FR-25 Hosted instance is Should and was not built.
- **Upload size** is checked after Django has received the file, not before. Locally this only costs disk space for a moment.
- **PDF extraction has no time limit.** A crafted, highly compressed PDF could keep a request busy. Unverified.
- **Error logs** for an unexpected AI reply might quote parts of the reply. Unverified; it needs a failing Real-mode reply.
- **A double submit during slow Free-text grading** in Real mode could show «Ikke rettet» for a moment or send a second grading call. It cannot happen in Mock mode, where grading is instant.

## Features left for after v1

- Should features: Word files (FR-5), Exam mode (FR-18), Simpler explanation (FR-19), Hosted instance (FR-25) and Background generation (FR-26), epic 3.
- Story 1-9b: acting on result rows in place on P07. The rows link to the Question, where the actions are.
- Stories 2-13b and 2-13c: the seven-day forecast chart, the trend label and the answer history.
- Regenerating the Summary at another Detail level.
- Flipping a card by clicking the card itself («Vis svaret», Space and Enter work).
- `manage.py record_mock`, which would re-record the Mock replies from Real mode.
