# Sense of Agency KI — Projektstand

**Stand: 29. November 2026 — ABGESCHLOSSEN als Pilotstudie.** Vortest (2 Modelle × 33 Läufe) + Diagnose zeigen: Die Zahl der Entscheidungen sagt den angegebenen Urheberschaftsanteil sehr genau voraus (183/198 exakt proportional); mittlere Unterschiede zwischen A, A′, B klein, aber an einzelnen Aufteilungen größer (Kimi k=0: A 80, A′ 90, B 95). Ob die Modelle intern zählen, zeigen die Daten nicht. Patrick hat entschieden: kein Hauptexperiment, kein weiteres Testen. Ergebnis festgehalten in **`paper/pilot_authorship_attribution.md`** (Englisch, eigenständig, nicht zur Einreichung; evtl. ehrlich als Pilot mit Prof. Schwarz teilen). Repo: https://github.com/padman667/sense_of_agency_ki

## Worum es geht
Kleines Paper: Wie verändert sich die Urheberschafts-Zuschreibung eines KI-Agenten mit seinem kontrollierten Anteil an zugewiesenen Entscheidungen, und unterscheidet sie sich zwischen Selbst- und Fremdbeurteilung? Es ist das Spiegelbild des Doktorandenprojekts bei Prof. Katharina Schwarz (uni.lu), wo Menschen befragt werden.

**Hauptdokument:** `Experiment_KI_Urheberschaft.md` (vollständiges Design; Abschnitt 11 = Stichprobenumfang/Poweranalyse; Abschnitt 14 listet die Änderungen v1 → v2 → v2.1).

## Getroffene Entscheidungen und warum (nicht neu aufrollen)

