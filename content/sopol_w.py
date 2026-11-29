"""SoPol Gruppe A: letzte Einheit (Wiederholung) mit Prüfungshinweisen, über other/Jakob am 29.11.2026 (Dokument `s9`).
Inhaltlich eine Wiederholung; neu sind Prüfungsformat und die Leitfragen zur Fallanalyse."""


def add(c):
    T, MC, TF, MULTI, BUCKET, OPEN = c.T, c.MC, c.TF, c.MULTI, c.BUCKET, c.OPEN
    T("s-pruefung", "ew", "Prüfungsformat",
      "Die schriftliche Prüfung ist am 30.11.2026 und hat zwei Teile. Im ersten Teil gibt es 10 Multiple-Choice-Fragen in insgesamt 10 Minuten, 1 Punkt pro Frage; bei jeder Frage können 1 bis 4 Antworten richtig sein. "
      "Im zweiten Teil gibt es 3 offene Fragen mit 30 bis 45 Minuten Zeit und 5 Punkten je Frage. Die Lehrenden bitten, in ganzen Sätzen zu antworten und lesbar zu schreiben.",
      [("s9", 2)])
    T("s-whthemen", "ew", "Drei Wiederholungsthemen",
      "In der Wiederholung wurden drei Themen in Gruppen aufbereitet, jeweils mit Kernbegriffen und Zusammenhängen mit sozialer Ungleichheit. "
      "Klimasozialpolitik: Was ist das, welche Szenarien und Instrumente gibt es für einen nachhaltigen Wohlfahrtsstaat, wie hängen Einkommens- und Vermögensungleichheit mit den Folgen des Klimawandels zusammen, und was ist die doppelte Ungerechtigkeit? "
      "Idealtypische Wohlfahrtsstaaten: liberal, konservativ, sozialdemokratisch, ihre Unterschiede und ihre Dekommodifizierung, und warum Österreich konservativ ist. "
      "Geschichte der Arbeitsmarktpolitik: wie sie sich seit den 1960ern verändert hat und wie sich Arbeitsmärkte und wirtschaftliche Lage verändert haben.",
      [("s9", 3), ("s9", 4), ("s9", 5), ("s9", 6)])
    T("s-fall", "ew", "Fallanalyse: sozialpolitische Bezüge",
      "Für eine Fallanalyse überlegst du zuerst, welche sozialpolitischen Bereiche eine Rolle spielen: Arbeit, Wohnen, Gesundheit, Bildung, Familie und andere. Dann fragst du, wie die Situation in diesen Bereichen in Österreich ist und in welche Konzepte und wohlfahrtsstaatlichen Ziele die Instrumente eingebettet sind, und wie man sie anders gestalten könnte. "
      "Dazu stellst du Bezüge zu den Inhalten des Seminars her: Welche Rolle spielt Erwerbsarbeit? Welches Wohlfahrtsstaatsmodell wird sichtbar? Welche Problemlagen der Sozialpolitik werden deutlich? Zum Schluss machst du Vorschläge, welche politischen Maßnahmen solche Notlagen verhindern könnten.",
      [("s9", 7), ("s9", 8)])
    T("s-sozoek", "ew", "Fallanalyse: sozialökonomische Bezüge",
      "Sozialökonomisch fragst du nach der Verteilungswirkung der Maßnahmen: Welche Einkommensschichten profitieren am meisten? Welche Ungleichheiten werden sichtbar, und werden sie durch die Maßnahme verstärkt oder abgebaut? "
      "Außerdem lohnt der Blick auf die Größenverhältnisse: Welchen Stellenwert nehmen bestimmte Leistungen im Haushaltsbudget ein?",
      [("s9", 9)])

    OPEN(15, "Wiederholung", "Wie gehst du bei einer Fallanalyse in SoPol vor? Welche sozialpolitischen und sozialökonomischen Bezüge stellst du her?",
         "Bereiche bestimmen, Lage in Österreich, Einbettung, Seminarbezüge, Verteilungswirkung, Vorschläge.",
         [("Welche sozialpolitischen Bereiche spielen eine Rolle: Arbeit, Wohnen, Gesundheit, Bildung, Familie?", [("s9", 7)]),
          ("Wie ist die Situation in diesen Bereichen in Österreich, und in welche Konzepte und wohlfahrtsstaatlichen Ziele sind die Instrumente eingebettet?", [("s9", 7)]),
          ("Bezüge zum Seminar: Rolle der Erwerbsarbeit, sichtbares Wohlfahrtsstaatsmodell, Problemlagen der Sozialpolitik.", [("s9", 8)]),
          ("Verteilungswirkung: Welche Einkommensschichten profitieren, werden Ungleichheiten verstärkt oder abgebaut?", [("s9", 9)]),
          ("Größenverhältnisse: Stellenwert der Leistungen im Haushaltsbudget.", [("s9", 9)]),
          ("Vorschläge, wie Instrumente anders gestaltet werden könnten und welche Maßnahmen solche Notlagen verhindern.", [("s9", 7), ("s9", 8)])], "ew")

    TF("s-pruefung", [], "Bei den Multiple-Choice-Fragen der SoPol-Prüfung können 1 bis 4 Antworten richtig sein.", True,
       "Stimmt. Es gibt 10 Fragen in 10 Minuten, je 1 Punkt. Weil mehrere Antworten richtig sein können, lohnt es sich, jede Option einzeln zu prüfen.", [("s9", 2)])
    MC("s-pruefung", [], "Wie viele Punkte bringt eine offene Frage in der SoPol-Prüfung?", "5 Punkte", ["1 Punkt", "3 Punkte", "10 Punkte"],
       "Es gibt 3 offene Fragen zu je 5 Punkten und 30 bis 45 Minuten Zeit. Die Antworten sollen in ganzen Sätzen und lesbar geschrieben sein.", [("s9", 2)])
    MULTI("s-fall", [15], "Welche Fragen stellst du laut Wiederholung bei den sozialpolitischen Bezügen eines Falls?",
          ["Welche Rolle spielt Erwerbsarbeit?", "Welches Wohlfahrtsstaatsmodell wird sichtbar?", "Welche Problemlagen der Sozialpolitik werden deutlich?"],
          ["Welche Partei ist an der Regierung?", "Wie heißt die zuständige Sachbearbeiterin?"],
          "Die Fallanalyse verbindet den Einzelfall mit den Inhalten des Seminars. Am Ende stehen Vorschläge, welche politischen Maßnahmen solche Notlagen verhindern könnten.", [("s9", 8)])
    BUCKET("s-sozoek", [15], "Gehört die Frage zu den sozialpolitischen oder zu den sozialökonomischen Bezügen?", ["sozialpolitisch", "sozialökonomisch"],
           [("Welche Rolle spielt Erwerbsarbeit?", 0), ("Welche Einkommensschichten profitieren am meisten?", 1), ("Welches Wohlfahrtsstaatsmodell wird sichtbar?", 0),
            ("Werden Ungleichheiten verstärkt oder abgebaut?", 1), ("Welchen Stellenwert hat die Leistung im Haushaltsbudget?", 1)],
           "Sozialpolitische Bezüge ordnen den Fall in Modelle und Problemlagen ein, sozialökonomische fragen nach Verteilung und Größenverhältnissen. Eine gute Analyse bringt beides zusammen.", [("s9", 8), ("s9", 9)])
    TF("s-sozoek", [15], "Bei den sozialökonomischen Bezügen fragst du auch, ob eine Maßnahme Ungleichheiten verstärkt oder abbaut.", True,
       "Stimmt. Dazu gehören die Verteilungswirkung, die Frage, welche Einkommensschichten profitieren, und die Größenverhältnisse im Haushaltsbudget.", [("s9", 9)])
    MC("s-whthemen", [], "Was misst Dekommodifizierung laut Wiederholungsfolie?", "Inwieweit Existenz und soziale Teilhabe unabhängig vom Verkauf der Arbeitskraft sind",
       ["Wie stark der Staat die Wirtschaft verstaatlicht", "Wie hoch die Steuern auf Konsum sind", "Wie viele Menschen in Teilzeit arbeiten"],
       "Liberale Wohlfahrtsstaaten haben eine geringe, konservative eine mittlere, sozialdemokratische eine hohe Dekommodifizierung. Österreich gilt als konservativ.", [("s9", 15)])
    MC("s-whthemen", [], "Haushaltsäquivalenz: Welches Gewicht hat ein Haushalt mit drei Erwachsenen, einer 17-Jährigen und einem 8-Jährigen?", "2,8 (1,0 + 3 mal 0,5 + 0,3)",
       ["5,0", "2,3", "3,3"],
       "Die erste erwachsene Person zählt 1,0, jede weitere Person über 14 Jahre 0,5 (hier zwei Erwachsene und die 17-Jährige) und jedes Kind unter 14 Jahren 0,3. Das Haushaltseinkommen wird durch diese Summe geteilt.", [("s9", 26)])
