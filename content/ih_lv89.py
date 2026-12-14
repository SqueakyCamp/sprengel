"""Individualhilfe: Folien LV8 (Hausbesuch) und LV9 (Soziale Diagnostik, Ressourcenperspektive), über other/Jakob am 14.12.2026.
Die Folien sind der Kern; die Kapitel Hausbesuch (i13) und Ressourcenarbeit (i10) hatten vorher nur die Texte, die bleiben als Vertiefung.
Mail der Lektorin (14.12.2026): Geprüft wird nur, was in der LV vorkam; Folien und Mitschrift reichen für eine sehr gute Prüfung.
Nicht prüfungsrelevant: Attia, Gerull 2014, Pantuček-Eisenbacher (Grundlagen der Einzelfallhilfe), Heimgartner,
die Texte zu den Präsentationen (Pantuček-Eisenbacher 2019: Netzwerkkarte, Ecomap, Zeitbalken, Inklusionschart);
Grunwald/Thiersch nur Kapitel 20. Die Videos zu Alina Stein haben keine Folientexte; nichts aus ihnen wird erfunden.
Diese Datei wird vor ih_texte.add aufgerufen, damit die Folienthemen in den Kapiteln vorne stehen."""


def add(c):
    T, MC, TF, ORD, MATCH, MULTI, BUCKET, CHAIN, OPEN, TERM, TRAP = c.T, c.MC, c.TF, c.ORD, c.MATCH, c.MULTI, c.BUCKET, c.CHAIN, c.OPEN, c.TERM, c.TRAP
    QUOTE, READ, INTRO = c.QUOTE, c.READ, c.INTRO
    NOTE = "Die Lösungspunkte sind aus den Folien abgeleitet, nicht von der Vortragenden. In der Prüfung zählt, dass du die Begriffe richtig auf den Fall anwendest."

    # ============================================================ LV8 Hausbesuch, Kapitel i13
    T("ih-hb-def", "i13", "Was ein Hausbesuch ist",
      "Die Folie definiert mit Gerull (2014): Ein Hausbesuch ist jeder beruflich motivierte Besuch einer Sozialarbeiterin oder eines Sozialarbeiters in der Wohnung einer Adressatin oder eines Adressaten Sozialer Arbeit. "
      "Das gilt unabhängig vom Anlass oder Ziel des Besuchs und unabhängig davon, ob der Hausbesuch allein oder im, auch interdisziplinären, Team durchgeführt wird. "
      "Pantuček (2009) betont die Kehrseite: Aufsuchende Sozialarbeit ist immer auch eine Einmischung und ein Eindringen in die Intimsphäre. Darum braucht es ein hohes Maß an Einfühlungsvermögen und Respekt. "
      "Grundsätzlich sind Hausbesuche vorab anzumelden und das Angebot ist zu begründen; das gibt den Betroffenen auch die Möglichkeit, ihre persönliche Umgebung selbst zu gestalten.",
      [("h8", 3), ("h8", 4)])
    T("ih-hb-anlassf", "i13", "Mögliche Anlässe eines Hausbesuchs",
      "Die Folie nennt vier mögliche Anlässe. Erstens ein Beratungs- und Unterstützungsprozess, etwa die Unterstützung im Alltagsleben von Kindern und Jugendlichen, zum Beispiel in der Mobilen Arbeit mit Familien. "
      "Zweitens die Krisenintervention, etwa bei Misshandlungsverdacht. Drittens die Informations- und Bedarfsvermittlung, etwa in der Behindertenhilfe oder bei Pflegeangelegenheiten. Viertens die Abklärung des Kindeswohls. "
      "Die Anlässe reichen also von freiwilliger Begleitung bis zu Situationen, in denen der Kontrollauftrag im Vordergrund steht.",
      [("h8", 5)])
    T("ih-hb-plan", "i13", "Planung eines Hausbesuchs",
      "Nach Gerull (2014) gehören zur Planung fünf Klärungen. Zuerst der rechtliche Rahmen. Dann der Anlass: Was spricht für einen Hausbesuch, was dagegen? "
      "Dann das Ziel: Geht es um Hilfe oder um Kontrolle, und was soll beobachtet werden? Dann der Rahmen: Ist der Besuch angekündigt, ist er freiwillig, gehe ich allein? "
      "Zuletzt die notwendigen Vorbereitungen: Wen oder was muss ich mitnehmen? Ein Hausbesuch ist also kein spontaner Vorbeischauen, sondern wird wie jede Intervention fachlich begründet.",
      [("h8", 6)])
    T("ih-hb-durch", "i13", "Durchführung eines Hausbesuchs",
      "Bei der Durchführung nennt die Folie fünf Punkte. Die eigene Rolle reflektieren: Ich bin Gast in der Wohnung und trage zugleich das doppelte Mandat. "
      "Die Eröffnung gestalten: Beim Gesprächseinstieg klären, ob Zeit und Ort passen, und den Auftrag transparent machen. Die Anwesenden klären: Wer kann, sollte oder muss dabei sein, wer nicht? "
      "Den Abschied gestalten, indem Vereinbarungen getroffen werden. Und laufend die eigene Haltung reflektieren: Gibt es Leitlinien, auf die ich mich beziehen kann?",
      [("h8", 7)])
    T("ih-hb-unang", "i13", "Unangenehme Situationen bei Hausbesuchen",
      "Weil die Fachkraft in fremde Räume kommt, kann sie in unangenehme Situationen geraten. Die Folie nennt Grenzüberschreitungen und Kompetenzabsprachen, etwa nicht komplett bekleidete Personen, das Verschließen der Tür oder Geschenkangebote. "
      "Dazu kommen vermüllte oder stark riechende Wohnungen, Tiere, die Angst vor körperlichen Übergriffen, etwa bei bekannten Straftaten, und Störungen in der Interaktion, etwa ein laufender Fernseher. Die Liste ist offen. "
      "In der LV wurde dazu ein Hausbesuch bei Alina Stein auf Video angesehen, mit einer Übung zum Beobachtungsleitfaden und einem Zusatz zum Ansprechen von Alkohol.",
      [("h8", 8), ("h8", 9), ("h8", 10), ("h8", 11)])
    QUOTE("ih-hb-def", "Aufsuchende Sozialarbeit ist immer auch eine Einmischung und Eindringen in die Intimsphäre.", [("h8", 4)], "Pantucek 2009, S. 136, auf der Folie")

    MC("ih-hb-def", [22], "Was ist laut der Definition auf der Folie ein Hausbesuch?", "Jeder beruflich motivierte Besuch in der Wohnung einer Adressat*in", ["Nur ein unangemeldeter Kontrollbesuch des Jugendamts", "Nur ein Besuch, den die Adressat*in selbst wünscht", "Jeder Besuch einer Adressat*in in der Beratungsstelle"], "Gerull (2014) definiert den Hausbesuch unabhängig von Anlass und Ziel und unabhängig davon, ob allein oder im Team besucht wird.", [("h8", 3)])
    TF("ih-hb-def", [22], "Ein Besuch im interdisziplinären Team zählt laut Definition nicht als Hausbesuch.", False, "Die Definition gilt ausdrücklich unabhängig davon, ob der Hausbesuch allein oder im, auch interdisziplinären, Team durchgeführt wird.", [("h8", 3)])
    MC("ih-hb-def", [22], "Warum sind Hausbesuche laut Pantucek grundsätzlich vorab anzumelden?", "Weil sie ins Private eindringen und die Betroffenen sich vorbereiten können", ["Weil die Fachkraft sonst keinen Termin im Kalender findet", "Weil unangemeldete Besuche immer länger dauern", "Weil die Wohnung sonst nicht kontrolliert werden kann"], "Aufsuchende Sozialarbeit ist Einmischung und Eindringen in die Intimsphäre. Die Anmeldung zeigt Respekt und ermöglicht den Betroffenen, ihre Umgebung selbst zu gestalten.", [("h8", 4)])
    MULTI("ih-hb-anlassf", [22], "Welche möglichen Anlässe eines Hausbesuchs nennt die Folie?", ["Beratungs- und Unterstützungsprozess", "Krisenintervention", "Abklärung des Kindeswohls"], ["Kontrolle der Mietzahlungen", "Überprüfung der Nachbarschaft"], "Dazu kommt die Informations- und Bedarfsvermittlung, etwa in der Behindertenhilfe oder bei Pflegeangelegenheiten.", [("h8", 5)])
    MATCH("ih-hb-anlassf", [22], "Ordne die Beispiele den Anlässen der Folie zu.", [["Mobile Arbeit mit Familien", "Beratungs- und Unterstützungsprozess"], ["Misshandlungsverdacht", "Krisenintervention"], ["Pflegeangelegenheiten", "Informations- und Bedarfsvermittlung"]], "Die Beispiele stehen so auf der Folie. Der vierte Anlass, die Abklärung des Kindeswohls, hat dort kein eigenes Beispiel.", [("h8", 5)])
    ORD("ih-hb-plan", [22, 23], "Bring die Schritte der Planung eines Hausbesuchs nach Gerull in die Reihenfolge der Folie.", ["Rechtlichen Rahmen klären", "Anlass klären", "Ziel klären", "Rahmen klären", "Vorbereitungen treffen"], "Rechtlicher Rahmen, Anlass (was spricht dafür, was dagegen), Ziel (Hilfe oder Kontrolle, was beobachten), Rahmen (angekündigt, freiwillig, allein) und Vorbereitungen (wen oder was mitnehmen).", [("h8", 6)])
    MC("ih-hb-plan", [22, 23], "Welche Frage gehört bei der Planung zur Klärung des Ziels?", "Geht es um Hilfe oder Kontrolle, und was soll beobachtet werden?", ["Ist der Besuch angekündigt, freiwillig, gehe ich allein?", "Wen oder was muss ich zum Besuch mitnehmen?", "Was spricht für den Hausbesuch, was spricht dagegen?"], "Die anderen Fragen gehören zum Rahmen, zu den Vorbereitungen und zum Anlass. Beim Ziel geht es um Hilfe, Kontrolle und den Beobachtungsfokus.", [("h8", 6)])
    BUCKET("ih-hb-plan", [22], "Zu welchem Planungsschritt gehört die Frage?", ["Anlass", "Ziel", "Rahmen", "Vorbereitung"], [("Was spricht dafür, was dagegen?", 0), ("Hilfe oder Kontrolle?", 1), ("Was soll beobachtet werden?", 1), ("Angekündigt?", 2), ("Freiwillig?", 2), ("Alleine?", 2), ("Wen oder was muss ich mitnehmen?", 3)], "So gliedert die Folie die Planung nach Gerull. Davor steht noch die Klärung des rechtlichen Rahmens.", [("h8", 6)])
    TF("ih-hb-plan", [22], "Zur Planung eines Hausbesuchs gehört laut Folie auch die Klärung des rechtlichen Rahmens.", True, "Sie steht auf der Folie an erster Stelle, noch vor Anlass, Ziel, Rahmen und Vorbereitungen.", [("h8", 6)])
    MULTI("ih-hb-durch", [22, 23], "Was gehört laut Folie zur Durchführung eines Hausbesuchs?", ["Eigene Rolle reflektieren", "Auftrag transparent machen", "Vereinbarungen beim Abschied"], ["Wohnung vollständig begehen", "Nachbar*innen kurz befragen"], "Dazu kommen: klären, wer anwesend sein kann, sollte oder muss, und laufend die eigene Haltung reflektieren.", [("h8", 7)])
    MC("ih-hb-durch", [22, 23], "Welche Rolle soll die Fachkraft beim Hausbesuch laut Folie reflektieren?", "Die Gastrolle und das doppelte Mandat", ["Die Rolle als Hausherr*in", "Die Rolle als Ermittler*in", "Die Rolle als Familienmitglied"], "In der Wohnung ist die Fachkraft Gast, zugleich trägt sie das doppelte Mandat von Hilfe und Kontrolle.", [("h8", 7)])
    MC("ih-hb-durch", [22, 23], "Was ist laut Folie bei der Eröffnung des Hausbesuchs wichtig?", "Klären, ob Zeit und Ort passen, und den Auftrag transparent machen", ["Gleich mit der Kontrolle der Räume beginnen und Fotos machen", "Die Klient*in zuerst über ihre Rechte belehren lassen", "Das Gespräch ohne Erklärung mit der Problemlage beginnen"], "Der Gesprächseinstieg prüft, ob Zeit und Ort passen; der Auftrag wird offen gelegt.", [("h8", 7)])
    MC("ih-hb-durch", [22, 23], "Was soll laut Folie beim Abschied eines Hausbesuchs passieren?", "Vereinbarungen treffen", ["Die Akte vor Ort abschließen", "Den nächsten Besuch geheim halten", "Ein Geschenk überreichen"], "Der Abschied ist der Moment, um gemeinsam Vereinbarungen zu treffen.", [("h8", 7)])
    TF("ih-hb-durch", [22], "Die eigene Haltung muss laut Folie nur vor dem Hausbesuch reflektiert werden.", False, "Die Folie sagt „laufend“: Die eigene Haltung wird während des ganzen Besuchs reflektiert, auch mit der Frage nach Leitlinien.", [("h8", 7)])
    MULTI("ih-hb-unang", [22], "Welche unangenehmen Situationen bei Hausbesuchen nennt die Folie?", ["Vermüllte oder stark riechende Wohnungen", "Angst vor körperlichen Übergriffen", "Störungen wie ein laufender Fernseher"], ["Zu kurze Gesprächszeit", "Zu große Wohnungen"], "Dazu kommen Grenzüberschreitungen wie nicht komplett bekleidete Personen, eine verschlossene Tür oder Geschenkangebote, und Tiere.", [("h8", 8)])
    MC("ih-hb-unang", [22], "Zu welcher Art unangenehmer Situation zählt die Folie ein Geschenkangebot?", "Grenzüberschreitungen und Kompetenzabsprachen", ["Störungen in der Interaktion", "Angst vor körperlichen Übergriffen", "Vermüllte Wohnungen"], "Zu Grenzüberschreitungen zählt die Folie auch nicht komplett bekleidete Personen und das Verschließen der Tür.", [("h8", 8)])

    # ============================================================ LV9 Soziale Diagnostik, Kapitel i11
    INTRO("i11", "Soziale Diagnostik heißt, eine Fallsituation systematisch zu erfassen und daraus Schlüsse für die weitere Arbeit zu ziehen, gemeinsam mit den Klient*innen. Das Kapitel geht durch die vier Prinzipien nach Heiner, Anwendungsbereiche, Vor- und Nachteile und die Arten von Verfahren.")
    T("ih-sd-prinz", "i11", "Vier Prinzipien Sozialer Diagnostik nach Heiner",
      "Heiner (2013) nennt vier grundlegende Prinzipien. Die partizipative Orientierung: Soziale Diagnostik soll dialogisch angelegt sein, im Vordergrund stehen Aushandlung und Beteiligung der Klient*innen im Sinne von Koproduktion. "
      "Die sozialökologische Orientierung: Sie nimmt die Kontextabhängigkeit von Problemen oder Zuständen in den Blick, um naive Eigenschaftszuschreibungen zu vermeiden. "
      "Die multi- bzw. mehrperspektivische Orientierung soll die Komplexität von Fällen im Blick behalten und vor verengten Sichtweisen schützen. "
      "Die reflexive Orientierung überprüft diagnostische Ergebnisse und soll verhindern, dass Diagnosen oder Feststellungen festgeschrieben werden.",
      [("h9", 3)])
    T("ih-sd-anw", "i11", "Wofür Soziale Diagnostik gebraucht wird",
      "Soziale Diagnostik dient dazu, bestimmte Aspekte der Fallsituation systematisch zu erfassen und zu interpretieren und daraus Schlussfolgerungen für die weitere Fallbearbeitung zu ziehen. "
      "Sie dient der eigenen Absicherung in der Fallarbeit, der Nachvollziehbarkeit gegenüber den Klient*innen und der fachlich-professionellen Kommunikation mit anderen Professionen. "
      "Das Eigene und Besondere einer Adressat*in soll sichtbar werden. Diagnostische Verfahren sollen helfen, Interventionen und auch Nicht-Interventionen fachlich zu begründen. "
      "Besonders betont die Folie: Soziale Diagnostik darf die Selbststeuerung der Klient*innen und ihres sozialen Umfelds nicht behindern, sondern soll sie vorantreiben.",
      [("h9", 4)])
    T("ih-sd-vornach", "i11", "Vorteile und Kritik",
      "Als Vorteile nennt die Folie: Der Diagnostikprozess kann schon an sich problemreduzierend wirken, weil Probleminhalte bewusst aufgezeigt, strukturiert und eingeteilt werden. "
      "Angestrebt ist ein partnerschaftlicher Prozess zwischen Fachkraft und Klient*in, auch wenn diese Beziehung asymmetrisch ist. Das Ergebnis hängt wesentlich davon ab, wie gut der Diagnostikprozess gestaltet ist. "
      "Kritikpunkte und Nachteile: Die Diagnose darf nicht klassifizieren oder festschreiben, es besteht die Gefahr der Stigmatisierung bzw. Entindividualisierung, sie bedeutet zusätzlichen Arbeitsaufwand, und auch der Begriff selbst wird kritisch gesehen, weil er aus der Medizin kommt.",
      [("h9", 5), ("h9", 6), ("h7", 4)])
    T("ih-sd-verf", "i11", "Arten diagnostischer Verfahren",
      "Die Folie unterscheidet fünf Arten von Verfahren. Sichtdiagnosen sind etwa der Hausbesuch, Begehungen oder visuelle Einschätzungen. Notationssysteme sind etwa das Genogramm, das Mehrperspektivenraster oder die Interventionsplanung. "
      "Netzwerkdiagnostik arbeitet etwa mit Netzwerkkarte oder Ecomap. Biographische Diagnostik nutzt etwa den biografischen Zeitbalken. Lebenslagendiagnostik arbeitet etwa mit dem Inklusionschart. "
      "Netzwerkkarte, Ecomap, Zeitbalken und Inklusionschart wurden in der LV als Gruppenpräsentationen mit Bezug auf Alina Stein vorgestellt.",
      [("h9", 7), ("h7", 10)])
    QUOTE("ih-sd-anw", "Soziale Diagnostik darf die Selbststeuerung der Klient*innen und ihres sozialen Umfelds nicht behindern sondern soll sie vorantreiben!!!", [("h9", 4)], "Folie LV9")

    MATCH("ih-sd-prinz", [24], "Ordne die Prinzipien Sozialer Diagnostik nach Heiner ihrem Kern zu.", [["Partizipativ", "Dialogisch, Beteiligung im Sinne von Koproduktion"], ["Sozialökologisch", "Kontextabhängigkeit von Problemen beachten"], ["Mehrperspektivisch", "Komplexität behalten, verengte Sicht vermeiden"], ["Reflexiv", "Ergebnisse überprüfen, nichts festschreiben"]], "Die vier Orientierungen nach Heiner (2013) stehen so auf der Folie.", [("h9", 3)])
    MC("ih-sd-prinz", [24], "Was soll die sozialökologische Orientierung der Sozialen Diagnostik verhindern?", "Naive Eigenschaftszuschreibungen an die Person", ["Eine zu enge Zusammenarbeit mit Klient*innen", "Den Austausch mit anderen Professionen", "Eine Überprüfung der eigenen Ergebnisse"], "Sie nimmt die Kontextabhängigkeit von Problemen in den Blick: Ein Problem liegt nicht einfach in der Person, sondern in ihrer Lebenssituation.", [("h9", 3)])
    MC("ih-sd-prinz", [24], "Welches Prinzip nach Heiner soll verhindern, dass Diagnosen festgeschrieben werden?", "Die reflexive Orientierung", ["Die partizipative Orientierung", "Die sozialökologische Orientierung", "Die mehrperspektivische Orientierung"], "Die reflexive Orientierung überprüft diagnostische Ergebnisse laufend.", [("h9", 3)])
    TF("ih-sd-prinz", [24], "Nach Heiner soll Soziale Diagnostik dialogisch angelegt sein, mit Beteiligung der Klient*innen im Sinne von Koproduktion.", True, "Das ist die partizipative Orientierung. Sie passt zur Koproduktion als Charakteristikum der Handlungsstruktur nach von Spiegel.", [("h9", 3), ("h2", 6)])
    MULTI("ih-sd-anw", [24], "Wofür wird Soziale Diagnostik laut Folie eingesetzt?", ["Fallsituation systematisch erfassen", "Eigene Absicherung in der Fallarbeit", "Interventionen fachlich begründen"], ["Klient*innen einer Störung zuordnen", "Leistungen rasch kürzen können"], "Dazu kommen: Schlussfolgerungen ziehen, Nachvollziehbarkeit für Klient*innen, Kommunikation mit anderen Professionen, das Besondere einer Adressat*in sichtbar machen.", [("h9", 4)])
    TF("ih-sd-anw", [24], "Diagnostische Verfahren sollen laut Folie auch helfen, Nicht-Interventionen fachlich zu begründen.", True, "Die Folie nennt ausdrücklich Interventionen und Nicht-Interventionen. Auch die Entscheidung, nicht einzugreifen, braucht eine fachliche Begründung.", [("h9", 4)])
    MC("ih-sd-anw", [24], "Wie soll Soziale Diagnostik laut Folie mit der Selbststeuerung der Klient*innen umgehen?", "Sie soll sie vorantreiben, nicht behindern", ["Sie soll sie vorübergehend ersetzen", "Sie soll sie vor allem kontrollieren", "Sie soll sie außer Acht lassen"], "Die Folie betont das mit drei Rufzeichen: Selbststeuerung der Klient*innen und ihres sozialen Umfelds soll vorangetrieben werden.", [("h9", 4)])
    BUCKET("ih-sd-vornach", [24], "Vorteil oder Kritikpunkt Sozialer Diagnostik?", ["Vorteil", "Kritikpunkt"], [("Kann schon an sich problemreduzierend wirken", 0), ("Partnerschaftlicher Prozess wird angestrebt", 0), ("Gefahr der Stigmatisierung", 1), ("Zusätzlicher Arbeitsaufwand", 1), ("Gefahr der Entindividualisierung", 1)], "Probleme werden im Prozess bewusst aufgezeigt, strukturiert und eingeteilt. Eine Diagnose darf aber nicht klassifizieren oder festschreiben.", [("h9", 5), ("h9", 6)])
    MC("ih-sd-vornach", [24], "Warum kann der Diagnostikprozess laut Folie schon an sich problemreduzierend wirken?", "Probleme werden bewusst aufgezeigt, strukturiert und eingeteilt", ["Probleme werden an eine andere Stelle weitergegeben", "Probleme werden im Prozess bewusst ausgeklammert", "Probleme werden allein von der Fachkraft gelöst"], "Das Ordnen macht Probleme handhabbarer. Ein Ergebnis gelingt umso besser, je besser der Prozess gestaltet ist.", [("h9", 5)])
    TF("ih-sd-vornach", [24], "Laut Folie ist die Beziehung zwischen Fachkraft und Klient*in in der Sozialen Diagnostik symmetrisch.", False, "Angestrebt ist ein partnerschaftlicher Prozess, die Beziehung bleibt aber asymmetrisch.", [("h9", 5)])
    BUCKET("ih-sd-verf", [24], "Zu welcher Art von Verfahren gehört das Instrument?", ["Sichtdiagnose", "Notationssystem", "Netzwerkdiagnostik", "Biographische Diagnostik", "Lebenslagendiagnostik"], [("Hausbesuch", 0), ("Begehung", 0), ("Genogramm", 1), ("Mehrperspektivenraster", 1), ("Netzwerkkarte", 2), ("Ecomap", 2), ("Biografischer Zeitbalken", 3), ("Inklusionschart", 4)], "So ordnet die Folie die Verfahren. Netzwerkkarte, Ecomap, Zeitbalken und Inklusionschart kamen in den Gruppenpräsentationen vor.", [("h9", 7)])
    MC("ih-sd-verf", [24], "Zu welcher Art von Verfahren zählt die Folie den Hausbesuch?", "Zu den Sichtdiagnosen", ["Zu den Notationssystemen", "Zur Netzwerkdiagnostik", "Zur Lebenslagendiagnostik"], "Sichtdiagnosen sind Hausbesuch, Begehungen und visuelle Einschätzungen. So hängen LV8 und LV9 zusammen.", [("h9", 7)])

    # ============================================================ LV9 Ressourcenperspektive, Kapitel i10
    T("ih-res-persp", "i10", "Die Ressourcenperspektive auf der Folie",
      "Die Folie fasst die Ressourcenperspektive nach Nestmann (2008) zusammen. Sie bedeutet eine Abkehr von Defizitorientierung und Pathologisierung. Ressourcen können Probleme und Krisen verhindern oder vermindern. Es gibt professionstypische Ressourcen. "
      "Ressourcen sind abhängig von gesellschaftlichen Machtverhältnissen, und es bestehen Verlust- und Gewinnspiralen (beides nach Kupfer). "
      "Probleme entstehen, wenn Ressourcen fehlen, wenn ihr Verlust befürchtet wird oder wenn sie verloren werden. Als Beispiel fragt die Folie: Welche Folgen könnte ein Jobverlust haben? Er kann eine Spirale weiterer Verluste auslösen, wie im Fall Fritz M. bei Nestmann.",
      [("h9", 8), ("hne", 7)])
    T("ih-res-bausteine", "i10", "Fünf Bausteine der Ressourcenarbeit",
      "Die Folie nennt nach Kupfer (2016) fünf Bausteine. 1. Ressourcen wahrnehmen, also Ressourcendiagnostik: vorhandene und fehlende Ressourcen. "
      "2. Grundbedingung: Ressourcen erhalten und schützen bzw. weiteren Ressourcenverlust verhindern. 3. Aktivierung und Ausbau vorhandener Ressourcen. 4. Akquise neuer Ressourcen. "
      "5. Evaluation der Ressourcenarbeit: Was hat sich positiv verändert? Der zweite Baustein ist die Grundbedingung, weil Verlust schwerer wiegt als Gewinn; erst wenn nichts weiter wegbricht, lohnt der Ausbau.",
      [("h9", 9), ("hne", 6)])
    T("ih-res-fragen", "i10", "Ressourcenorientierte Fragen für eine Fallbearbeitung",
      "Für die Fallbearbeitung gibt die Folie vier Fragen: Wo liegen bisher nicht erkannte Ressourcen in diesem Fall? Warum kamen sie bisher nicht zur Geltung? Wie können sie genutzt werden? "
      "Wie können soziale Netzwerke und andere Unterstützungsformen gefördert werden? In der LV wurden diese Fragen am Fall Alina Stein geübt: welche Ressourcen sie hat, welche Defizite im Video zu ihrer erneuten Krise benannt werden und welche Ressourcen gestärkt oder aufgebaut werden könnten, auch in einem ressourcenorientierten Beratungsgespräch als Rollenspiel.",
      [("h9", 10), ("h9", 11), ("h9", 12), ("h9", 13)])

    MULTI("ih-res-persp", [25, 26], "Was gehört laut Folie zur Ressourcenperspektive?", ["Abkehr von Defizitorientierung", "Ressourcen können Krisen vermindern", "Abhängigkeit von Machtverhältnissen"], ["Defizite werden nicht beachtet", "Ressourcen sind bei allen gleich"], "Dazu kommen professionstypische Ressourcen und Verlust- und Gewinnspiralen. Defizite werden nicht geleugnet, aber der Blick wird umgewichtet.", [("h9", 8)])
    MULTI("ih-res-persp", [26], "Wann entstehen laut Folie Probleme im Hinblick auf Ressourcen?", ["Wenn Ressourcen fehlen", "Wenn ihr Verlust befürchtet wird", "Wenn sie verloren werden"], ["Wenn sie im Überfluss da sind", "Wenn sie geteilt werden"], "Das ist die Kernthese der Ressourcenerhaltungstheorie, die Nestmann ausführlich beschreibt.", [("h9", 8), ("hne", 5)])
    TF("ih-res-persp", [26], "Laut Folie sind Ressourcen unabhängig von gesellschaftlichen Machtverhältnissen.", False, "Die Folie sagt das Gegenteil: Ressourcen sind abhängig von gesellschaftlichen Machtverhältnissen (Kupfer).", [("h9", 8), ("hku", 1)])
    CHAIN("ih-res-persp", [26], "Jobverlust mit der Ressourcenbrille", "Die Folie fragt: Jobverlust, welche Folgen könnte das haben? Denk es durch.", [
        ("Was geht bei einem Jobverlust zuerst verloren?", "Einkommen, Tagesstruktur und Kontakte aus der Arbeit", ["Nur das Einkommen, sonst bleibt alles gleich", "Gar nichts, weil es Arbeitslosengeld gibt", "Nur die Freude an der Arbeit selbst"], "Arbeit ist mehr als Geld: Bei Fritz M. zogen mit der Firma auch die zwei besten Freunde weg.", [("hne", 1), ("h9", 8)]),
        ("Was beschreibt die Folie, wenn ein Verlust weitere Verluste nach sich zieht?", "Eine Verlustspirale", ["Eine Gewinnspirale", "Eine Ressourcenpassung", "Eine Sichtdiagnose"], "Es bestehen Verlust- und Gewinnspiralen (Kupfer 2016).", [("h9", 8)]),
        ("Welcher Baustein der Ressourcenarbeit ist dann Grundbedingung?", "Ressourcen erhalten und weiteren Verlust verhindern", ["Neue Ressourcen möglichst rasch akquirieren", "Erst die Arbeit am Ende evaluieren", "Die Defizite genau auflisten"], "Baustein 2 ist ausdrücklich die Grundbedingung für alles Weitere.", [("h9", 9)])],
        "Ein einzelner Verlust kann eine Spirale auslösen. Darum heißt Ressourcenarbeit zuerst: sichern, was da ist.", None)
    ORD("ih-res-bausteine", [25, 26], "Bring die Bausteine der Ressourcenarbeit nach Kupfer in die Reihenfolge der Folie.", ["Ressourcen wahrnehmen", "Ressourcen erhalten und schützen", "Vorhandene Ressourcen aktivieren und ausbauen", "Neue Ressourcen akquirieren", "Ressourcenarbeit evaluieren"], "Wahrnehmen (Ressourcendiagnostik), erhalten und schützen (Grundbedingung), aktivieren und ausbauen, Akquise neuer Ressourcen, Evaluation: Was hat sich positiv verändert?", [("h9", 9)])
    MC("ih-res-bausteine", [25, 26], "Welcher Baustein der Ressourcenarbeit ist laut Folie die Grundbedingung?", "Ressourcen erhalten und weiteren Verlust verhindern", ["Neue Ressourcen akquirieren und ausbauen", "Die Ressourcenarbeit am Ende evaluieren", "Fehlende Ressourcen genau dokumentieren"], "Baustein 2 heißt auf der Folie ausdrücklich „Grundbedingung“. Verlust wiegt schwerer als Gewinn.", [("h9", 9), ("hne", 6)])
    MC("ih-res-bausteine", [26], "Was erfasst die Ressourcendiagnostik, der erste Baustein?", "Vorhandene und fehlende Ressourcen", ["Nur die vorhandenen Ressourcen", "Nur die Defizite der Klient*in", "Nur die Ressourcen der Einrichtung"], "Ressourcen wahrnehmen heißt, beides zu sehen: was da ist und was fehlt.", [("h9", 9)])
    MC("ih-res-bausteine", [26], "Welche Frage stellt der fünfte Baustein, die Evaluation der Ressourcenarbeit?", "Was hat sich positiv verändert?", ["Was ist seit Beginn schiefgegangen?", "Wer ist am Misserfolg schuld?", "Welche Ressourcen kosten zu viel?"], "Die Evaluation fragt nach positiven Veränderungen. Laut Kupfer stärkt das zugleich weitere Bewältigungsressourcen.", [("h9", 9), ("hku", 4)])
    MULTI("ih-res-fragen", [25], "Welche ressourcenorientierten Fragen für eine Fallbearbeitung nennt die Folie?", ["Wo liegen bisher nicht erkannte Ressourcen?", "Warum kamen sie bisher nicht zur Geltung?", "Wie können sie genutzt werden?"], ["Wer hat die Probleme verursacht?", "Welche Defizite überwiegen?"], "Die vierte Frage: Wie können soziale Netzwerke und andere Unterstützungsformen gefördert werden?", [("h9", 10)])
    TF("ih-res-fragen", [25], "Zu den ressourcenorientierten Fragen der Folie gehört, wie soziale Netzwerke und andere Unterstützungsformen gefördert werden können.", True, "Das ist die vierte Frage. Sie entspricht Nestmanns Anforderung, soziale Netzwerke und Unterstützung zu fördern.", [("h9", 10), ("hne", 12)])
    CHAIN("ih-res-fragen", [25], "Alina Stein mit der Ressourcenbrille", "Alina Stein ist arbeitslose Grafikdesignerin, lebt mit ihrer Tochter Nicole, ihr Partner Tom lebt in Berlin. Wende die Ressourcenperspektive an.", [
        ("Welche Ressource hat Alina aus ihrer Berufsbiografie?", "Ihre lange Erfahrung als Grafikerin", ["Eine sichere Stelle als Grafikerin", "Einen eigenen Betrieb in Wien", "Eine laufende Umschulung"], "Sie war rund zehn Jahre als Grafikerin tätig und hat den Job durch die Pandemie verloren, nicht durch fehlendes Können.", [("h34", 8)]),
        ("Welche soziale Ressource nennt der Fall?", "Den Partner Tom, der alle paar Wochen kommt", ["Eine große Familie im selben Bezirk", "Eine enge Freundin als Nachbarin", "Die Kolleg*innen aus der alten Firma"], "Tom lebt in Berlin und kommt alle paar Wochen nach Wien. Ob und wie er unterstützt, wäre zu erkunden.", [("h34", 8)]),
        ("Welches Defizit nennt die Fallvignette?", "Sie kommt schwer aus dem Bett, Nicole fehlt oft", ["Sie hat ihre Wohnung verloren", "Sie hat keine Ausbildung", "Sie hat keinen Kontakt zu Nicole"], "Es fällt ihr schwer, in der Früh aufzustehen, Nicole kommt häufig zu spät oder gar nicht in die Schule. Dazu trinkt sie gerne ein Gläschen zum Runterkommen.", [("h34", 8)]),
        ("Was fragt man nach der Folie als Nächstes?", "Warum diese Ressourcen bisher nicht zur Geltung kamen", ["Wer an der Lage die Schuld trägt", "Wie man die Tochter rasch unterbringt", "Wie man die Notstandshilfe kürzt"], "Die ressourcenorientierten Fragen: nicht erkannte Ressourcen, warum sie nicht zur Geltung kamen, wie sie genutzt werden können, wie Netzwerke gefördert werden.", [("h9", 10)])],
        "Ressourcenarbeit mit Alina heißt: Stärken wie Berufserfahrung und Beziehungen sehen, Defizite nicht leugnen und gemeinsam klären, was gestärkt oder aufgebaut werden kann.", None)

    # ============================================================ Offene Fragen
    OPEN(22, "Hausbesuch", "Was ist ein Hausbesuch, aus welchen Anlässen findet er statt, und worauf ist bei Planung und Durchführung zu achten?",
         "Definition; vier Anlässe; Planung nach Gerull; Durchführung mit Rolle, Eröffnung, Anwesende, Abschied, Haltung.",
         [("Definition: jeder beruflich motivierte Besuch in der Wohnung einer Adressat*in, unabhängig von Anlass und Ziel, allein oder im Team.", [("h8", 3)]),
          ("Hausbesuche sind Einmischung und Eindringen in die Intimsphäre; grundsätzlich vorab anmelden und begründen.", [("h8", 4)]),
          ("Anlässe: Beratungs- und Unterstützungsprozess, Krisenintervention, Informations- und Bedarfsvermittlung, Abklärung des Kindeswohls.", [("h8", 5)]),
          ("Planung: rechtlichen Rahmen, Anlass (dafür und dagegen), Ziel (Hilfe oder Kontrolle, was beobachten), Rahmen (angekündigt, freiwillig, allein) und Vorbereitungen klären.", [("h8", 6)]),
          ("Durchführung: Gastrolle und doppeltes Mandat reflektieren, Einstieg mit Klärung von Zeit und Ort, Auftrag transparent machen.", [("h8", 7)]),
          ("Anwesende klären, beim Abschied Vereinbarungen treffen, laufend die eigene Haltung reflektieren.", [("h8", 7)]),
          ("Mit unangenehmen Situationen rechnen: Grenzüberschreitungen, Vermüllung, Tiere, Angst vor Übergriffen, Störungen.", [("h8", 8)])],
         "i13")
    OPEN(23, "Fallfragen Alina Stein", "Die Kinder- und Jugendhilfe plant einen Hausbesuch bei Alina Stein, weil Nicole oft zu spät oder gar nicht in die Schule kommt. Wie planst du den Hausbesuch, und worauf achtest du bei der Durchführung?",
         "Rechtlicher Rahmen, Anlass, Ziel, Rahmen, Vorbereitung; Gastrolle und doppeltes Mandat, Transparenz, Anwesende, Vereinbarungen.",
         [("Rechtlichen Rahmen klären: Es geht um die Abklärung des Kindeswohls.", [("h8", 5), ("h8", 6)]),
          ("Anlass abwägen: Was spricht für den Besuch (Schulfehlzeiten, Einblick in den Alltag), was dagegen (Eindringen in die Intimsphäre)?", [("h8", 4), ("h8", 6), ("h34", 8)]),
          ("Ziel klären: Hilfe, Kontrolle oder beides, und was beobachtet werden soll, etwa der Morgenablauf und die Versorgung von Nicole.", [("h8", 6)]),
          ("Rahmen klären: Besuch ankündigen und begründen, Freiwilligkeit, allein oder zu zweit.", [("h8", 4), ("h8", 6)]),
          ("Durchführung: Gastrolle und doppeltes Mandat reflektieren, prüfen ob Zeit und Ort passen, den Auftrag offen legen.", [("h8", 7)]),
          ("Klären, ob Nicole dabei sein soll; den Alkoholkonsum respektvoll ansprechen.", [("h8", 7), ("h8", 11)]),
          ("Zum Abschied Vereinbarungen treffen und die eigene Haltung laufend reflektieren.", [("h8", 7)])],
         "i13", note=NOTE, case="alina")
    OPEN(24, "Soziale Diagnostik", "Beschreibe die vier Prinzipien Sozialer Diagnostik nach Heiner und nenne Vorteile und Kritikpunkte Sozialer Diagnostik.",
         "Partizipativ, sozialökologisch, mehrperspektivisch, reflexiv; problemreduzierend, partnerschaftlich; Festschreibung, Stigmatisierung, Aufwand.",
         [("Partizipative Orientierung: dialogisch, Aushandlung und Beteiligung der Klient*innen im Sinne von Koproduktion.", [("h9", 3)]),
          ("Sozialökologische Orientierung: Kontextabhängigkeit von Problemen, keine naiven Eigenschaftszuschreibungen.", [("h9", 3)]),
          ("Mehrperspektivische Orientierung: Komplexität behalten, vor verengten Sichtweisen schützen.", [("h9", 3)]),
          ("Reflexive Orientierung: Ergebnisse überprüfen, keine Festschreibung von Diagnosen.", [("h9", 3)]),
          ("Vorteile: kann schon an sich problemreduzierend wirken; partnerschaftlicher Prozess wird angestrebt, auch wenn die Beziehung asymmetrisch ist.", [("h9", 5)]),
          ("Kritik: darf nicht klassifizieren oder festschreiben, Gefahr der Stigmatisierung und Entindividualisierung, zusätzlicher Arbeitsaufwand, Kritik am Begriff.", [("h9", 6)]),
          ("Soziale Diagnostik soll die Selbststeuerung der Klient*innen vorantreiben und Interventionen wie Nicht-Interventionen begründen.", [("h9", 4)])],
         "i11")
    OPEN(25, "Fallfragen Alina Stein", "Welche Ressourcen hat Alina Stein, welche Defizite zeigen sich, und welche Ressourcen könnten gestärkt oder aufgebaut werden?",
         "Beruf, Tochter, Partner, Notstandshilfe; Arbeitslosigkeit, Alkohol, Morgen; Bausteine nach Kupfer.",
         [("Ressourcen wahrnehmen: vorhandene und fehlende Ressourcen erfassen (Ressourcendiagnostik).", [("h9", 9)]),
          ("Vorhandene Ressourcen: Ausbildung und rund zehn Jahre Berufserfahrung als Grafikerin, Beziehung zur Tochter Nicole, Partner Tom, Wohnung, Absicherung über Notstandshilfe.", [("h34", 8)]),
          ("Sie kann ihre Lage selbst benennen, etwa dass sie nicht gut alleine sein kann.", [("h34", 8)]),
          ("Defizite: seit etwa zwei Jahren arbeitslos, Alkohol zum Runterkommen, schweres Aufstehen, Nicole kommt oft zu spät oder gar nicht in die Schule.", [("h34", 8)]),
          ("Zuerst weiteren Verlust verhindern, etwa damit sich Arbeitslosigkeit, Alkohol und Schulprobleme nicht zu einer Verlustspirale verstärken.", [("h9", 8), ("h9", 9)]),
          ("Vorhandenes aktivieren und ausbauen (berufliche Kompetenz, Beziehung zu Tom) und neue Ressourcen akquirieren, etwa Netzwerk und Unterstützungsangebote.", [("h9", 9), ("h9", 10)]),
          ("Am Ende evaluieren, was sich positiv verändert hat.", [("h9", 9)])],
         "i10", note=NOTE, case="alina")
    OPEN(26, "Ressourcenarbeit", "Was bedeutet die Ressourcenperspektive, und welche Bausteine der Ressourcenarbeit gibt es nach Kupfer?",
         "Abkehr vom Defizitblick, Machtverhältnisse, Spiralen, wann Probleme entstehen; fünf Bausteine.",
         [("Abkehr von Defizitorientierung und Pathologisierung; Ressourcen können Probleme und Krisen verhindern oder vermindern.", [("h9", 8)]),
          ("Ressourcen hängen von gesellschaftlichen Machtverhältnissen ab, es gibt Verlust- und Gewinnspiralen.", [("h9", 8)]),
          ("Probleme entstehen, wenn Ressourcen fehlen, ihr Verlust befürchtet wird oder sie verloren werden, etwa beim Jobverlust.", [("h9", 8)]),
          ("Bausteine: 1. Ressourcen wahrnehmen (vorhandene und fehlende), 2. erhalten und schützen als Grundbedingung.", [("h9", 9)]),
          ("3. Vorhandene Ressourcen aktivieren und ausbauen, 4. neue Ressourcen akquirieren, 5. Evaluation: Was hat sich positiv verändert?", [("h9", 9)])],
         "i10")

    for t, x, s in [
        ("Hausbesuch", "Jeder beruflich motivierte Besuch in der Wohnung einer Adressat*in, unabhängig von Anlass, Ziel und Besetzung (Gerull 2014).", [("h8", 3)]),
        ("Sichtdiagnose", "Diagnostisches Verfahren durch Augenschein, etwa Hausbesuch, Begehung oder visuelle Einschätzung.", [("h9", 7)]),
        ("Sozialökologische Orientierung", "Prinzip Sozialer Diagnostik: Probleme im Kontext sehen statt sie der Person als Eigenschaft zuzuschreiben.", [("h9", 3)]),
        ("Reflexive Orientierung", "Prinzip Sozialer Diagnostik: Ergebnisse überprüfen, Diagnosen nicht festschreiben.", [("h9", 3)]),
    ]:
        TERM(t, x, s)
    TRAP("Drei oder fünf Bausteine?", "Kupfers Text beschreibt die Ressourcenarbeit in drei Schritten: Ressourcen wahrnehmen, aktivieren und ausbauen, Evaluation. Die Folie in LV9 nennt nach Kupfer fünf Bausteine: wahrnehmen, erhalten und schützen (Grundbedingung), aktivieren und ausbauen, neue Ressourcen akquirieren, evaluieren. Für die Prüfung gilt die Folie.", [("h9", 9), ("hku", 3), ("hku", 4)])
    TRAP("Kupfer 2026?", "Auf der Folie zur Ressourcenperspektive steht einmal „Kupfer 2026“. Gemeint ist derselbe Text Kupfer 2016, der eine Zeile darunter zitiert wird.", [("h9", 8)])
    TRAP("Gerull 2014 auf der Folie, aber kein Pflichttext", "Definition und Planung des Hausbesuchs stehen auf der Folie mit Verweis auf Gerull 2014. Der Text selbst ist nicht prüfungsrelevant, die Inhalte der Folie schon.", [("h8", 3), ("h8", 6)])
