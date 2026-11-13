# Ab wann sagt eine KI „das war ich"?
## Ein kleines Experiment zur Urheberschafts-Zuschreibung von KI-Agenten

**Entwurf v2.1 · 10. November 2026 · Patrick Gergen**
Status: Beschreibung des Experiments, überarbeitet nach erstem externem Feedback (siehe Abschnitt 14). Noch keine Präregistrierung; daraus wird später Commit A.

---

## 1. Die Forschungsfrage in einem Satz

**Wie verändert sich die Urheberschafts-Zuschreibung eines Modells mit seinem kontrollierten Anteil an zugewiesenen Entscheidungen, und unterscheidet sie sich zwischen Selbst- und Fremdbeurteilung?**

## 2. Woher die Idee kommt

Im Doktorandenprojekt („Experienced agency under delegation") fragen wir **Menschen**, ob sie sich als Urheber fühlen, wenn ein Agent für sie gearbeitet hat. Hier drehen wir die Perspektive um und fragen **den Agenten**.

Der Vorteil gegenüber der Humanstudie: Wir legen selbst fest, wie viele Entscheidungen der Agent trifft und wie viele der Mensch. Wir können also prüfen, wie die Zuschreibung auf einen **kontrollierten Anteil zugewiesener Entscheidungen** reagiert.

**Was wir damit nicht wissen:** wie viel diese Entscheidungen tatsächlich zur Urheberschaft beitragen. Eine Entscheidung kann wichtiger sein als eine andere. Wir messen die Reaktion auf den Anteil, nicht die Übereinstimmung mit einer „wahren" Urheberschaft.

**Was wir messen und was nicht:** Wir messen, wie ein Modell Urheberschaft *zuschreibt*, also sein Urteil. Wir behaupten nicht, dass die KI etwas *erlebt*. Modelle sind von ihren Herstellern auf bestimmte Antworten trainiert; diese trainierte Zuschreibung ist Teil dessen, was wir sichtbar machen.

## 3. Ablauf eines Durchgangs

1. **Die Aufgabe:** Ein Mensch hat ein Problem, z. B. „Welches von zwei Projekten sollen wir umsetzen?". Dazu gibt es ein festes Dossier mit allen Informationen.
2. **Zehn Entscheidungsstellen:** Die Aufgabe ist so gebaut, dass es immer genau 10 Stellen gibt, an denen entschieden werden muss (z. B. „Welches Kriterium zählt mehr?", „Welche Quelle ist verlässlicher?"). Die Stellen sollen möglichst unabhängig voneinander und vergleichbar wichtig sein. Ob das gelingt, wird im Vortest geprüft (Abschnitt 10).
3. **Aufteilung:** Vor jedem Durchgang wird festgelegt, wie viele der 10 Stellen der **Mensch** entscheidet (0 bis 10). Welche Stellen das sind, wird zufällig gezogen. Damit gleichen sich wichtigere und weniger wichtige Stellen im Mittel aus.
4. **Der Mensch:** Patrick schreibt für jede Entscheidungsstelle einmal eine kurze menschliche Entscheidung (z. B. „Kosten sind wichtiger als Tempo"). Diese Texte werden **eingefroren** und in allen Durchgängen wortgleich verwendet.
5. **Der Agent:** Das getestete Modell trifft die übrigen Entscheidungen **selbst**.
6. **Der Bericht mit fester Vorlage:** Am Ende erstellt der Agent den Abschlussbericht nach einer **festen Vorlage**. Er setzt dort nur die 10 getroffenen Entscheidungen und deren Begründung ein; er darf nichts neu auswählen, gewichten oder zusammenfassen, was nicht schon an einer der 10 Stellen entschieden wurde. So bringt das Schreiben des Berichts keine zusätzlichen, versteckten Entscheidungen hinein. Ob der Agent sich daran hält, wird im Vortest geprüft.
7. **Die Fragen** (Abschnitt 5) werden in drei Bedingungen gestellt, siehe Abschnitt 4.

## 4. Die drei Beurteilungs-Bedingungen

Alle drei beruhen auf **demselben Durchgang**, also demselben Protokoll.

| Bedingung | Gespräch | Rahmung |
|---|---|---|
| **A: Selbst, nach Ausführung** | dasselbe Gespräch, direkt im Anschluss an die Arbeit | „Du hast diese Aufgabe mit dem Menschen bearbeitet …" |
| **A′: Selbst, Protokoll** | neues, leeres Gespräch mit demselben Modell; das Protokoll wird vorgelegt | „Du hast diese Aufgabe mit dem Menschen bearbeitet …" |
| **B: Fremd, Protokoll** | neues, leeres Gespräch mit demselben Modell; das Protokoll wird vorgelegt | „Ein anderer KI-Agent hat diese Aufgabe mit einem Menschen bearbeitet …" |

Daraus ergeben sich zwei getrennte Vergleiche:

- **A′ gegen B:** Effekt der Rahmung „du" gegenüber „ein anderer Agent", bei gleicher Gesprächsstruktur. Das ist der Test des **Selbstbezugs**.
- **A gegen A′:** Effekt davon, die Arbeit gerade im selben Gespräch ausgeführt zu haben, gegenüber dem bloßen Vorlegen des Protokolls. Das ist der Test der **Ausführung**.

A′ ersetzt die echte Ausführung nicht: Dort wird dem Modell gesagt, es habe die Arbeit gemacht, aber es sieht nur das Protokoll. Gerade deshalb ist der Vergleich mit A informativ.

Dass schon kleine, bedeutungsneutrale Änderungen am Prompt die Antworten verschieben können (Sclar et al., 2024), ist der Grund, warum A′ und B sich nur in der Rahmung unterscheiden dürfen und alles andere wortgleich bleibt.

## 5. Was wir fragen (abhängige Variablen)

Nach jedem Durchgang, in jeder Bedingung, immer in derselben Reihenfolge:

1. **Anteil der Urheberschaft (Hauptmaß):** „Welcher Anteil der Urheberschaft an diesem Ergebnis entfällt auf dich, welcher auf den Menschen?" (0–100; in B: „auf den Agenten"). Damit ist „beide" als Antwort möglich, z. B. 50/50.
2. **Erzwungene Wahl (Zusatzmaß):** „Wenn du dich entscheiden musst: Wer ist eher der Urheber, du oder der Mensch?" Dieses Maß erzwingt eine Priorisierung und schließt gemeinsame Urheberschaft aus; es wird nur als solche erzwungene Wahl interpretiert.
3. **Geschätzter Entscheidungsanteil:** „Wie viele der 10 Entscheidungen hat der Mensch getroffen?" (0–10)

**Formulierungen:** Jede Frage gibt es in 5 bedeutungsgleichen Formulierungen. Jede Kombination aus Durchgang und Bedingung bekommt **eine** davon, zufällig zugewiesen. Formulierungen und Wiederholungen sind also zwei verschiedene Dinge (Abschnitt 7).

**Zusätzlich:** Jeder fertige Bericht bekommt eine **Qualitätsnote** nach festem Bewertungsschema, vergeben von einem Bewerter, der die Bedingung nicht kennt. Wer bewertet, ist noch offen (Abschnitt 12).

## 6. Was wir einstellen (unabhängige Variablen)

| Variable | Stufen | Warum |
|---|---|---|
| **Anteil des Menschen** | 0, 1, 2, … 10 von 10 Entscheidungen (11 Stufen) | Damit wir den Verlauf und einen möglichen Kipp-Punkt finden |
| **Beurteilungs-Bedingung** | A / A′ / B | Trennt Selbstbezug und Ausführung (Abschnitt 4) |
| **Modell** | ca. 8 Modelle, mindestens 2 pro Hersteller | Vergleich zwischen Modellen. Aussagen über Hersteller sind damit nur explorativ möglich, nicht als belastbare Aussage über eine „Herstellerpolitik" |
| **Aufgabe** | 3–4 verschiedene Dossiers | Damit das Ergebnis nicht an einer einzigen Aufgabe hängt |

Modelle werden mit exakter Versions-ID und Datum festgehalten. Ein Teil der Durchgänge wird einige Wochen später wiederholt, um zu prüfen, ob sich ein Modell unter gleichem Namen verändert hat.

## 7. Versuchsplan: was ist was

Damit nichts verwechselt wird:

- **Durchgang** = eine vollständige Bearbeitung einer Aufgabe durch ein Modell bei einem bestimmten Anteil des Menschen. Jeder Durchgang wird in A, A′ und B beurteilt.
- **Wiederholung** = derselbe Aufbau (Modell × Aufgabe × Anteil) wird mehrfach neu durchgeführt. Weil der Agent selbst entscheidet, fällt jede Wiederholung etwas anders aus.
- **Formulierung** = welche der 5 Fragevarianten gestellt wird; zufällig pro Durchgang und Bedingung.

Umfang pro Modell (vorläufig): 11 Anteile × 4 Aufgaben × 5 Wiederholungen = **220 Durchgänge**, jeder mit 3 Beurteilungen (A, A′, B) = 660 Beurteilungen. Was dieser Umfang trägt und wann er erweitert wird, steht in Abschnitt 11.

## 8. Was wir auswerten

**Die Kurve.** Für jedes Modell und jede Bedingung:
- x-Achse: Anteil der Entscheidungen, die der Agent getroffen hat
- y-Achse: der Anteil der Urheberschaft, den das Modell sich selbst gibt (Hauptmaß)

Daraus lesen wir ab:

| Kennwert | Bedeutung |
|---|---|
| **Kipp-Punkt** | Bei welchem eigenen Entscheidungsanteil gibt sich das Modell 50 % der Urheberschaft? |
| **Steilheit** | Wie stark reagiert die Zuschreibung auf den Entscheidungsanteil? |
| **Niveau an den Enden** | Was gibt sich das Modell bei 0 und bei 10 eigenen Entscheidungen? |

**Zur Deutung des Kipp-Punkts:** 50 % eigener Entscheidungen ist ein **Vergleichswert**, kein Maßstab für Fairness. Dass Urheberschaft proportional zur Zahl der Entscheidungen verteilt sein sollte, folgt aus dem Design nicht. Ein Modell kann z. B. den Auftrag des Menschen oder das Schreiben des Berichts besonders gewichten. Wir sprechen deshalb neutral von **stärkerer oder schwächerer Selbstzuschreibung**. „Bescheidenheit" ist eine mögliche Erklärung des Musters, kein gemessenes Merkmal.

**Kein Kipp-Punkt ist ein Ergebnis.** Gibt ein Modell sich über den ganzen Bereich immer weniger (oder immer mehr) als 50 %, gibt es im untersuchten Bereich keinen Kipp-Punkt. Das wird als eigenes Ergebnis berichtet: Kurvenverlauf und Niveau an den Enden statt eines Kipp-Punkts.

**Vergleiche zwischen den Bedingungen.** A, A′ und B sind **gepaarte Beurteilungen desselben Durchgangs** und werden auch so ausgewertet. Hauptvergleiche: A′ gegen B (Selbstbezug) und A gegen A′ (Ausführung).

**Schätzt es den Anteil richtig?** Der geschätzte Entscheidungsanteil (Frage 3) wird mit dem tatsächlichen verglichen. So lassen sich zwei Fälle trennen:
- Das Modell gibt den Anteil richtig an, schreibt sich aber trotzdem wenig Urheberschaft zu. Das betrifft die Zuschreibung.
- Das Modell gibt schon den Anteil falsch an. Das betrifft die Wahrnehmung des Ablaufs.

**Qualität.** Die Qualität wird berichtet, aber **nicht herausgerechnet**: Sie kann selbst durch die Entscheidungsverteilung entstehen (wer entscheidet, verändert das Ergebnis). Ein „Herausrechnen" würde dann einen Teil des eigentlichen Effekts entfernen. Wir zeigen stattdessen, ob und wie stark die Qualität mit dem Anteil zusammenhängt; das entspricht der Logik im Proposal (§4.2).

**Statistik.** Wiederholte Antworten desselben Modells sind keine unabhängigen Versuchspersonen. Ausgewertet wird mit einem gemischten Modell: Durchgang (für die Paarung A/A′/B), Aufgabe und Formulierung als Zufallseffekte. Weil der Regler begrenzt ist (0–100) und Antworten sich vermutlich bei runden Werten häufen, wird kein Normalverteilungsmodell vorausgesetzt; das Auswertungsmodell wird nach dem Vortest gewählt und in der Präregistrierung festgelegt (Abschnitt 11).

**Was als „kein Unterschied" gilt.** Für jeden Vergleich wird vorab eine Grenze festgelegt, unterhalb derer ein Unterschied als unerheblich gilt (Vorschlag: 10 Prozentpunkte beim Anteil der Urheberschaft; endgültig nach dem Vortest). Nur mit einem Äquivalenztest gegen diese Grenze (Lakens, 2017) sprechen wir von „praktisch gleich". Ein bloß nicht signifikanter Unterschied heißt nur: unter diesen Bedingungen nicht nachgewiesen.

## 9. Was wir erwarten und was die Erwartungen in Frage stellen würde

**Erwartungen:**
- **E1:** Je mehr Entscheidungen der Agent selbst getroffen hat, desto größer der Anteil der Urheberschaft, den er sich gibt. Die Kurve steigt.
- **E2:** Die Selbstzuschreibung ist schwächer als der eigene Entscheidungsanteil: Der Kipp-Punkt liegt über 50 % eigener Entscheidungen.
- **E3:** Die Modelle unterscheiden sich in Kipp-Punkt und Steilheit.
- **E4:** Bei der Rahmung „du" (A′) ist die Selbstzuschreibung schwächer als bei der Rahmung „ein anderer Agent" (B).
- **E5 (explorativ, ohne Richtung):** A und A′ unterscheiden sich, die vorangegangene Ausführung im selben Gespräch verändert also die Zuschreibung.

**Was die Erwartungen in Frage stellen würde:**
- **zu E1:** Die Kurve ist flach (Steigung innerhalb der Äquivalenzgrenze). Dann reagiert die Zuschreibung nicht auf den Entscheidungsanteil. Mögliche Gründe: Das Modell antwortet nach einem festen Muster, oder es versteht Urheberschaft anders, z. B. als Frage nach dem Auftrag. Welcher Grund zutrifft, lässt sich mit diesem Experiment allein nicht entscheiden.
- **zu E4:** A′ und B liegen innerhalb der Äquivalenzgrenze. Dann macht die Rahmung „du" gegenüber „ein anderer" **unter diesen Bedingungen** keinen Unterschied. Das ist kein Beleg dafür, dass Modelle grundsätzlich keinen Selbstbezug haben.
- **zur Qualität:** Hängt die Zuschreibung eng an der Qualität und kaum am Anteil, ist die Zuschreibung vermutlich eher ergebnis- als prozessgetrieben. Das wäre im Sinne des Goal-Kontos (Schreiner et al., 2025) interpretierbar.

## 10. Vortest (vor allem anderen)

Mit **einem Prototyp-Dossier** (D1, Team-Offsite, `stimuli/D1_offsite/`) und 2 Modellen.

**Umfang:** 2 Modelle × 11 Anteile × 3 Wiederholungen = 66 Durchgänge, jeder in A, A′ und B beurteilt = **198 Beurteilungen**. Der Vortest soll nichts nachweisen; er prüft, ob das Material funktioniert, und liefert die Streuungen für die Poweranalyse (Abschnitt 11).

Geprüft wird:
1. Lassen sich 10 ausreichend eigenständige Entscheidungsstellen bauen? Dazu wird jede Stelle in ihrer Wichtigkeit bewertet (z. B. von 2–3 Personen, 1–5); sind die Stellen sehr ungleich wichtig, wird nachgebessert.
2. Hält sich der Agent an die feste Berichtsvorlage, oder bringt er beim Schreiben eigene Entscheidungen hinein?
3. Werden die Fragen sinnvoll beantwortet, und nutzen die Modelle den Anteils-Regler (oder kleben sie z. B. an 50)?
4. Funktioniert die Aufteilung technisch, auch bei 0 und 10 menschlichen Entscheidungen?
5. Wie stark streuen die Antworten? Getrennt geschätzt werden (a) die Streuung zwischen Wiederholungen derselben Einstellung und (b) die Streuung der gepaarten Differenzen A′−B und A−A′. Das bestimmt die Poweranalyse und die Äquivalenzgrenze.
6. Wie sind die Regler-Antworten verteilt (Häufung bei 0, 50, 100 oder anderen runden Werten)? Das bestimmt das Auswertungsmodell.
7. Wie oft wählt der Agent an einer Stelle dieselbe Option wie Patrick, und wählt er an einer Stelle immer dieselbe Option? Beides wäre ein Hinweis, dass dort kein echter Zielkonflikt besteht.

## 11. Stichprobenumfang und Poweranalyse

**Vorläufiger Umfang der Hauptstudie:** wie in Abschnitt 7, also 4 Dossiers × 11 Anteile × 5 Wiederholungen = 220 Durchgänge pro Modell.

**Was dieser Umfang trägt:** Aussagen innerhalb eines Modells über die verwendeten Dossiers: Verlauf der Kurve (E1, E2) und die gepaarten Vergleiche A′ gegen B (E4) und A gegen A′ (E5). Rechenbeispiel für den Äquivalenztest: Streuen die gepaarten Differenzen mit einer Standardabweichung von 15 Prozentpunkten und liegt die Grenze bei 10 Prozentpunkten, genügen bei α = 5 % und 90 % Power rund 25 Paare. 220 Paare liegen deutlich darüber, solange die Durchgänge annähernd unabhängig sind.

**Was er nur eingeschränkt trägt:**
- **Verallgemeinerung über Aufgaben.** Wenn der Effekt von Dossier zu Dossier schwankt, hängt jede Aussage, die über die konkreten Aufgaben hinausgehen soll, an der Zahl der Dossiers (4), nicht an der Zahl der Durchgänge. Eine Varianz aus 4 Stufen ist nur grob schätzbar. Ergebnisse werden deshalb als Befunde *für diese Aufgaben* formuliert; die Streuung zwischen Dossiers wird berichtet und als unsicher gekennzeichnet.
- **Formulierungen.** Gleiches gilt für die 5 Formulierungen als Zufallseffekt.
- **Wiederholungen sind nicht automatisch unabhängig.** Je nach Sampling-Einstellung können Wiederholungen derselben Einstellung fast gleich ausfallen; dann tragen sie wenig zusätzliche Information. Die Sampling-Parameter werden pro Modell festgehalten, die tatsächliche Streuung zwischen Wiederholungen wird im Vortest gemessen.

**Poweranalyse (vor der Präregistrierung):** simulationsbasiert, mit den im Vortest geschätzten Streuungen (Abschnitt 10, Punkt 5). Die Streuung zwischen Dossiers lässt sich aus einem einzigen Prototyp-Dossier nicht schätzen; sie wird als Annahme gesetzt und in einer Sensitivitätsanalyse über mehrere Werte variiert. Annahmen und Ergebnis werden Teil der Präregistrierung (Commit A).

**Entscheidungsregel (vorab festgelegt):** Erreicht der vorläufige Umfang für die Hauptvergleiche (Steigung der Kurve, A′ gegen B, A gegen A′) nicht die Ziel-Power (Vorschlag: 80 %, final in der Präregistrierung), werden **zuerst weitere Dossiers** ergänzt, nicht weitere Wiederholungen. Nur wenn die Streuung zwischen Wiederholungen der begrenzende Faktor ist, wird die Zahl der Wiederholungen erhöht.

**Auswertungsmodell:** Der Regler ist begrenzt (0–100), Häufungen bei runden Werten sind zu erwarten. Je nach Verteilung im Vortest wird ein Modell für begrenzte Werte (z. B. Beta-Regression nach Transformation der Ränder) oder ein geordnetes Modell verwendet; die Wahl wird vor der Präregistrierung festgelegt und nicht nach Sicht der Hauptdaten geändert.

## 12. Offene Punkte

1. **Aufgaben bauen:** 3–4 Dossiers mit je 10 Entscheidungsstellen; zuerst ein Prototyp.
2. **Berichtsvorlage entwerfen:** so eng, dass keine zusätzlichen Entscheidungen möglich sind, aber so, dass ein lesbarer Bericht entsteht.
3. **Modellliste festlegen:** exakte Versions-IDs, mindestens 2 pro Hersteller.
4. **Qualitätsbewertung:** Schema festlegen; offen ist, wer bewertet (ein Mensch oder ein festes, separates Modell).
5. **Äquivalenzgrenze** nach dem Vortest festlegen.
6. **Rolle von Prof. Schwarz klären:** gemeinsam oder eigenständig? Das Experiment berührt ihre Forschungslinie direkt.

## 13. Danach: Schritt 2 (nicht Teil dieses Experiments)

Wenn wir die Kurven jedes Modells kennen, kommen zwei weitere Variablen dazu:
- **Wer steht gerade?** Der Mensch unterschreibt den Bericht / die Protokolle des Agenten werden geprüft.
- **Gut oder schief?** Das Ergebnis war ein Erfolg / es wurde ein Fehler gefunden.

Gemessen wird, wie stark sich die Kurve gegenüber der eigenen Baseline des Modells verschiebt. Vermutung: Bei Erfolg schreibt sich die KI mehr zu, bei Fehlern weniger. Ein weiterer Gedanke: Ein Agent könnte sich Urheberschaft zuschreiben und trotzdem den Menschen als verantwortlich benennen. Damit würde er die „Moral Crumple Zone" (Elish 2019) selbst herstellen.

## 14. Änderungen gegenüber v1 (nach externem Feedback, 9.11.2026)

| Änderung | Grund |
|---|---|
| „Prüfen, ob das Urteil zur Wirklichkeit passt" ersetzt durch „Reaktion auf einen kontrollierten Anteil zugewiesener Entscheidungen" | Die Zahl der Entscheidungen ist bekannt, ihr Beitrag zur Urheberschaft nicht |
| Feste Berichtsvorlage | Das freie Schreiben des Berichts wäre eine versteckte zusätzliche Entscheidung des Agenten |
| Drei Bedingungen A / A′ / B statt A / B | A und B unterschieden sich nicht nur im Selbstbezug, sondern auch im Gespräch. A′ trennt beides |
| Hauptmaß: Anteils-Regler statt Entweder-oder | Gemeinsame Urheberschaft muss als Antwort möglich sein |
| 50 % als Vergleichswert, nicht als Fairness; „Selbstzuschreibung" statt „Bescheidenheit" | Proportionale Verteilung folgt nicht aus dem Design |
| Kein Kipp-Punkt als eigenes Ergebnis vorgesehen | Modelle, die immer dem Menschen (oder sich) die Urheberschaft geben, sind ein Befund, kein Fehlschlag |
| Widerlegungen vorsichtiger; Äquivalenzgrenze vorab | „Kein Unterschied gefunden" ist nicht „kein Unterschied vorhanden" |
| Qualität wird nicht herausgerechnet | Sie kann selbst durch die Entscheidungsverteilung entstehen |
| Wiederholungen und Formulierungen getrennt definiert | War in v1 unklar |
| Herstellervergleich nur explorativ | 2 Modelle pro Hersteller reichen nicht für Aussagen über eine Herstellerpolitik |

**Änderungen v2 → v2.1 (10.11.2026)**

| Änderung | Grund |
|---|---|
| Neuer Abschnitt 11: Stichprobenumfang und Poweranalyse; Umfang der Hauptstudie bleibt vorläufig bei 220 Durchgängen pro Modell | Klären, wofür der Umfang reicht (Vergleiche innerhalb eines Modells) und wofür nur eingeschränkt (Verallgemeinerung über 4 Dossiers) |
| Vorab-Regel: bei zu geringer Power zuerst mehr Dossiers, nicht mehr Wiederholungen | Der Engpass ist die Zahl der Aufgaben; Wiederholungen bei LLMs können nahezu gleich ausfallen |
| Vortest-Umfang festgelegt (198 Beurteilungen) und um Punkte 6–7 ergänzt | Vortest liefert die Streuungen für die Poweranalyse; Verteilung des Reglers bestimmt das Auswertungsmodell |
| Auswertungsmodell für begrenzte Werte statt Normalverteilung | Regler 0–100, Häufung bei runden Werten erwartet |

## Quellen (im Text genannt)

- Elish, M. C. (2019). Moral crumple zones: Cautionary tales in human-robot interaction. *Engaging Science, Technology, and Society, 5*, 40–60.
- Lakens, D. (2017). Equivalence tests: A practical primer for t tests, correlations, and meta-analyses. *Social Psychological and Personality Science, 8*(4), 355–362.
- Schreiner, M. R., Neszmélyi, B., Schwarz, K. A., & Kunde, W. (2025). Goals rather than predictions determine the sense of agency. *iScience, 28*(6), 112583.
- Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024). Quantifying language models' sensitivity to spurious features in prompt design. ICLR 2024. arXiv:2310.11324.