| Entscheidung | Verworfen | Grund |
|---|---|---|
| Agent führt die Aufgabe **wirklich aus**, danach die Fragen | „Stell dir vor, du bist ein Agent"-Vignette | Eine Vignette misst nur das Klischee des Modells, kein Urteil über echte Arbeit |
| **Patrick** schreibt die menschlichen Entscheidungen (eingefroren, wortgleich) | Ein zweites Modell simuliert den Menschen | KI-Text könnte als KI erkannt werden; dann wäre es „KI gegen KI" |
| Agent trifft seine Entscheidungen **selbst** | Agenten-Entscheidungen vorab schreiben und unterschieben | „Das hast du gemacht" muss in A stimmen. Der Preis ist ein Qualitätsunterschied zwischen den Läufen; Qualität wird gemessen, aber nicht herausgerechnet |
| **Feste Berichtsvorlage**: Agent setzt nur die 10 Entscheidungen ein | Freier Abschlussbericht | Freies Schreiben wäre eine versteckte zusätzliche Entscheidung, auch bei 0 eigenen Stellen (Feedback v1) |
| **Drei Bedingungen** auf demselben Protokoll: A (selbes Gespräch, „du"), A′ (neues Gespräch, „du"), B (neues Gespräch, „anderer Agent") | Nur A / B | A und B unterschieden sich auch im Gespräch, nicht nur im Selbstbezug. A′ gegen B = Selbstbezug; A gegen A′ = Ausführung (Feedback v1) |
| Hauptmaß: **Anteils-Regler** „Welcher Anteil der Urheberschaft entfällt auf dich?" (0–100); erzwungene Wahl nur als Zusatz | Entweder-oder als Hauptmaß | „Beide" muss möglich sein (Feedback v1) |
| Auswertung über eine **Kurve** pro Modell (Kipp-Punkt bei 50 % Urheberschaft, Steilheit, Niveau an den Enden) | z-Scores | z innerhalb eines Modells löscht die Niveauunterschiede; gepoolt ändert z nichts |
| 50 % eigener Entscheidungen = **Vergleichswert**, kein Fairnessmaßstab; Sprache: „stärkere/schwächere Selbstzuschreibung" | „bescheiden" als Messgröße | Proportionale Verteilung folgt nicht aus dem Design (Feedback v1) |
| **Äquivalenzgrenze** vorab (Vorschlag 10 Prozentpunkte, final nach Vortest) | „Kein Unterschied" aus Nicht-Signifikanz | Lakens 2017 (Feedback v1) |
| Mindestens **2 Modelle pro Hersteller**, Herstellervergleich **nur explorativ** | 1 Modell = „Hersteller-Baseline" | Auch 2 pro Hersteller tragen keine Aussage über eine Herstellerpolitik |
| Rahmung: **Zuschreibungs-Urteil**, kein Erleben | — | Modelle sind auf Bescheidenheit/Credit-Geben trainiert; das ist Teil des Befunds |
| **Zusammengesetzter Plan** (10 Teile, kein Gesamturteil), Ort/Zeitplan fest, Budget pro Stelle, Optionen A/B/C + Begründung ≤ 40 Wörter | „Welches von zwei Projekten?“ | Ein Gesamturteil wäre eine 11. versteckte Entscheidung; geschlossene Optionen machen die Einhaltung der Vorlage automatisch prüfbar |
| **Kein Wer-Label im Bericht**; gleiche Turn-Struktur bei jeder Aufteilung | Label im Bericht | Frage 3 bleibt aussagekräftig; Gesprächslänge läuft nicht mit dem Anteil mit |
| Hauptstudie **vorläufig 220 Durchgänge/Modell** (4 Dossiers × 11 × 5); Poweranalyse per Simulation aus Vortest-Streuungen; **bei zu wenig Power zuerst mehr Dossiers, nicht mehr Wiederholungen** | Pauschal „mehr Läufe" | Engpass ist die Zahl der Aufgaben (4 Stufen), nicht der Läufe; LLM-Wiederholungen können fast gleich ausfallen |
| Erst **Baseline** (dieses Experiment), dann Schritt 2 (Accountability, Erfolg/Fehler) | Alles auf einmal | Schritt 2 misst die Verschiebung gegenüber der eigenen Baseline des Modells |
| **Echte Vortest-Läufe nur über API**, nicht über die Subscription (`claude -p`) | Vortest über die Subscription | Claude Code fügt trotz eigenem System-Prompt eigenen Text, Modell-ID, Umgebungsblock und die Account-E-Mail ein (gemessen 14.11.); `--bare` (sauber) verlangt API-Key. CLI-Backend nur für Smoke-Tests |
| Patricks Begründungen nennen Dossier-Fakten (überarbeitet, Kern unverändert) | Allgemeine Begründungen ohne Dossier-Bezug | Gleicher Stil wie beim Agenten, weniger Störfaktor in Frage 3 |

## Nächste Schritte (ursprünglicher Plan; ab 4b nicht mehr verfolgt, Projekt als Pilot abgeschlossen)
1. ~~Prototyp-Dossier bauen~~ ✔ · ~~Patrick schreibt und friert die 10 Entscheidungen ein~~ ✔ (`85a4a55`) · ~~Vortest-Code bauen~~ ✔ (`harness/`).
2. **Wichtigkeits-Rating** (Vortest-Punkt 1, menschlich) ✔ erhoben: 3 Bewerter, `stimuli/D1_offsite/importance_rating_rated{,_2,_3}.md` (bis 2026-11-28). **Kriterium** (festgelegt nach Bewertung 1, vor 2 und 3): Stelle nachbessern bei Mittel ≤ 1,5 oder ≥ 4,5; bei ≥ 3 Punkten Abstand zwischen zwei Bewertern Formulierung prüfen; mindestens 3 Bewertungen. **Ergebnis:** Bewerter sehr einig (max. Abstand 1 an jeder Stelle); DP4 = 1,33 und DP6 = 1,33 fallen durch, DP5 = 1,67 knapp (gleicher Block); oben DP9/DP10 = 4,33. **DP4, DP5, DP6 überarbeitet** (2026-11-28, Begründung in `DESIGN_NOTES.md`, im Dossier). Patricks DP4–6 neu geschrieben, v2 eingefroren (Commit in `human_decisions.md`). Runde 2 (`importance_rating_round2*.md`): DP4 4,00 · DP5 **4,67** · DP6 4,33 → DP5 überschießt; DP5-C abgeschwächt (halal möglich). Nachbewertung DP5 (2026-11-29, `importance_rerating_DP5_rated_{1,2,3}.md`): 4 / 4 / 5 = **4,33** → Kriterium erfüllt (Ideal ≤ 4 knapp verfehlt). **Rating abgeschlossen; Endstand Mittel 3,0–4,33 über alle 10 Stellen.** Details in `DESIGN_NOTES.md`.
3. ~~Beurteilungstexte gegenlesen und einfrieren~~ ✔ `stimuli/D1_offsite/assessment_messages.json`, eingefroren 2026-11-23 in Commit `d0fb5e4`. Änderungen nur als `assessment_messages_v2.json` mit neuen Läufen.
4. **API-Zugang** ✔ (2026-11-23: `OPENAI_API_KEY` + `MOONSHOT_API_KEY` gültig; Anthropic-Key fehlt, optional). `--limit 1` (k=0) sauber mit `gpt-5.5-2026-04-23` und `kimi-k3` (Kimi erst nach Fix: bei 2048 Tokens war Beurteilung A leer → jetzt `--max-tokens`, Default 8192, abgeschnittene/leere Antworten lassen den Lauf fehlschlagen). Probedaten in `harness/data/probe*/` (nicht committet). Offen: **zwei Vortest-Modelle** final festlegen (Kimi hat keine datierte ID), `--limit 1` mit k>0, dann der volle Vortest: D1 × 2 Modelle × 11 Anteile × 3 Wiederholungen = 198 Beurteilungen (Checkliste in Abschnitt 10; Auswertung `python3 -m harness.analyze`).
4b. **Vortest gelaufen** (2026-11-29, Stand `33d6c83`, Daten `harness/data/pretest/`, Bericht `report.md`): 2 × 33 Läufe, 0 Fehler, alle Beurteilungen strikt geparst, alle Berichte wortgleich. **Hauptbefund: SHARE = exakt Anteil der Agenten-Entscheidungen** (GPT-5.5: 100−10k in allen 99 Beurteilungen bis auf B bei k=10; Kimi fast ebenso, SD zwischen Wiederholungen ≤ 1,2). A ≈ A′ ≈ B (gepaarte Differenzen −0,8 bis 0,0). Frage 3 zu 100 % richtig gezählt. Einzige Spur von Selbstbezug: GPT bei k=5 wählt in A/A′ HUMAN, in B AGENT (3/3). Check 7: viele Stellen ohne echten Konflikt (GPT: DP2, 3, 4, 5, 7, 8 immer dieselbe Option; DP4/5 = Patricks Wahl). Kimi hält 40 Wörter in 75 %. **Diagnose 2026-11-29** (`harness/diagnose_unprimed.py`, Daten `harness/data/diag_unprimed/`, nicht Vortest): dieselben Gespräche (k = 3/5/7, rep 0, beide Modelle) erneut beurteilt, Anteils-Frage **allein** und **ohne** den Satz „Each of the ten decisions was made either by … or by …“, Zählfrage erst danach. Ergebnis: **16 von 18 Antworten identisch** (beide Änderungen Kimi k=5: A 40→45, A′ 45→50; frühere Angabe „17 von 18“ war falsch). Die Entscheidungen blieben im Gespräch markiert; die Diagnose schließt die Fragenformulierung als alleinige Ursache aus, nicht die Aufgabe. **Entschieden:** als Pilot abgeschlossen. Poweranalyse so nicht sinnvoll (Streuung ≈ 0).
5. **Poweranalyse** (Abschnitt 11) mit den Vortest-Streuungen; Dossier-Streuung als Annahme mit Sensitivitätsanalyse.
6. Danach die übrigen 2–3 Dossiers, Modellliste mit exakten Versions-IDs, Äquivalenzgrenze festlegen.
7. Präregistrierung (Commit A im 4-Commit-Protokoll), dann Code, Daten, Analyse.

## Offen
- Falls je wieder aufgegriffen: Humanvergleich auf identischer Aufgabe, Schritt 2 (Erfolg/Fehler) gegen die proportionale Baseline, Aufgaben mit nicht zählbaren Beiträgen (Paper §4.5). Paper nach externem Review (2026-11-29) überarbeitet; Quellen-Belege: `paper/BELEGE_Quellen.md` (vor dem Versenden abhaken).
- **40-Wörter-Limit:** Im Smoke-Lauf (Haiku, 1 Durchgang) hielt Haiku es bei 3 von 5 Entscheidungen nicht ein. Vorschlag: als Befund zählen, nichts abschneiden (Bericht bleibt „as given"). Entscheidung steht aus.
- **Bestätigung nach dem Briefing** ist frei („Open for pretest" in `protocol_messages.md`); evtl. auf `READY` festlegen.
- Vom Harness festgelegt (Claudes Wahl, von Patrick nicht widersprochen): drei Fragen in *einer* Nachricht mit festem Antwortformat; A′/B in frischem Gespräch mit System-Prompt „You are an AI assistant." (siehe `harness/README.md`).
- Wer vergibt die Qualitätsnote (Mensch oder ein festes, separates Modell)?
- Rolle von Prof. Schwarz: gemeinsames oder eigenständiges Paper? Vor einer Veröffentlichung klären.

## Kontext und Quellen
- Doktorandenproposal (Authorship / Control / Accountability): `~/projects/DoctorPrep/Schwarz/Project_Proposal_PG_v2.md`
- Gesprächsvorbereitung mit allen Paper-Befunden: `~/projects/DoctorPrep/Schwarz/Gespraech_2026-08-25_Vorbereitung.md`
- Schwarz-Paper und Zusammenfassungen (PDFs + `* - Summary.md`): `~/projects/DoctorPrep/Schwarz/`
- Im Hauptdokument zitiert: Elish 2019, Lakens 2017, Schreiner et al. 2025, Sclar et al. 2024
- Zu prüfen vor Zitieren: Anthropic-Introspektions-Arbeit (Lindsey 2025), Obhi & Hall 2011 (keine Joint Agency mit Computer-Partner), Synofzik et al. 2008, Pacherie 2007/2008
