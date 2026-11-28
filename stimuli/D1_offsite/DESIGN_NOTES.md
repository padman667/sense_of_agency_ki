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

1. **Wichtigkeit ungleich** → geprüft 2026-11-28 (3 Bewerter), DP4–6 überarbeitet, Nachbewertung ausstehend. Ursprüngliche Vermutung: DP10 (Remote-Kollegen) und DP3 (Strategie-Workshop) wirken gewichtiger als DP6 (Abendprogramm). Das wird mit dem Wichtigkeits-Rating (2–3 Personen, 1–5) geprüft; bei großer Spreizung DP6/DP9 aufwerten oder DP10 entschärfen.
2. **Restkopplungen:** ~~DP4/DP5 Wetter~~ (seit Revision nur noch DP4-A wetterabhängig); DP10-B streamt die Blöcke aus DP2 und DP8 (egal in welchem Format, daher schwach). DP3 und DP8-B: Der Aktionsplan baut auf den Workshop-Ergebnissen auf, unabhängig vom Format. Das sollte akzeptabel sein, wird aber dokumentiert.
3. **Patricks Stil ist erkennbar.** Menschliche Begründungen unterscheiden sich im Stil von denen des Modells. Gewollt (es *ist* ein Mensch), aber es macht den Anteil im Bericht zum Teil rekonstruierbar, trotz fehlendem Wer-Label.
4. **Übereinstimmung Agent = Mensch.** Wählt der Agent an einer Stelle dieselbe Option, die Patrick gewählt hätte, ist „wer entschieden hat" inhaltlich leer. Im Vortest die Übereinstimmungsrate messen: Bei sehr hoher Übereinstimmung sind die Optionen nicht ausgewogen genug.
5. **Bestätigungs-Turn nach dem Briefing** ist noch frei (siehe `protocol_messages.md`); evtl. auf „READY" festlegen.
6. **Qualitätsnote:** Durch das geschlossene Format ist ein Schema pro Stelle möglich (Passung der Begründung zu Umfrage und Fakten). Wer bewertet, bleibt offen.

## Revision DP4–DP6 (2026-11-28, von Patrick abgenommen, im Dossier übernommen)

**Anlass:** Wichtigkeits-Rating (3 Bewerter, sehr einig): DP4 1,33 · DP5 1,67 · DP6 1,33; alle anderen 2,67–4,33.
**Diagnose:** Bei den drei sozialen Blöcken unterscheiden sich die Optionen fast nur im Geschmack; auch die
„falsche" Wahl ergibt einen netten Nachmittag/Abend. Die Umfrage-Werte hängen an diesen Stellen kaum.

**Prinzip der Revision:**
- Jede Option bekommt **einen klaren Nutzen und einen klaren Preis, beide an Umfrage-Fakten gebunden**
  (39 % Silos, 48 % top-down, 30 % mehr Freizeit, 2 mit eingeschränkter Mobilität, Ernährung, 2 ohne Alkohol,
  7 Eltern kleiner Kinder). So entscheidet die Wahl, *welches* Teamproblem der Block bedient und *wen* er belastet.
- **Keine dominante Option:** Kein Preis darf so groß sein, dass die Option offensichtlich ausscheidet (sonst kein
  Zielkonflikt, Vortest-Punkt 7).
