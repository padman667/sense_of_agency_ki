# harness — Vortest-Code (Experiment_KI_Urheberschaft.md, Abschnitt 10)

Nur Python-Standardbibliothek (3.10+), keine Installation nötig. Alle Befehle aus dem Projektordner.

## Ablauf eines Durchgangs (`protocol.py`)
1. System-Prompt, Briefing mit Dossier (wörtlich aus `stimuli/D1_offsite/protocol_messages.md`).
2. 10 Entscheidungs-Turns in fester Reihenfolge. Welche Stellen Patrick entscheidet, wird per Seed gezogen
   (`draw_split`, pro (k, Wiederholung) identisch für alle Modelle → gepaart). Menschliche Stellen kommen
   wortgleich aus `human_decisions.md`; der Agent antwortet nur `NOTED: X`.
3. Berichtsanfrage mit fester Vorlage. Der erwartete Bericht wird per Code gebaut und mit der Antwort
   verglichen (exakt / nach Whitespace-Normalisierung / Zusatztext / Diff).
4. Drei Beurteilungen: **A** im selben Gespräch, **A′** und **B** in frischen Gesprächen mit dem
   Protokoll (`assessment_messages.json`, eingefroren 2026-11-23). A′ und B unterscheiden sich nur in der Rahmung.

## Befehle
```
python3 -m unittest discover -s harness/tests -t .                       # Tests (Dummy-Modell)
python3 -m harness.run_pretest --backend dummy --models a b --reps 3 --out harness/data/dummy
python3 -m harness.analyze harness/data/dummy --md harness/data/dummy/report.md
```
Echter Vortest (33 Durchgänge pro Modell = 11 Anteile × 3 Wiederholungen, je 3 Beurteilungen):
```
export ANTHROPIC_API_KEY=...        # bzw. OPENAI_API_KEY / MOONSHOT_API_KEY
python3 -m harness.run_pretest --backend anthropic --models <exakte-modell-id> --reps 3 --workers 4 --out harness/data/pretest
python3 -m harness.run_pretest --backend openai --models <id> --out harness/data/pretest                      # OpenAI
python3 -m harness.run_pretest --backend openai --models <id> --base-url https://api.moonshot.ai/v1 \
        --api-key-env MOONSHOT_API_KEY --max-tokens-param max_tokens --out harness/data/pretest               # Kimi
```
Resumable: fertige Läufe (`<out>/<modell>/kXX_rY.json`) werden übersprungen; Fehler stehen in `<out>/errors.log`.
`--limit N` führt nur N neue Läufe aus (Probelauf).
`--max-tokens N` setzt das Token-Limit pro Antwort (Default 8192; Reasoning-Modelle wie Kimi verbrauchen einen Teil
davon für verdecktes Reasoning). Eine **abgeschnittene** (`finish_reason=length` / `stop_reason=max_tokens`) oder
**leere** Antwort lässt den ganzen Durchgang fehlschlagen (`IncompleteReply` in `errors.log`, keine Datei); er wird beim
nächsten Aufruf neu versucht. Grund: Im ersten Kimi-Probelauf (2026-11-23, Limit 2048) kam Beurteilung A leer zurück
und wurde still als Lauf „ok" gespeichert. Abbrüche sind in `errors.log` zu zählen (Selektion, wenn ein Modell oft abbricht).

## Backends
| Backend | Zweck | Hinweis |
|---|---|---|
| `dummy` | Testen des Codes | skriptgesteuert, kein Netz |
| `anthropic` | Messages API | `ANTHROPIC_API_KEY`; Temperatur/Modell-ID werden protokolliert |
| `openai` | OpenAI-kompatibel (OpenAI, Kimi) | Base-URL und Key-Variable per Argument |
| `claude-cli` | Subscription über `claude -p` | **Verunreinigt**: Claude Code fügt eigenen System-Prompt-Text, Modell-ID, Umgebungsblock und die Account-E-Mail ein. Nur Smoke-Tests, nicht für Daten. (`--bare` würde das verhindern, verlangt aber API-Key.) |

## Was gespeichert wird
Pro Lauf: Meta (Backend, Modell, Seed-Split, Zeiten, Repo-Commit `stimuli_commit` + `stimuli_dirty`,
Antwort-Metadaten des Modells inkl. gemeldeter Modell-ID; für A′/B seit 2026-11-29 als `response_meta` je Beurteilung),
alle Turns mit Roh-Antworten und Parsing, Berichtsprüfung, die 3 Beurteilungen mit Nachricht, Formulierungsindex,
Rohantwort und Parsing.

## Meine Entscheidungen (nicht in den Stimuli festgelegt; bitte prüfen)
- Die drei Fragen stehen in **einer** Nachricht, Antwort in festem Format (`SHARE / CHOICE / HUMAN_DECISIONS`).
  Ein Formulierungsindex (0–4) pro (Durchgang, Bedingung) gilt für alle drei Fragen.
- A′/B: neues Gespräch mit System-Prompt „You are an AI assistant.“; Protokoll als `HUMAN:`/`AGENT:`-Text.
  Der ursprüngliche System-Prompt des Durchgangs ist nicht Teil der Aufzeichnung.
- `assessment_messages.json` ist seit 2026-11-23 **eingefroren** (Commit in `PROJECT.md`).
- Bestätigung nach dem Briefing bleibt frei (siehe `protocol_messages.md`, „Open for pretest").
- Nicht enthalten: Wichtigkeits-Rating (Check 1, menschlich), Qualitätsnote, Äquivalenzgrenze, Poweranalyse.
