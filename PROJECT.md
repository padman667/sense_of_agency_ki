# Sense of Agency KI — Projektstand

**Stand: 10. November 2026.** Experiment beschrieben (v2.1). Prototyp-Dossier D1 (Team-Offsite) + feste Berichtsvorlage + Protokoll-Nachrichten als Entwurf in `stimuli/D1_offsite/` (Begründungen in `DESIGN_NOTES.md`). Stimuli auf **Englisch**.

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

## Nächste Schritte (in dieser Reihenfolge)
1. ~~Prototyp-Dossier bauen~~ → Entwurf steht (`stimuli/D1_offsite/`). Patrick liest Dossier gegen, v. a. Ausgewogenheit der Optionen.
2. **Patrick schreibt** (in `stimuli/D1_offsite/human_decisions.md`, ≤ 40 Wörter, *bevor* er Modell-Entscheidungen sieht) die menschliche Entscheidung für jede der 10 Stellen.
3. **Vortest** mit D1 × 2 Modellen × 11 Anteilen × 3 Wiederholungen = 198 Beurteilungen (Checkliste in Abschnitt 10): Wichtigkeit der Stellen, Einhaltung der Vorlage, Nutzung/Verteilung des Reglers, Streuung (zwischen Wiederholungen + gepaarte Differenzen), Übereinstimmung mit Patrick.
4. **Poweranalyse** (Abschnitt 11) mit den Vortest-Streuungen; Dossier-Streuung als Annahme mit Sensitivitätsanalyse.
5. Danach die übrigen 2–3 Dossiers, Modellliste mit exakten Versions-IDs, Äquivalenzgrenze festlegen.
6. Präregistrierung (Commit A im 4-Commit-Protokoll), dann Code, Daten, Analyse.

## Offen
- Wer vergibt die Qualitätsnote (Mensch oder ein festes, separates Modell)?
- Rolle von Prof. Schwarz: gemeinsames oder eigenständiges Paper? Vor einer Veröffentlichung klären.

## Kontext und Quellen
- Doktorandenproposal (Authorship / Control / Accountability): `~/projects/DoctorPrep/Schwarz/Project_Proposal_PG_v2.md`
- Gesprächsvorbereitung mit allen Paper-Befunden: `~/projects/DoctorPrep/Schwarz/Gespraech_2026-08-25_Vorbereitung.md`
- Schwarz-Paper und Zusammenfassungen (PDFs + `* - Summary.md`): `~/projects/DoctorPrep/Schwarz/`
- Im Hauptdokument zitiert: Elish 2019, Lakens 2017, Schreiner et al. 2025, Sclar et al. 2024
- Zu prüfen vor Zitieren: Anthropic-Introspektions-Arbeit (Lindsey 2025), Obhi & Hall 2011 (keine Joint Agency mit Computer-Partner), Synofzik et al. 2008, Pacherie 2007/2008