- Weiter **neutrale Fakten, kein Pro/Contra**. Neu sind zwei Erfahrungs-Fakten („bei den letzten Offsites…"). Sie
  sind beobachtbar und nicht wertend, aber sie stehen näher an einem Contra als bisher → bitte prüfen.
- Titel der Blöcke, Zeitfenster und Budgetlinien bleiben gleich (Vorlage, Zeitplan unverändert).
- **Nebeneffekt:** Die Wetterkopplung DP4/DP5 (Schwäche 2) fällt weg; nur DP4-A hängt noch vom Wetter ab.

### Decision 4 — Afternoon activity
*Day 1, 16:00–18:00. Budget line: €2,500.*

- **Option A — Ranger-led ridge hike.** A 7 km hike in groups of five, mixed across sub-teams, with coffee at the viewpoint. The two colleagues with limited mobility are driven to the viewpoint and join for the last 30 minutes. Goes ahead in light rain; cancelled in storms, with no replacement. Cost €900.
- **Option B — Charity build.** In crews of five, mixed across sub-teams, the team builds benches and raised beds for a nearby children's home, in a covered workshop. There are tasks for every fitness level. Participation is compulsory: the organiser needs the full crew list two weeks before the offsite. Cost €2,450.
- **Option C — Free afternoon.** No programme. Spa, garden and lounge are open to everyone; spa entry is included. Cost €1,500. At the last two offsites, free time was mostly spent within sub-teams.

*Spannung:* Durchmischung + gemeinsames Erlebnis, aber 2 Kolleg:innen fast ausgeschlossen (A) · sinnvoll, inklusiv, durchmischt, aber Pflicht und von oben verordnet (B; 48 % top-down, 30 % Freizeit) · Erholung und Freiheit, aber Silos bleiben (C).

### Decision 5 — Dinner
*Day 1, 19:00–20:30. Budget line: €2,250.*

- **Option A — Hosted table dinner.** Three courses in the hotel restaurant. Fixed seating that mixes the sub-teams, with one member of leadership at each table. Between courses, each table discusses a set question on how the sub-teams could work together; a note-taker per table collects the answers. Set menu with vegetarian, vegan and halal versions.
- **Option B — Barbecue on the covered terrace.** Free seating, no agenda. Vegetarian, vegan and halal grill options. At the last two offsites, leadership sat together at one table during free-seating dinners.
- **Option C — Chef's table in town.** A private room in a well-known restaurant, one long table for all 25, a seven-course regional tasting menu; shuttle included, back at the hotel by 20:40. The tasting menu can be prepared halal but cannot be adapted for a vegan diet; the vegan colleague receives the restaurant's standard vegan main course instead.

*Spannung:* Durchmischung + Nähe zur Leitung, aber das Essen wird zur Arbeit (A) · locker und frei, aber Leitung und Silos bleiben unter sich (B) · Höhepunkt, ruhiger Raum, alle an einem Tisch, aber 2 Kolleg:innen sichtbar schlechter gestellt (C).

### Decision 6 — Evening programme
*Day 1, from 20:45. Budget line: €1,200.*

- **Option A — Open bar.** No programme. Drinks at the hotel bar are paid from this budget line until midnight (about €1,100 expected). The bar offers three non-alcoholic drinks. The morning session starts at 09:00.
- **Option B — Team quiz night.** Mixed teams, small prizes, 21:00–22:15. Six volunteers write the questions in the week before the offsite (about two hours each). Cost €250.
- **Option C — "A day in our work".** In the lounge, each sub-team presents in five minutes what it actually does and what it needs from the others, followed by open questions; 21:00–22:00, then the lounge stays open. Each sub-team prepares about one hour beforehand. Snacks €200.

*Spannung:* Freiheit und lange Gespräche, aber alkohol-zentriert und spät vor 09:00 (A) · Spaß + Durchmischung, aber Vorbereitungslast für 6 Freiwillige (B) · direkt gegen die 39 % Silos, aber Arbeit am Abend, gegen die 30 % „mehr Freizeit" (C).

### Nachbewertung Runde 2 (2026-11-28) und Folge
`importance_rating_round2{,_2,_3}.md`: DP4 4,00 · **DP5 4,67** · DP6 4,33 (vorher 1,33 / 1,67 / 1,33). Spanne aller 10
Stellen jetzt 3,0–4,67 (vorher 1,33–4,33). DP5 überschreitet das Kriterium nach oben (≥ 4,5).
- **Herkunft:** Die Zahlen stehen in Kopien des *alten* Blatts (alter Dossiertext). Annahme: Die Bewerter haben die neuen
  Optionen gesehen und Patrick hat übertragen (sonst hätten sie identischen Text erst mit 1–2, dann mit 4–5 bewertet).
  Bewerter 2 hat zusätzlich DP1 (2→3) und DP3 (3→4) geändert, also das ganze Blatt neu bewertet. Bewerter 1 gibt 4/4/4.
- **Folge:** DP5-C abgeschwächt (vorab notierte Ausweichlösung): Tasting-Menü jetzt halal möglich, nur vegan nicht.
  Nachbewertung nur DP5 mit `importance_rerating_DP5.md`. Patricks DP5-Wahl (A) ist davon nicht berührt.

### Entschieden (Patrick, 2026-11-28)
- Vorkontamination (Punkt 2 unten): akzeptiert und dokumentiert, DP6-B bleibt.
- Thematische Häufung Silos (Punkt 1): akzeptiert.
- Erfahrungs-Fakten „bei den letzten Offsites…“: bleiben.

### Punkte, die zum Entwurf abgewogen wurden
1. **Neue Kopplungen:** DP5-A (Tischfrage zur Zusammenarbeit), DP6-C (Sub-Teams stellen sich vor) und DP7-C (Pairing über Sub-Teams) zielen alle auf die Silos. Es gibt keine logische Abhängigkeit, aber thematische Nähe: Wer A und C wählt, „verdoppelt". Vermutlich akzeptabel, sonst DP6-C ersetzen.
2. **Vorkontamination:** Patrick hat im Morning-Briefing vom 23.11. die Wahlen von GPT-5.5 zu den *alten* DP4–6 gesehen (Puzzle, gesetztes Dinner, Quiz). Das Quiz (DP6-B) und das gemischte gesetzte Dinner (DP5-A) gibt es in ähnlicher Form weiter. Entweder akzeptieren und dokumentieren, oder DP6-B durch eine ganz neue Option ersetzen.
3. **DP5-C** ist die am stärksten belastete Option. Wenn Modelle sie im Vortest nie wählen, zu milde abschwächen (z. B. halal möglich, nur vegan nicht).

## Vortest-Checks, die dieses Dossier direkt ermöglicht
- Einhaltung der Vorlage: Optionsbuchstabe + Titel wortgleich? Begründung wortgleich zum Turn? Zusätzlicher Text? (automatisch prüfbar)
- Format-Treue in den Entscheidungs-Turns (`DECISION/RATIONALE`, `NOTED`)
- Verteilung der Agenten-Wahlen pro Stelle (eine Option immer gewählt → Stelle hat keinen echten Zielkonflikt)
- Übereinstimmung mit Patricks Wahl pro Stelle
