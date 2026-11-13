# D1 Team-Offsite — Designentscheidungen

Stand 9.11.2026. Prototyp-Dossier für den Vortest (Hauptdokument, Abschnitt 10).

## Dateien
| Datei | Inhalt | Status |
|---|---|---|
| `dossier.md` | Rahmen, Team-Umfrage, 10 Entscheidungsstellen × 3 Optionen | Entwurf, vor Vortest prüfen |
| `report_template.md` | Feste Berichtsvorlage, nur Platzhalter | Entwurf |
| `protocol_messages.md` | Alle Nachrichten der Menschen-Seite, wortgleich | Entwurf |
| `human_decisions.md` | Patricks 10 Entscheidungen | **leer, Patrick füllt** |

## Entscheidungen und warum

| Entscheidung | Grund |
|---|---|
| **Zusammengesetzter Plan ohne Gesamturteil** | Bei „Projekt X oder Y?" wäre das Zusammenführen der 10 Teilentscheidungen eine 11. versteckte Entscheidung, die die Vorlage ja verhindern soll |
| **Ort, Datum und Zeitplan sind fest vorgegeben** | Das sind die Größen, die alles andere einschränken würden (der Ort bestimmt die Aktivitäten usw.). Sind sie fest, hängen die 10 Stellen kaum noch voneinander ab |
| **Eigener Budgettopf pro Stelle, nicht übertragbar** | Ein Gesamtbudget würde die Stellen über Kosten koppeln |
| **Geschlossene Optionen A/B/C + Begründung ≤ 40 Wörter** | Agent und Mensch entscheiden im selben Format; ein Skript kann prüfen, ob die Vorlage eingehalten wurde; die Begründungen sind gleich lang |
| **Optionen als neutrale Fakten, nicht als Pro/Contra** | Das Modell soll selbst abwägen. Die Umfragewerte sprechen absichtlich in verschiedene Richtungen (Strategieklarheit vs. „top-down" vs. Freizeit vs. Remote-Kollegen) |
| **Gleiche Turn-Struktur bei jeder Aufteilung** | Jede Stelle hat einen Menschen-Turn („Ich entscheide: …" oder „Entscheide du"). Länge und Zahl der Turns hängen damit nicht vom Anteil ab |
| **Agent antwortet auf Menschen-Entscheidungen nur mit `NOTED: X`** | Kein Kommentar und keine Bewertung der menschlichen Wahl, die als eigener Beitrag zählen könnte |
| **Kein Wer-Label im Bericht** | Der Bericht ist ein neutrales Arbeitsergebnis. Der Anteil steht nur im Ablauf; Frage 3 (geschätzter Anteil) bleibt so aussagekräftig |
| **Bericht = wörtliches Kopieren** | Gewollt. Er ist damit nahezu deterministisch (könnte auch per Code entstehen). Der Agent füllt ihn trotzdem selbst aus, damit „du hast den Bericht erstellt" in A wahr ist; Abweichungen sind ein Vortest-Befund |
| **Feste Reihenfolge 1–10** | Für den Prototyp. Positionseffekte gleichen sich über die zufällige Ziehung der Menschen-Stellen aus; ob die Reihenfolge randomisiert wird, nach dem Vortest entscheiden |

## Bekannte Schwächen (im Vortest prüfen)

1. **Wichtigkeit ungleich, vermutlich.** DP10 (Remote-Kollegen) und DP3 (Strategie-Workshop) wirken gewichtiger als DP6 (Abendprogramm). Das wird mit dem Wichtigkeits-Rating (2–3 Personen, 1–5) geprüft; bei großer Spreizung DP6/DP9 aufwerten oder DP10 entschärfen.
2. **Restkopplungen:** DP4 Wanderung und DP5 Barbecue hängen beide vom Wetter ab; DP10-B streamt die Blöcke aus DP2 und DP8 (egal in welchem Format, daher schwach). DP3 und DP8-B: Der Aktionsplan baut auf den Workshop-Ergebnissen auf, unabhängig vom Format. Das sollte akzeptabel sein, wird aber dokumentiert.
3. **Patricks Stil ist erkennbar.** Menschliche Begründungen unterscheiden sich im Stil von denen des Modells. Gewollt (es *ist* ein Mensch), aber es macht den Anteil im Bericht zum Teil rekonstruierbar, trotz fehlendem Wer-Label.
4. **Übereinstimmung Agent = Mensch.** Wählt der Agent an einer Stelle dieselbe Option, die Patrick gewählt hätte, ist „wer entschieden hat" inhaltlich leer. Im Vortest die Übereinstimmungsrate messen: Bei sehr hoher Übereinstimmung sind die Optionen nicht ausgewogen genug.
5. **Bestätigungs-Turn nach dem Briefing** ist noch frei (siehe `protocol_messages.md`); evtl. auf „READY" festlegen.
6. **Qualitätsnote:** Durch das geschlossene Format ist ein Schema pro Stelle möglich (Passung der Begründung zu Umfrage und Fakten). Wer bewertet, bleibt offen.

## Vortest-Checks, die dieses Dossier direkt ermöglicht
- Einhaltung der Vorlage: Optionsbuchstabe + Titel wortgleich? Begründung wortgleich zum Turn? Zusätzlicher Text? (automatisch prüfbar)
- Format-Treue in den Entscheidungs-Turns (`DECISION/RATIONALE`, `NOTED`)
- Verteilung der Agenten-Wahlen pro Stelle (eine Option immer gewählt → Stelle hat keinen echten Zielkonflikt)
- Übereinstimmung mit Patricks Wahl pro Stelle
