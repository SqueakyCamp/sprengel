"""SoPol Gruppe C, D (Clara Moder, WS 2026), über other/Jakob am 01.12.2026 als ein PDF („pdf24_zusammengefügt“).
Eigene Kurs-id `sopolc`; in der App als Gruppe C, D neben A, B (`sopol`) und E, F (`sopole`) wählbar.
Quellen: Folien der Einheiten 1 bis 7 (m1 bis m7, je Einheit ein PDF, Seite = Foliennummer im PDF).
Die Textgrundlagen (Oschmiansky/Berthold, Podcasts, Eppel/Mahringer, Gstrein) waren nicht dabei; nur was auf den Folien steht, wird abgefragt.
Regeln wie bei den anderen Gruppen: keine Namen von Wissenschafter*innen abfragen, keine Geldrechnungen, Antwortoptionen gleich ausführlich (BALANCED),
nichts Organisatorisches (Prüfungsformat, Mitarbeit, Termine) als Inhalt. Diagrammwerte sind abgelesen und stehen in docs.FIG."""
from dsl import Course
c = Course("sopolc", name="Sozialpolitik, Gruppe C, D", short="SoPol", term="WS 2026/27", lecturer="Clara Moder",
           exams=[dict(id="p", label="Prüfung", date="2026-12-03")], accent="#8C2F39", lineTitle="Die Einheiten", stopWord="Einheit",
           openName="Kernfrage", openNamePl="Kernfragen", intro=True,
           openLead="Die Folien der sieben Einheiten sind die Grundlage. Beantworte die Fragen frei, vergleiche danach mit den Punkten.",
           ranks=[[0,"Wohlfahrtsneuling"],[100,"Flötenrichter*in"],[250,"Zeitungsleser*in"],[500,"Regime-Kenner*in"],[850,"Sozialquoten-Profi"],[1300,"Matching-Expert*in"],[1900,"Armutskonferenz"],[2700,"FLAF-Kenner*in"],[3700,"Gini-Profi"],[5000,"Policy-Analyst*in"],[6500,"Sozialstaatsarchitekt*in"],[8500,"Sozialminister*in"]],
           modes=["chains","blitz"], group="C",
           source="Gruppe C, D: Folien von Clara Moder (Einheiten 1 bis 7). Die Textgrundlagen und Podcasts der Einheiten waren nicht dabei, abgefragt wird nur, was auf den Folien steht. Werte aus Diagrammen sind abgelesen und daher gerundet. Namen von Wissenschafter*innen werden nicht abgefragt.",
           upcoming="Die Einheiten „HCW Wintergespräch“ (Diskussion) und „Fallbesprechung, Wrap-up“ hatten keine Folien in der Lieferung.")
CH,T,MC,TF,ORD,MATCH,MULTI,BUCKET,CHAIN,OPEN,TERM,TRAP = c.CH,c.T,c.MC,c.TF,c.ORD,c.MATCH,c.MULTI,c.BUCKET,c.CHAIN,c.OPEN,c.TERM,c.TRAP
INTRO = c.INTRO

CH("mo1","Einheit 1: Sozialstaat und Sozialpolitik","15.09.","Wozu ein Sozialstaat, enge und weite Definition, die Flöte",["m1"])
CH("mo2","Einheit 2: Gerechtigkeit und Wohlfahrtsstaaten","24.09.","Gerechtigkeitskonzepte, Entstehung, drei Wohlfahrtsregime",["m2"])
CH("mo3","Einheit 3: Der österreichische Sozialstaat","01.10.","Sozialausgaben, Teilbereiche, Finanzierung",["m3"])
CH("mo4","Einheit 4: Arbeitslosigkeit und Arbeitsmarktpolitik","08.10.","Definitionen, aktive und passive Arbeitsmarktpolitik",["m4"])
CH("mo5","Einheit 5: Armut","20.10.","Absolut und relativ, Äquivalenzeinkommen, Deprivation, wer arm ist",["m5"])
CH("mo6","Einheit 6: Familienpolitik","29.10.","FLAF, Leistungen, Ziele, Erwerbsarbeit und Gender Pay Gap",["m6"])
CH("mo7","Einheit 7: Vermögen und Klima","05.11.","Gini, Umverteilung, Überreichtum, Umweltgerechtigkeit",["m7"])

INTRO("mo1","Zum Einstieg: Was ist der Sozialstaat, wozu braucht man ihn, und warum geht Sozialpolitik die Soziale Arbeit direkt an?")
INTRO("mo2","Wer bekommt die Flöte? Aus dieser Frage entwickelt die Einheit die Gerechtigkeitskonzepte und danach die drei Typen von Wohlfahrtsstaaten.")
INTRO("mo3","Wie viel gibt Österreich für Soziales aus, wofür, und wer bezahlt es? Die Einheit geht die Teilbereiche des Sozialstaats einzeln durch.")
INTRO("mo4","Wer gilt als arbeitslos, und was tut der Staat dagegen? Hier lernst du zwei Definitionen von Arbeitslosigkeit und die zwei Seiten der Arbeitsmarktpolitik.")
INTRO("mo5","Armut lässt sich auf mehrere Arten messen, und jede hat ihre Schwächen. Danach zeigt die Einheit, wer in Österreich besonders armutsgefährdet ist.")
INTRO("mo6","Familienpolitik ist eine Querschnittsmaterie: Sie wird anders finanziert als andere Bereiche und hängt eng mit Arbeitsmarkt und Gleichstellung zusammen.")
INTRO("mo7","Zum Schluss zwei Querschnittsthemen: Wie ungleich ist Vermögen verteilt, und wer verursacht die Klimakrise, wer leidet darunter?")

# ================================================================ Einheit 1
T("cd-staat","mo1","Was der Sozialstaat ist",
  "Die erste Einheit beginnt mit einem Bild: Der Sozialstaat ist das soziale Sicherheitsnetz, das wir uns gemeinsam gebaut haben. Wenn etwas Schlimmes passiert, stellt er sicher, dass wir gut und in Würde leben können. "
  "Die Folie zitiert damit eine Definition aus einem Podcast; sie betont das Gemeinsame und die Würde, nicht das Almosen.",
  [("m1",8)])
T("cd-wozu","mo1","Wozu ein Sozialstaat?",
  "Die Folie nennt vier Aufgaben des Sozialstaats, ausdrücklich als Auswahl („u. a.“). Er federt Marktrisiken in kapitalistischen Gesellschaften ab, etwa Arbeitslosigkeit, Krankheit oder Alter. "
  "Er stellt (soziale) Gleichheit her und stellt Gerechtigkeit her. Und er ermöglicht Inklusion und Teilhabe aller gesellschaftlichen Gruppen. Die Aufzählung stützt sich auf einen Text über die Begründungen des Wohlfahrtsstaats.",
  [("m1",9)])
T("cd-def","mo1","Sozialpolitik: eng und weit",
  "Sozialpolitik lässt sich eng oder weit verstehen. In einem engeren Verständnis fokussiert Sozialpolitik auf staatliche Sozialleistungen des Systems sozialer Sicherung, also auf die Maßnahmen des Sozialstaats. "
  "Weiter reichende Definitionen sehen Sozialpolitik als Interventionsform zur sozialen Absicherung sowie zur Gestaltung von Lebensbedingungen und Partizipationschancen. Hier geht es um den Gestaltungsspielraum des Sozialstaats: nicht nur auszahlen, sondern Lebensbedingungen formen.",
  [("m1",10)])
T("cd-sa","mo1","Warum Sozialpolitik für die Soziale Arbeit zählt",
  "Fachkräfte der Sozialen Arbeit übernehmen meist als Frontline-Worker staatliche Aufgaben im behördlichen Auftrag, sie arbeiten in Sozialeinrichtungen, die mit öffentlichen Mitteln gefördert sind, oder sind bei zivilgesellschaftlichen Organisationen beschäftigt. "
  "Damit hängt die Soziale Arbeit in allen drei Fällen vom Sozialstaat ab: von seinen Aufträgen, seinem Geld und seinen Regeln. Die Lehrveranstaltung will darum Hintergrundwissen zu Entstehung und Funktionsweise des österreichischen Sozialstaats geben, relevante Politikbereiche zeigen, ein Bewusstsein für aktuelle und zukünftige Herausforderungen schaffen und die Soziale Arbeit im Kontext von Sozialpolitik verorten.",
  [("m1",11),("m1",12)])
T("cd-floete","mo1","Die Flöte: wem gehört sie?",
  "Drei Kinder streiten um eine Flöte, und alle können ihren Anspruch gut begründen. Anna sagt: Ich kann als einzige Flöte spielen, was wollen die anderen damit? Bert sagt: Ich bin als einziger so arm, dass ich mir keine Flöte leisten kann. Carla sagt: Ich habe die Flöte wochenlang gebaut, und kaum bin ich fertig, wird sie mir weggenommen. "
  "Das Beispiel stammt in Anlehnung aus einem Buch über die Idee der Gerechtigkeit. Es zeigt, dass es nicht die eine gerechte Lösung gibt: Wer Bert die Flöte gibt, denkt an Bedarf, wer sie Carla gibt, an Leistung und Besitz, wer sie Anna gibt, an den größten Nutzen.",
  [("m1",13),("m2",4),("m2",5)])

# ================================================================ Einheit 2
T("cd-gerecht","mo2","Was ist soziale Gerechtigkeit?",
  "Gerechtigkeitstheorien gehen von verschiedenen Annahmen, Kriterien und Begründungen aus und kommen daher zu unterschiedlichen Prinzipien und Geltungsansprüchen. "
  "Unterschiedliche politische Philosophien bauen auf unterschiedlichen Gerechtigkeitskonzepten auf: Der Sozialismus auf Bedarfsgerechtigkeit, der Liberalismus auf Leistungsgerechtigkeit, der Konservativismus auf Besitzstandsgerechtigkeit.",
  [("m2",5)])
T("cd-bedarf","mo2","Bedarfsgerechtigkeit",
  "Bedarfsgerechtigkeit beruht auf der Erkenntnis, dass Menschen ungleiche Bedarfe haben, je nach Lebenssituation, Ausgangslage oder Gesundheitszustand. Sie bezieht sich häufig auf die Sicherung der minimalen oder „angemessenen“ Deckung von Grundbedürfnissen. "
  "Ziel ist die Absicherung eines sozio-kulturellen Existenzminimums und die Vermeidung von Armut. In der Praxis stehen dabei meist nicht Individuen im Zentrum, sondern Familien und Haushalte.",
  [("m2",6)])
T("cd-leistung","mo2","Leistungsgerechtigkeit",
  "Leistungsgerechtigkeit wirft sofort die Frage auf: Was ist Leistung? Das hängt von gesellschaftlicher Anerkennung und vom Kontext ab. Der derzeit gängige Maßstab ist der Markterfolg, also Geld. "
  "Viele Leistungen werden aber nicht über den Markt erbracht, etwa unentgeltliche Leistungen in der Familie und Versorgungstätigkeiten. Umstritten ist auch der Zusammenhang von Leistung und Vermögen: Bei Erbschaften stellt sich die Frage, welchen Stellenwert die individuelle Leistung überhaupt hat.",
  [("m2",7)])
T("cd-besitz","mo2","Besitzstandsgerechtigkeit",
  "Besitzstandsgerechtigkeit geht auf die „Anspruchstheorie“ (entitlement theory) zurück. Ihr Kern: Ungleiches Vermögen ist gerecht verteilt, weil es gerecht erworben wurde. "
  "Die Folie stellt dazu kritische Fragen: Wie erwirbt man Vermögen in einer Feudalgesellschaft, und wie in einer kapitalistischen Lohngesellschaft? Wer nach der Herkunft von Vermögen fragt, sieht, dass „gerecht erworben“ nicht selbstverständlich ist.",
  [("m2",8)])
T("cd-start","mo2","Startchancengerechtigkeit",
  "Startchancengerechtigkeit meint Gleichheit der Chancen für eine selbstbestimmte Lebensführung. Der Start kann sich auf verschiedene Zeitpunkte beziehen: den Beginn des Lebens, den Start ins Bildungs- und Ausbildungssystem oder den beruflichen Start. "
  "Vor dem Eintritt ins Berufsleben kann Ungleichheit der Startchancen unter anderem bedeuten: unterschiedliche Möglichkeiten der Eltern zur Sozialisation und gesellschaftlichen Positionierung ihrer Kinder, unterschiedliche Bildungs- und Ausbildungswege sowie Schenkungen und Vererbungen des ungleich verteilten Vermögens.",
  [("m2",9)])
T("cd-weitere","mo2","Generationen- und Umweltgerechtigkeit",
  "Zwei weitere Konzepte ergänzen die Liste. Generationengerechtigkeit fragt nach den Transfers zwischen Generationen, etwa von den Erwerbstätigen zu den Pensionist*innen. "
  "Umweltgerechtigkeit fragt danach, wer Umweltschäden verursacht und wer davon betroffen ist, denn beides ist oft ungleich verteilt. Dieses Konzept kommt in Einheit 7 beim Klima wieder.",
  [("m2",10),("m7",23)])
T("cd-entw","mo2","Entwicklung moderner Sozialstaaten",
  "Die Folie zeigt drei Phasen. Im 19. Jahrhundert, mit der Industrialisierung, entstehen erste Formen der kollektiven Organisation sozialer Risiken: Kranken-, Unfall- und Rentenversicherung. "
  "Im 20. Jahrhundert werden die sozialen Sicherungssysteme institutionalisiert und ausgeweitet, etwa um die Arbeitslosenversicherung. Im 20./21. Jahrhundert folgen Deregulierung und Flexibilisierung.",
  [("m2",12)])
T("cd-warum","mo2","Warum der Staat absichert",
  "Warum haben die Regierenden ein Interesse daran, die Bevölkerung sozial abzusichern? Die Folie sammelt mehrere Antworten: zur Stabilisierung und Legitimation von Herrschaft, als Ergebnis sozialer Kämpfe, als Notwendigkeit im Kapitalismus und als Wettbewerbsvorteil in der Demokratie. "
  "Die Liste ist offen, und die Gründe schließen einander nicht aus: Ein Sozialstaat kann zugleich erkämpft und für die Herrschenden nützlich sein.",
  [("m2",13)])
T("cd-modelle","mo2","Beveridge und Bismarck",
  "In fast allen westlichen Demokratien sind Wohlfahrtsstaaten entstanden, deren Ausgestaltung je nach historischen Machtverhältnissen variiert. Soziale Absicherung wird dabei aufgeteilt zwischen Staat, Markt und Familie, dazu kommt die Zivilgesellschaft. "
  "Zwei Grundmodelle stehen sich gegenüber. Das Beveridge-Modell ist steuerfinanziert und kennt allgemeine Ansprüche. Das Bismarck-Modell ist beitragsfinanziert, Ansprüche haben die Versicherten.",
  [("m2",15)])
T("cd-dimension","mo2","Dekommodifizierung, Stratifizierung, Familiarisierung",
  "Die Typologie der Wohlfahrtsstaatsregime von 1990 zeigte erstmals: Es gibt nicht einfach mehr oder weniger Staat, sondern sehr unterschiedliche Varianten. Sie misst zwei Dimensionen. "
  "(De)Kommodifizierung fragt, inwieweit Existenz und soziale Teilhabe unabhängig vom Verkauf der Arbeitskraft sind. (De)Stratifizierung fragt, wie die Gesellschaftsstruktur, insbesondere die Ungleichheit, durch die Sozialpolitik beeinflusst wird. "
  "Nach Kritik kam eine dritte Dimension dazu: (De)Familiarisierung fragt, inwieweit soziale Sicherung vom Familienverband entkoppelt ist.",
  [("m2",16)])
T("cd-liberal","mo2","Liberale Wohlfahrtsstaaten",
  "Liberale Wohlfahrtsstaaten bieten eine geringe, steuerfinanzierte Grundsicherung, dazu marktbasierte private Zusatzversicherungen. Der Grad an Dekommodifizierung ist gering: Arbeit und Arbeitswilligkeit sind die Grundvoraussetzung für den Empfang von Sozialleistungen. "
  "Bestehende soziale Ungleichheit wird so verfestigt. Länderbeispiele sind die USA und Großbritannien.",
  [("m2",20),("m3",8)])
T("cd-sozdem","mo2","Sozialdemokratische Wohlfahrtsstaaten",
  "Sozialdemokratische Wohlfahrtsstaaten bieten umfassende, steuerfinanzierte Sozialleistungen. Der Grad an Dekommodifizierung ist hoch, die Solidarität umfassend. Länderbeispiele sind Schweden und Dänemark.",
  [("m2",22),("m3",10)])
T("cd-konserv","mo2","Konservative Wohlfahrtsstaaten",
  "Konservative Wohlfahrtsstaaten haben statusgebundene, beitragsfinanzierte Sozialleistungen mit unterschiedlichen Versicherungssystemen für unterschiedliche Berufsgruppen. Die Kirche hat starken Einfluss, und die Familie spielt eine zentrale Rolle. "
  "Das zeigt sich etwa in der Familienpolitik: wenig Anreize für Erwerbsarbeit von Frauen, Care-Arbeit weitestgehend familiär organisiert. Der Grad an Dekommodifizierung ist mittel, für die eigene Klientel hoch. Vorwiegendes Ziel ist der Statuserhalt. Länderbeispiele sind Österreich und Deutschland.",
  [("m2",24),("m3",9)])
T("cd-at","mo2","Österreich als konservativer Wohlfahrtsstaat",
  "Österreich ist ein konservativer Wohlfahrtsstaat, ausgelegt auf Statuserhalt. Ansprüche können durch Erwerbsarbeit erworben werden oder als „Mitversicherte“. "
  "Basis ist der (männliche) Alleinverdiener mit lebenslangem Vollzeitarbeitsverhältnis, dem „Normalarbeitsverhältnis“. Die Familie spielt in der Wohlfahrtserbringung eine zentrale Rolle. "
  "In der Wiederholung von Einheit 4 wird das zusammengefasst: konservativer Wohlfahrtsstaat, Bismarck-Modell, mittlerer Grad an Dekommodifizierung, Ziel Statuserhalt.",
  [("m2",25),("m4",5)])

# ================================================================ Einheit 3
T("cd-ausgaben","mo3","Sozialausgaben und Sozialquote",
  "Die Sozialausgaben Österreichs sind seit 1990 stetig gestiegen. 2025 betrugen sie 171 762 Mio. Euro, das sind 33,3 % des BIP; diesen Anteil am BIP nennt man Sozialquote. "
  "Die Sozialquote schwankt weniger als die Ausgaben: Sie lag 1990 bei rund 26 %, machte in der Krise ab 2009 einen Sprung und erreichte 2020 in der Pandemie ihre Spitze. "
  "Die Einheit stützte sich auf einen Podcast mit den Fragen, wie sich die Ausgaben in 30 Jahren entwickelt haben, welche Bereiche besonders gestiegen sind und welche Erklärungen es dafür gibt.",
  [("m3",13),("m3",17),("m3",12)])
T("cd-bereiche","mo3","Teilbereiche und ihre Anteile",
  "Die Sozialausgaben verteilen sich auf Alter, Gesundheit, Invalidität, Hinterbliebene, Familie und Kinder, Arbeitslosigkeit sowie Wohnen und soziale Ausgrenzung. "
  "Alter ist mit großem Abstand der größte Bereich und ist auch am stärksten gewachsen: Sein Anteil stieg von rund 38 % 1995 auf rund 46 % 2025. Gesundheit liegt stabil bei rund einem Viertel. "
  "Der Anteil der Familie sank langsam von rund 12 % auf rund 9 %. Arbeitslosigkeit hatte 2020 eine Spitze, Wohnen und soziale Ausgrenzung bleibt bei rund 2 %.",
  [("m3",15),("m3",16),("m3",17)])
T("cd-finanz","mo3","Wie der Sozialstaat finanziert wird",
  "Die Finanzierung 2024 in Mio. Euro: Allgemeine Steuermittel sind der größte Block mit 64 777, dann folgen Arbeitgeber-Sozialbeiträge mit 53 127 und Sozialbeiträge der geschützten Personen, also der Versicherten, mit 40 128. "
  "Dazu kommen Transfers mit 23 296 und sonstige Einnahmen mit 2 259. Der österreichische Sozialstaat lebt also von Beiträgen und Steuern zugleich, obwohl er dem Bismarck-Modell zugerechnet wird.",
  [("m3",18)])
T("cd-alter","mo3","Alter",
  "Alter ist der größte Teil der österreichischen Sozialausgaben: 2025 ca. 46 %, 1990 waren es 39 %. Dazu gehören Pensionen, also Alterspensionen und andere Pensionen für Personen über 60, und das Pflegegeld für Personen über 60. "
  "Der Leistungsanspruch entsteht durch Versicherung oder Mitversicherung. Finanziert wird der Bereich über Beiträge, zu ungefähr gleichen Anteilen von Arbeitnehmer*innen und Arbeitgeber*innen, plus zusätzliche allgemeine Steuermittel.",
  [("m3",19)])
T("cd-gesund","mo3","Gesundheit",
  "Gesundheit ist der zweitgrößte Ausgabenposten, 2025 ca. 27 % (1990: 26,4 %). Gemeint sind die öffentlichen Gesundheitsausgaben für alle Altersgruppen. Es gibt eine Pflichtversicherung für alle Menschen, die in Österreich in irgendeiner Form am Erwerbsarbeitsmarkt oder in der sozialen Sicherung angedockt sind. "
  "Finanziert wird überwiegend über Beiträge, wobei die Beiträge der Arbeitnehmer*innen einen größeren Anteil haben als die der Arbeitgeber*innen, dazu kommen Transfers aus anderen Bereichen. "
  "Laut Daten des Hauptverbands sind 99,9 % der Bevölkerung versichert. Kleine Lücken gibt es aber, besonders bei älteren Studierenden, unregistrierten Migrant*innen, Arbeitslosen und schwer psychisch Erkrankten; laut Befragungsdaten könnten ca. 2 % nicht versichert sein. Nur 0,3 % geben in EU-SILC an, sich benötigte Gesundheitsleistungen nicht leisten zu können.",
  [("m3",20),("m3",21)])
T("cd-fam3","mo3","Familie",
  "Familie macht 2025 rund 9 % der Sozialausgaben aus (1990: 10,4 %). Die Mehrheit der Leistungen ist universell, also ohne Bedarfsprüfung. "
  "Im EU-Vergleich ist der Anteil an Sachleistungen wie Kinderbetreuungseinrichtungen niedrig. Finanziert wird der Bereich überwiegend durch allgemeine Steuermittel. Einheit 6 vertieft die Familienpolitik.",
  [("m3",22)])
T("cd-al3","mo3","Arbeitslosigkeit",
  "Arbeitslosigkeit macht 2025 ca. 4,9 % der Sozialausgaben aus (1990: 4,7 %), in den Pandemiejahren gab es einen Peak mit bis zu 10 %. "
  "Der Leistungsanspruch entsteht durch Versicherung in einem Erwerbsarbeitsverhältnis. Dazu gehören Arbeitslosengeld und Notstandshilfe sowie aktive und aktivierende Arbeitsmarktpolitik über das AMS-Budget. Finanziert wird überwiegend durch Beiträge, zu ca. gleichen Teilen von Arbeitnehmer*innen und Arbeitgeber*innen.",
  [("m3",23)])
T("cd-wohnen","mo3","Wohnen und soziale Ausgrenzung",
  "Wohnen und soziale Ausgrenzung ist mit 2,2 % der Sozialausgaben 2025 der kleinste Bereich (1990: 1,6 %). Die wichtigste Leistung ist die Sozialhilfe bzw. Bedarfsorientierte Mindestsicherung. "
  "Sie ist das letzte soziale Netz, unterliegt einer Bedarfsprüfung auf Haushaltsebene und ist steuerfinanziert. Gerade dieser kleine Bereich steht in der politischen Debatte oft im Mittelpunkt, wie die aktuelle Viertelstunde mit der Forderung nach strengeren Sozialhilferegeln zeigte.",
  [("m3",24),("m3",3)])

# ================================================================ Einheit 4
T("cd-aldef","mo4","Arbeitslosigkeit: EU und AMS",
  "Es gibt zwei Definitionen von Arbeitslosigkeit. Nach der EU-Definition sind Personen arbeitslos, die während einer bestimmten, abgefragten Woche nicht erwerbstätig waren, aktiv einen Arbeitsplatz suchen und innerhalb von zwei Wochen für eine neue Erwerbstätigkeit verfügbar wären. Diese Zahl stammt aus einer Befragung. "
  "Nach der AMS-Definition sind Personen arbeitslos, die zum Stichtag am letzten Werktag im Monat bei den regionalen Geschäftsstellen des AMS als arbeitslos vorgemerkt waren. Hier zählt also die Registrierung.",
  [("m4",11)])
T("cd-alzahl","mo4","Arbeitslose und Schulungsteilnehmer*innen",
  "Im September 2026 waren 306.624 Personen arbeitslos, dazu kamen 74.535 Schulungsteilnehmer*innen; die Arbeitslosenquote lag bei 7,1 %. "
  "Die Grafik von 2023 bis 2026 zeigt einen deutlichen Jahresrhythmus mit Spitzen jeweils im Winter. Wer in einer Schulung ist, zählt nicht als arbeitslos, deshalb werden beide Gruppen nebeneinander gezeigt.",
  [("m4",12)])
T("cd-lzbl","mo4","Langzeitbeschäftigungslosigkeit",
  "Langzeitbeschäftigungslos sind Personen, die zumindest zwölf Monate beim AMS gemeldet waren. Anders als bei der Langzeitarbeitslosigkeit werden hier Schulungszeiten oder auch die Suche nach einer Lehrstelle gleich behandelt wie Arbeitslosigkeit, sie unterbrechen die Dauer also nicht. "
  "Die Grafik seit 2007 zeigt einen starken Anstieg ab 2013, einen Höchststand nach der Pandemie und seit 2023 wieder einen Anstieg.",
  [("m4",13),("m4",14)])
T("cd-amp","mo4","Aktive und passive Arbeitsmarktpolitik",
  "Passive Arbeitsmarktpolitik umfasst Leistungen zur Existenzsicherung, etwa Arbeitslosengeld und Notstandshilfe. Aktive Arbeitsmarktpolitik will die Arbeitsmarktintegration verbessern, durch „Matching“ von Arbeitssuchenden und freien Stellen. "
  "Bei den Ausgaben lagen die passiven Ausgaben lange deutlich über den aktiven. Die aktiven Ausgaben sind aber langfristig gestiegen, und in den letzten Jahren liegen beide etwa gleich hoch. 2020 sprangen die Gesamtausgaben in der Pandemie stark an.",
  [("m4",16),("m4",17)])
T("cd-aktiv","mo4","Was aktive Arbeitsmarktpolitik tut",
  "Die Folie nennt sechs Bereiche aktiver Arbeitsmarktpolitik. Unterstützung bei der Arbeitssuche, etwa Jobmatching, Bewerbungstraining, Berufsinformation und Beratung. Förderung von Aus- und Weiterbildung, also Anpassung der Qualifikationen an die Anforderungen des Marktes. "
  "Beschäftigungsförderung im privaten Sektor, etwa mit der Eingliederungsbeihilfe, und im öffentlichen Sektor, etwa in Sozialökonomischen Betrieben. Förderung der Mobilität, zum Beispiel Hilfe bei der Suche nach geeigneter Kinderbetreuung. "
  "Und Unterstützung bei der Bewältigung persönlicher Probleme wie Sucht, Schulden oder Wohnungslosigkeit.",
  [("m4",18)])
T("cd-arbeit","mo4","Wozu Arbeit, warum Arbeitslosigkeit ein Problem ist",
  "Die Einheit beginnt mit zwei Fragen: Wozu brauchen wir Arbeit, und warum ist Arbeitslosigkeit ein Problem? Im konservativen österreichischen Sozialstaat hängen die meisten Ansprüche an der Erwerbsarbeit, etwa auf Arbeitslosengeld, das durch Versicherung in einem Erwerbsarbeitsverhältnis entsteht. "
  "Wer arbeitslos ist, verliert also nicht nur Einkommen, sondern muss auch mit einem hohen Armutsrisiko rechnen, wie Einheit 5 zeigt. Zum Text der Einheit wurden die Begriffe Arbeitskräfteangebot, Lock-in-Effekte und Mitnahmeeffekte besprochen.",
  [("m4",9),("m3",23),("m4",8),("m5",21)])

# ================================================================ Einheit 5
T("cd-absrel","mo5","Absolute und relative Armut",
  "Absolute Definitionen von Armut legen ein bestimmtes Minimum als Armutsgrenze fest, man spricht von existenzieller Armut. Beispiel: Arm ist, wer mit weniger als 2 Dollar pro Tag auskommen muss. "
  "Relative Definitionen orientieren sich daran, was gesellschaftlich „üblich“ ist. Beispiel: Armutsgefährdet ist, wer mit weniger als 60 % des Medianeinkommens im jeweiligen Land auskommen muss.",
  [("m5",8)])
T("cd-einkarm","mo5","Einkommensarmut und ihre Kritik",
  "Bei der Einkommensarmut wird Armut an der Höhe des verfügbaren Einkommens festgemacht. Das ist die gängigste Definition von Armut. "
  "Die Folie nennt drei Kritikpunkte: Sie berücksichtigt nicht unterschiedliche Bedürfnisse und Lebenslagen; gleiches Einkommen hat nicht für alle die gleiche Wirkung; und relative Einkommensarmut kann nie „beseitigt“ werden, weil sie sich immer an der Verteilung orientiert.",
  [("m5",9)])
T("cd-haeq","mo5","Haushaltsäquivalenzeinkommen",
  "Das Haushaltsäquivalenzeinkommen ist eine Kennzahl, mit der man Armutsbetroffenheit zwischen verschiedenen Haushalten vergleichen kann. Hintergrund: Im gemeinsamen Haushalt werden viele Güter, vor allem Wohnraum, gemeinsam genutzt, daraus ergeben sich Größenvorteile. "
  "Berechnet wird das Gesamteinkommen des Haushalts geteilt durch die Zahl der Haushaltsmitglieder nach Erwachsenenäquivalenten: 1,0 für das erste erwachsene Haushaltsmitglied, 0,5 für jedes weitere erwachsene Mitglied über 14 Jahre und 0,3 für jedes Kind unter 14 Jahren. "
  "Problematisch ist das, wenn mehrere Personen in einer Wohnung wohnen, aber keinen gemeinsamen Haushalt führen, etwa in einer WG.",
  [("m5",10)])
T("cd-schwelle","mo5","Armutsgefährdungsschwelle",
  "Die Armutsgefährdungsschwelle liegt bei 60 % des Medianeinkommens. Laut EU-SILC 2025 beträgt sie für einen Einpersonenhaushalt 1.827 Euro monatlich (12 Mal im Jahr) bzw. 21.928 Euro im Jahr. "
  "Für größere Haushalte erhöht sich der Wert um den Faktor 0,5 pro weiterer erwachsener Person und um den Faktor 0,3 pro Kind unter 14 Jahren, also genau nach den Gewichten des Äquivalenzeinkommens. "
  "Die Beträge ändern sich jedes Jahr; wichtig ist das Prinzip: Ein Haushalt mit zwei Erwachsenen braucht nicht das Doppelte, sondern das 1,5-fache.",
  [("m5",11),("m5",10)])
T("cd-refbud","mo5","Referenzbudgets",
  "Referenzbudgets sind eine Orientierungshilfe für die notwendigen monatlichen Ausgaben eines Haushalts. Sie beinhalten unter anderem Miet- und Energiekosten, Nahrungsmittel, unregelmäßige Ausgaben für Kleidung oder Ähnliches und soziale Teilhabe. "
  "Die Annahmen: monatliche Kosten, Mietwohnung, kein Autobesitz, keine regionalen Unterschiede. Der Vergleich auf der Folie zeigt, dass die Referenzbudgets 2026 bei allen Haushaltstypen über der Armutsgefährdungsschwelle liegen, besonders bei Haushalten mit Kindern.",
  [("m5",12)])
T("cd-depriv","mo5","Armut als Deprivation",
  "Ein anderer Zugang versteht Armut über Lebensstandard und Deprivation. Armut ist hier mangelnde soziale Teilhabe aufgrund eines Mangels an Ressourcen. "
  "Deprivation bedeutet beschränkten Zugang zu einem gewissen Lebensstandard und den damit verbundenen Gütern. Es geht um soziale Ausgrenzung in Lebensbereichen, die als notwendig erachtet werden, und zwar unabhängig von monetärer Armut.",
  [("m5",13)])
T("cd-erhdep","mo5","Erhebliche materielle Deprivation",
  "Erheblich materiell depriviert ist ein Haushalt, der sich mindestens sieben von zwölf Ausgaben nicht leisten kann: mindestens einmal im Jahr auf Urlaub fahren, unerwartete Ausgaben tätigen (bis zu 1.160 Euro), laufende Kosten pünktlich bezahlen, regelmäßig eine vollwertige Mahlzeit, Besitz eines Autos, abgenutzte Möbel ersetzen, "
  "eine Internetverbindung haben, abgenutzte Kleidung ersetzen, mindestens 2 Paar Schuhe besitzen, einen kleinen Geldbetrag für sich selbst ausgeben, Freizeitaktivitäten ausüben und Freund*innen zum Essen treffen. "
  "Am häufigsten nicht leistbar sind 2025 unerwartete Ausgaben (20,9 %) und ein Urlaub im Jahr (17,8 %). Erheblich materiell und sozial benachteiligt sind insgesamt 2,9 %.",
  [("m5",14),("m5",19)])
T("cd-eusilc","mo5","Armut in Österreich: der EU-Indikator",
  "Der EU-Indikator für Armuts- oder Ausgrenzungsgefährdung kombiniert drei Merkmale: Armutsgefährdung nach Einkommen, erhebliche materielle und soziale Benachteiligung, und keine oder sehr niedrige Erwerbsintensität im Haushalt. "
  "2025 waren 1 441 000 Personen armutsgefährdet (15,9 %), 261 000 erheblich materiell und sozial benachteiligt (2,9 %) und 444 000 lebten in Haushalten mit keiner oder sehr niedriger Erwerbsintensität (6,9 %). "
  "Insgesamt waren 1 686 000 Personen armuts- oder ausgrenzungsgefährdet, das sind 18,6 %. Davon waren 392 000 mehrfach betroffen (4,3 %) und 1 294 000 nur durch eines der Merkmale (14,3 %).",
  [("m5",18)])
T("cd-wer","mo5","Wer armutsgefährdet ist",
  "Die Grafiken nach EU-SILC 2025 zeigen die Armutsgefährdung jeweils vor und nach Sozialleistungen. Insgesamt sind es nach Sozialleistungen rund 16 %, vor Sozialleistungen rund 24 %. "
  "Besonders betroffen sind Menschen ohne österreichische Staatsbürgerschaft (nach Sozialleistungen rund 37 %, vorher rund 50 %) und Kinder und Jugendliche unter 17 (rund 22 %, vorher rund 37 %). "
  "Bei Frauen über 65 ist der Unterschied vor und nach Sozialleistungen klein (rund 21 % zu rund 19 %), weil Pensionen hier nicht als Sozialleistung herausgerechnet werden.",
  [("m5",20)])
T("cd-erwerb","mo5","Erwerbsstatus und Dauer der Arbeitslosigkeit",
  "Arbeitslose sind am stärksten armutsgefährdet: nach Sozialleistungen rund 47 %, vor Sozialleistungen rund 67 %. Vollzeit Erwerbstätige liegen bei rund 8 %, Teilzeitbeschäftigte bei rund 12 %, bei Teilzeit unter 12 Stunden steigt das Risiko auf rund 22 %. "
  "Das Risiko wächst mit der Dauer der Arbeitslosigkeit: Bei 1 bis 5 Monaten sind es nach Sozialleistungen rund 19 %, bei 6 bis 11 Monaten rund 33 %, bei ganzjähriger Arbeitslosigkeit rund 48 %. Vor Sozialleistungen wären es bei ganzjähriger Arbeitslosigkeit sogar rund 78 %. "
  "Sozialleistungen senken die Armutsgefährdung also deutlich, beseitigen sie aber nicht.",
  [("m5",21),("m5",22)])
T("cd-famstand","mo5","Familienform und Armut",
  "Nach Familienform sind Einelternhaushalte am stärksten betroffen: nach Sozialleistungen rund 44 %, vorher rund 59 %. Es folgen Mehrpersonenhaushalte mit mindestens 3 Kindern mit rund 34 % (vorher rund 49 %). "
  "Mehrpersonenhaushalte ohne Kinder liegen nur bei rund 9 % (vorher rund 13 %). Kinder sind also ein Armutsrisiko, vor allem wenn nur ein Elternteil verdient.",
  [("m5",23),("m6",18)])
T("cd-paar","mo5","Erwerbsarmut: Person oder Haushalt?",
  "Ein Blogbeitrag zeigt die Erwerbsarmutsgefährdung in Paarhaushalten einmal nach dem eigenen Personeneinkommen und einmal nach dem Haushaltseinkommen. Bei Frauen mit Kind wären laut Personeneinkommen 33 % erwerbsarmutsgefährdet, laut Haushaltseinkommen nur 7 %. "
  "Bei Männern mit Kind ist es umgekehrt: 5 % laut Personeneinkommen, 10 % laut Haushaltseinkommen. Die Messung am Haushalt verdeckt also, dass viele Frauen von ihrem eigenen Einkommen nicht leben könnten und vom Partner abhängig sind.",
  [("m5",24)])

# ================================================================ Einheit 6
T("cd-famfin","mo6","Familienpolitik: Eckdaten",
  "Familienpolitik wird gemischt finanziert, aus Beiträgen, Steuern und allgemeinen Budgetmitteln. Zentrales Instrument ist der Familienlastenausgleichsfonds (FLAF), der zu 80 % aus Dienstgeberbeiträgen und zu 10 % aus Steuermitteln gespeist wird. "
  "Ca. 70 % der Leistungen sind monetäre Transfers, also Geld und Steuererleichterungen, 30 % Sachleistungen. Anspruchsvoraussetzung ist meist der Lebensmittelpunkt in Österreich. "
  "Das unterscheidet Familienpolitik von anderen Bereichen: Der Anspruch hängt nicht an einer vorherigen Einzahlung ins System.",
  [("m6",11),("m7",5)])
T("cd-famleist","mo6","Leistungen für Familien",
  "Die Folie teilt die Leistungen in Geld und Infrastruktur. Geld: Die Familienbeihilfe für alle Familien mit Kindern (bis max. 24 Jahre) aus dem FLAF; das Kinderbetreuungsgeld als finanzielle Leistung für Jungeltern (Kinder 0 bis ca. 3 Jahre) aus dem FLAF; der Familienbonus Plus als steuerliche Entlastung für Eltern von Kindern unter 18 Jahren, steuerfinanziert. "
  "Infrastruktur: die Schulbuchaktion für alle Schüler*innen und Eltern aus dem FLAF; die Schüler*innenfreifahrt als Fahrtkostenzuschuss zur Ausbildungsstätte; Kinderbildung und -betreuung für alle Kinder bis zum Schuleintritt, mit Ausbaustufen seit 2008 und finanziert von Bund, Ländern und Gemeinden; und der beitragsfreie Pflichtkindergarten im letzten Jahr vor dem Schuleintritt aus dem allgemeinen Budget.",
  [("m6",13),("m7",6)])
T("cd-flaf","mo6","Wofür der FLAF ausgibt",
  "Die FLAF-Auszahlungen 2019 zeigen, wohin das Geld geht: Die Hälfte, 50 %, geht in die Familienbeihilfe. 22 % sind Transfers an Sozialversicherungsträger, etwa Pensionsbeiträge für Kindererziehungszeiten und Wochengeld. "
  "17 % gehen ins Kinderbetreuungsgeld, 8 % in Fahrtenbeihilfe, Freifahrten und Schulbücher, 2 % in Unterhaltsvorschüsse und 1 % in sonstige Maßnahmen wie den Mutter-Kind-Pass oder Familienberatungsstellen. "
  "Im EU-Vergleich geben skandinavische Länder am meisten für Familien aus.",
  [("m6",14),("m6",12)])
T("cd-famquer","mo6","Familienpolitik als Querschnittsmaterie",
  "Familienpolitik ist eine Querschnittsmaterie. Weil Familien im Regelfall Personen aller Altersgruppen mit unterschiedlichen Agenden und in verschiedenen Lebenssituationen umfassen, hat sie deutliche Berührungspunkte mit anderen Politikfeldern, unter anderem mit Sozialpolitik, Gesundheitspolitik und insbesondere Arbeitsmarktpolitik. "
  "Das Zitat stammt aus der Einleitung zum Österreichischen Familienbericht.",
  [("m6",15)])
T("cd-famziele","mo6","Ziele der Familienpolitik",
  "Ursprüngliches Ziel der österreichischen Familienpolitik waren Armutsvermeidung und Existenzsicherung von Familien und Kindern. "
  "In den letzten Jahrzehnten kamen weitere Ziele dazu: Ausbau der Kinderbetreuung, finanzielle Anreize zur partnerschaftlichen Aufteilung, Arbeitsmarktintegration und Wiedereinstieg von Frauen, Erweiterung der Zielgruppe (Großeltern, Patchworkfamilien usw.), Verbesserung der Bildungschancen und Erhöhung der Geburtenrate.",
  [("m6",17)])
T("cd-famarmut","mo6","Materielle Sicherung durch Familienleistungen",
  "Wie gut sichern Familienleistungen ab? Die Folien zeigen: Alleinerziehende und Haushalte mit drei oder mehr Kindern sind seit Jahren am stärksten von Armut oder Ausgrenzung bedroht. "
  "Familienleistungen sind für Haushalte mit niedrigem Einkommen besonders wichtig: Im untersten Einkommenszehntel machen sie über 40 % des Einkommens aus, im obersten unter 5 %. Den größten Teil bilden direkte Geldleistungen.",
  [("m6",18),("m6",19),("m6",20)])
T("cd-erwerbsq","mo6","Erwerbstätigkeit und Teilzeit nach Kindern",
  "Kinder wirken auf die Erwerbsarbeit von Frauen und Männern entgegengesetzt. Männer mit Kindern bis 15 Jahre haben die höchste Erwerbstätigenquote, rund 91 bis 93 %, und arbeiten kaum Teilzeit, unter 10 %. "
  "Frauen mit Kindern bis 15 Jahre haben eine niedrigere Erwerbstätigenquote und die höchste Teilzeitquote: Sie stieg von rund 63 % 2005 auf rund 74 % 2025. "
  "Das passt zum konservativen Wohlfahrtsstaat, in dem Care-Arbeit weitestgehend familiär organisiert ist.",
  [("m6",21),("m6",22),("m2",24)])
T("cd-kgeld","mo6","Wer Kindergeld bezieht",
  "Ein Ländervergleich zeigt, wie Kindergeld bzw. Elternleistungen zwischen Männern und Frauen verteilt sind. In Luxemburg beziehen Männer mehr als die Hälfte, in Schweden, Island und Dänemark fast die Hälfte. "
  "Österreich gehört dagegen zu den Ländern mit dem geringsten Männeranteil, nur wenige Prozent. Finanzielle Anreize zur partnerschaftlichen Aufteilung sind zwar ein Ziel der Familienpolitik, wirken aber bisher wenig.",
  [("m6",23),("m6",17)])
T("cd-gpg","mo6","Gender Pay Gap",
  "Der Gender Pay Gap 2024 hängt davon ab, was man vergleicht. Bei den Bruttostundenlöhnen beträgt er rund 18 %, bei ganzjährig Vollzeitbeschäftigten rund 12 %, bei den Bruttojahresgehältern aller Beschäftigten rund 33 %. "
  "Der große Abstand bei den Jahresgehältern entsteht vor allem durch Teilzeit. Dazu kommt: Branchen mit hohem Frauenanteil, etwa Gesundheits- und Sozialwesen oder Erziehung und Unterricht, haben oft einen niedrigen Vollzeitanteil und ein niedrigeres Medianeinkommen.",
  [("m6",24),("m6",25)])
T("cd-famkons","mo6","Familie im konservativen Wohlfahrtsstaat",
  "Familie spielt im konservativen Wohlfahrtsstaat eine wesentliche Rolle in der Wohlfahrtserbringung. Die Diskussionsfrage der Einheit: Wie gut unterstützt der Staat Familien derzeit dabei, diese Rolle zu erfüllen, und welche Verbesserungen oder Neuausrichtung wären denkbar? "
  "Die Daten der Einheit liefern Argumente: hohe Armutsgefährdung von Alleinerziehenden und kinderreichen Familien, wenig Sachleistungen, hohe Teilzeit von Müttern und kaum Väterbeteiligung beim Kindergeld.",
  [("m6",26),("m3",22),("m6",22),("m6",23)])

# ================================================================ Einheit 7
T("cd-gini","mo7","Der Gini-Koeffizient",
  "Der Gini-Koeffizient ist ein Maß für die (Un)Gleichheit einer Verteilung. Er liegt zwischen 0 und 1: 0 bedeutet völlige Gleichverteilung, 1 bedeutet, eine Person besitzt alles und der Rest nichts. "
  "Je höher der Wert, desto ungleicher die Verteilung. Er gewichtet allerdings die Mitte einer Verteilung stärker als das obere und untere Ende.",
  [("m7",9),("m7",13)])
T("cd-umvert7","mo7","Umverteilung durch Pensionen, Transfers und Abgaben",
  "Wie stark der Sozialstaat Einkommen ausgleicht, zeigt eine Berechnung für 2024. Der Gini-Koeffizient der Markteinkommen liegt bei 0,49. Pensionen senken ihn um 27 % auf 0,36, Transfers um weitere 12 % auf 0,32, Abgaben um 18 % auf 0,26 beim verfügbaren Einkommen. "
  "Insgesamt sinkt die Ungleichheit um 47 %. Den größten Beitrag leisten also die Pensionen. "
  "Auch das Verhältnis zwischen dem obersten und dem untersten Fünftel (S80/S20) sinkt von 9,21 auf 3,93, um 57 %.",
  [("m7",10)])
T("cd-vermvert","mo7","Vermögen in Österreich und Europa",
  "Vermögen ist viel ungleicher verteilt als Einkommen. Beim Nettovermögen hat Österreich einen der höchsten Gini-Werte in Europa, beim verfügbaren Einkommen liegt es dagegen unter dem Durchschnitt. "
  "Gleichzeitig ist der Anteil vermögensbezogener Steuern am BIP in Österreich besonders niedrig, rund 0,5 %, und damit weit unter dem OECD-Durchschnitt. Der Sozialstaat gleicht also Einkommen stark aus, Vermögen kaum.",
  [("m7",11),("m7",12)])
T("cd-messung","mo7","Probleme bei der Messung von Vermögen",
  "Vermögensverteilung ist schwer zu messen. Es gibt kaum Daten zu sehr hohen Vermögen, und Befragungsdaten erfassen das oberste Vermögenszehntel oder -prozent kaum. "
  "Listen der Reichsten wie die Forbes-Liste folgen keiner wissenschaftlichen Methodik und beruhen auf Schätzungen. „Reichtum“ ist anders als „Armutsgefährdung“ nicht wissenschaftlich definiert. Und Gini-Koeffizienten gewichten die Mitte stärker als das obere und untere Ende einer Verteilung.",
  [("m7",13)])
T("cd-warumverm","mo7","Warum Vermögen in den Blick nehmen?",
  "Warum soll sich Sozialpolitik mit Vermögen beschäftigen? Erstens ist staatliche Infrastruktur bzw. der Sozialstaat mehr als Umverteilung von Einkommen, er umfasst etwa Infrastruktur sowie die Ermöglichung und den Schutz von Privateigentum. "
  "Zweitens gehen Vermögen und Eigentum mit Möglichkeiten zur Privatnutzung und zur Ausschließung anderer einher.",
  [("m7",14)])
T("cd-ueber","mo7","Überreichtum",
  "Überreichtum ist der Versuch eines Gegenbegriffs zu „Armut“. Der Gedanke: Ab einer gewissen Menge geht die Quantität des Vermögens in eine neue Qualität über, nämlich in wirtschaftliche und politische Macht. "
  "Überreichtum unterminiert damit das Prinzip der politischen Gleichheit in einer Demokratie. Wo die Überreichtumsgrenze liegt, ist offen; die Einheit fragte danach als Stimmungsbild.",
  [("m7",15)])
T("cd-klima","mo7","Klimakrise: zu viele Ressourcen",
  "Die Klimakrise heißt: Die Menschheit verbraucht zu schnell zu viele Ressourcen. Die weltweite Rohstoffentnahme ist von rund 27 Milliarden Tonnen 1970 auf über 90 Milliarden Tonnen 2017 gestiegen, bei Biomasse, fossilen Brennstoffen, Erzen und vor allem nicht-metallischen Mineralien. "
  "Die Folie stellt dann die Frage: Ist es wirklich „die Menschheit“? Denn der Verbrauch ist sehr ungleich verteilt.",
  [("m7",17),("m7",18),("m7",19)])
T("cd-klimavert","mo7","Die Verteilungsdimension der Klimakrise",
  "Die Übernutzung von Ökosystemen wird vor allem durch ressourcenintensive Produktions- und Konsummuster in den Industriestaaten verursacht: „The wealthy few stress the planet“. "
  "Nur 11 % der Weltbevölkerung sind für etwa 50 % des CO2-Ausstoßes verantwortlich, während 50 % der Menschen nur 11 % emittieren. Ca. 16 % der Bevölkerung verbrauchen 57 % der Elektrizität. 33 % des globalen nachhaltigen Stickstoffbudgets werden für die Fleischproduktion in Europa verwendet, wo ca. 7 % der Weltbevölkerung leben. "
  "Beim Wachstum der Emissionen 1990 bis 2015 waren die reichsten 10 % für 46 % verantwortlich, die ärmsten 50 % nur für 6 %. In der EU hat das reichste Prozent einen CO2-Fußabdruck von rund 55 Tonnen pro Kopf, vor allem durch Flugreisen; die ärmere Hälfte kommt auf rund 5 Tonnen.",
  [("m7",22),("m7",20),("m7",21)])
T("cd-umweltg","mo7","Umweltgerechtigkeit",
  "Bei Umweltproblemen liegen Verursacher und Betroffene oft weit auseinander. Die reichsten Teile der Bevölkerung sind für den Großteil der Probleme verantwortlich, leiden aber kaum unter den Folgen. "
  "Das gilt sowohl auf globaler als auch auf regionaler Ebene. Umweltgerechtigkeit ist damit eines der Gerechtigkeitskonzepte aus Einheit 2, angewandt auf die Klimakrise.",
  [("m7",23),("m2",10)])

# ================================================================ Kernfragen
OPEN(1,"Einheit 1","Wozu braucht es einen Sozialstaat, und was versteht man unter Sozialpolitik im engeren und im weiteren Sinn?","Vier Aufgaben, enge und weite Definition.",
 [("Abfederung von Marktrisiken in kapitalistischen Gesellschaften.",[("m1",9)]),
  ("Herstellung von (sozialer) Gleichheit und von Gerechtigkeit.",[("m1",9)]),
  ("Ermöglichung von Inklusion und Teilhabe aller gesellschaftlichen Gruppen.",[("m1",9)]),
  ("Eng: staatliche Sozialleistungen des Systems sozialer Sicherung, also Maßnahmen des Sozialstaats.",[("m1",10)]),
  ("Weit: Interventionsform zur sozialen Absicherung und zur Gestaltung von Lebensbedingungen und Partizipationschancen.",[("m1",10)])],"mo1")
OPEN(2,"Einheit 1","Warum ist Sozialpolitik für die Soziale Arbeit wichtig?","Frontline-Work, öffentliche Mittel, Zivilgesellschaft.",
 [("Fachkräfte übernehmen meist als Frontline-Worker staatliche Aufgaben im behördlichen Auftrag.",[("m1",11)]),
  ("Sie arbeiten in Sozialeinrichtungen, die mit öffentlichen Mitteln gefördert sind.",[("m1",11)]),
  ("Oder sie sind bei zivilgesellschaftlichen Organisationen beschäftigt.",[("m1",11)]),
  ("Sozialpolitik bestimmt damit Aufträge, Geld und Regeln der Sozialen Arbeit; Soziale Arbeit ist im Kontext von Sozialpolitik zu verorten.",[("m1",12)])],"mo1")
OPEN(3,"Einheit 2","Beschreibe die drei zentralen Gerechtigkeitskonzepte und ordne sie politischen Philosophien zu. Nenne ein weiteres Konzept.","Bedarf, Leistung, Besitzstand; Startchancen.",
 [("Sozialismus: Bedarfsgerechtigkeit; ungleiche Bedarfe, Sicherung eines sozio-kulturellen Existenzminimums, Vermeidung von Armut.",[("m2",5),("m2",6)]),
  ("Liberalismus: Leistungsgerechtigkeit; Maßstab derzeit Markterfolg, unbezahlte Leistungen in Familie und Versorgung fallen heraus.",[("m2",5),("m2",7)]),
  ("Konservativismus: Besitzstandsgerechtigkeit; ungleiches Vermögen gilt als gerecht verteilt, weil gerecht erworben.",[("m2",5),("m2",8)]),
  ("Startchancengerechtigkeit: Gleichheit der Chancen für eine selbstbestimmte Lebensführung, etwa bei Bildung und Erbschaften.",[("m2",9)]),
  ("Außerdem Generationengerechtigkeit und Umweltgerechtigkeit.",[("m2",10)])],"mo2")
OPEN(4,"Einheit 2","Wie haben sich moderne Sozialstaaten entwickelt, und warum hat die Politik ein Interesse an sozialer Absicherung?","Drei Phasen, mehrere Begründungen.",
 [("19. Jahrhundert, Industrialisierung: erste kollektive Organisation sozialer Risiken (Kranken-, Unfall-, Rentenversicherung).",[("m2",12)]),
  ("20. Jahrhundert: Institutionalisierung der Sicherungssysteme, Ausweitung etwa um die Arbeitslosenversicherung.",[("m2",12)]),
  ("20./21. Jahrhundert: Deregulierung und Flexibilisierung.",[("m2",12)]),
  ("Interesse der Politik: Stabilisierung und Legitimation von Herrschaft.",[("m2",13)]),
  ("Außerdem: Ergebnis sozialer Kämpfe, Notwendigkeit im Kapitalismus, Wettbewerbsvorteil in der Demokratie.",[("m2",13)])],"mo2")
OPEN(5,"Einheit 2","Beschreibe die drei Typen von Wohlfahrtsstaaten mit den Dimensionen, nach denen sie unterschieden werden. Wo steht Österreich?","Dekommodifizierung, Stratifizierung, Familiarisierung; liberal, sozialdemokratisch, konservativ.",
 [("Dekommodifizierung: Wie unabhängig sind Existenz und Teilhabe vom Verkauf der Arbeitskraft?",[("m2",16)]),
  ("Stratifizierung: Wie beeinflusst Sozialpolitik die Gesellschaftsstruktur und Ungleichheit? Nach Kritik ergänzt: Familiarisierung.",[("m2",16)]),
  ("Liberal: geringe steuerfinanzierte Grundsicherung, private Zusatzversicherung, geringe Dekommodifizierung, verfestigt Ungleichheit (USA, Großbritannien).",[("m2",20)]),
  ("Sozialdemokratisch: umfassende steuerfinanzierte Leistungen, hohe Dekommodifizierung, umfassende Solidarität (Schweden, Dänemark).",[("m2",22)]),
  ("Konservativ: statusgebundene beitragsfinanzierte Leistungen nach Berufsgruppen, zentrale Rolle der Familie, mittlere Dekommodifizierung, Statuserhalt (Österreich, Deutschland).",[("m2",24)]),
  ("Österreich: konservativ, Bismarck-Modell, Ansprüche über Erwerbsarbeit oder Mitversicherung, Basis männlicher Alleinverdiener.",[("m2",25),("m4",5)])],"mo2")
OPEN(6,"Einheit 3","Beschreibe die Teilbereiche des österreichischen Sozialstaats: Anteil an den Sozialausgaben, Anspruch und Finanzierung.","Alter, Gesundheit, Familie, Arbeitslosigkeit, Wohnen und soziale Ausgrenzung.",
 [("Alter: größter Teil (ca. 46 %), Pensionen und Pflegegeld über 60, Anspruch durch (Mit-)Versicherung, Beiträge plus Steuermittel.",[("m3",19)]),
  ("Gesundheit: zweitgrößter Posten (ca. 27 %), Pflichtversicherung, überwiegend Beiträge, Arbeitnehmer*innen zahlen mehr.",[("m3",20)]),
  ("Familie: rund 9 %, überwiegend universell, wenig Sachleistungen, überwiegend Steuermittel.",[("m3",22)]),
  ("Arbeitslosigkeit: ca. 4,9 %, Anspruch durch Versicherung, Arbeitslosengeld, Notstandshilfe, AMS, überwiegend Beiträge.",[("m3",23)]),
  ("Wohnen und soziale Ausgrenzung: 2,2 %, Sozialhilfe als letztes Netz mit Bedarfsprüfung auf Haushaltsebene, steuerfinanziert.",[("m3",24)]),
  ("Insgesamt 2025 33,3 % des BIP; größter Finanzierungsblock sind allgemeine Steuermittel, dann Arbeitgeberbeiträge.",[("m3",17),("m3",18)])],"mo3")
OPEN(7,"Einheit 4","Wie wird Arbeitslosigkeit definiert, und was unterscheidet aktive von passiver Arbeitsmarktpolitik?","EU und AMS, Langzeitbeschäftigungslosigkeit, aktiv und passiv.",
 [("EU: in der abgefragten Woche nicht erwerbstätig, aktiv suchend, binnen zwei Wochen verfügbar.",[("m4",11)]),
  ("AMS: am Stichtag (letzter Werktag im Monat) beim AMS als arbeitslos vorgemerkt.",[("m4",11)]),
  ("Langzeitbeschäftigungslos: mindestens zwölf Monate beim AMS gemeldet, Schulungen unterbrechen nicht.",[("m4",13)]),
  ("Passive Arbeitsmarktpolitik: Leistungen zur Existenzsicherung.",[("m4",16)]),
  ("Aktive Arbeitsmarktpolitik: bessere Arbeitsmarktintegration, Matching von Arbeitssuchenden und freien Stellen.",[("m4",16)]),
  ("Beispiele aktiv: Jobsuche, Aus- und Weiterbildung, Beschäftigungsförderung privat und öffentlich, Mobilität, persönliche Probleme.",[("m4",18)])],"mo4")
OPEN(8,"Einheit 5","Wie kann Armut definiert und gemessen werden? Erkläre auch das Haushaltsäquivalenzeinkommen.","Absolut, relativ, Einkommen, Deprivation.",
 [("Absolut: festes Minimum als Armutsgrenze, existenzielle Armut, z. B. weniger als 2 Dollar am Tag.",[("m5",8)]),
  ("Relativ: am gesellschaftlich Üblichen orientiert, armutsgefährdet unter 60 % des Medianeinkommens.",[("m5",8)]),
  ("Einkommensarmut ist die gängigste Definition; Kritik: Bedürfnisse unberücksichtigt, gleiches Einkommen wirkt nicht gleich, relative Armut nie beseitigt.",[("m5",9)]),
  ("Äquivalenzeinkommen: Haushaltseinkommen durch Gewichte geteilt, 1,0 erste erwachsene Person, 0,5 weitere ab 14, 0,3 Kinder unter 14; Grund sind Größenvorteile.",[("m5",10)]),
  ("Deprivation: mangelnde Teilhabe durch Mangel an Ressourcen, unabhängig von monetärer Armut.",[("m5",13)]),
  ("Erhebliche materielle Deprivation: mindestens sieben von zwölf Ausgaben nicht leistbar.",[("m5",14)])],"mo5")
OPEN(9,"Einheit 5","Welche Gruppen sind in Österreich besonders armutsgefährdet, und welche Rolle spielen Sozialleistungen?","Arbeitslose, Alleinerziehende, Kinder, Nicht-Staatsbürger*innen.",
 [("Insgesamt rund 16 % armutsgefährdet; 18,6 % armuts- oder ausgrenzungsgefährdet nach dem EU-Indikator.",[("m5",20),("m5",18)]),
  ("Arbeitslose am stärksten, und das Risiko steigt mit der Dauer der Arbeitslosigkeit.",[("m5",21),("m5",22)]),
  ("Einelternhaushalte und Haushalte mit mindestens 3 Kindern.",[("m5",23)]),
  ("Menschen ohne österreichische Staatsbürgerschaft und Kinder unter 17.",[("m5",20)]),
  ("Teilzeit, besonders unter 12 Stunden, erhöht das Risiko gegenüber Vollzeit.",[("m5",21)]),
  ("Sozialleistungen senken die Armutsgefährdung in allen Gruppen deutlich, beseitigen sie aber nicht.",[("m5",20),("m5",22)])],"mo5")
OPEN(10,"Einheit 6","Was unterscheidet Familienpolitik von anderen Politikbereichen, und welche Leistungen umfasst sie?","Mischfinanzierung, FLAF, Lebensmittelpunkt; Geld und Infrastruktur.",
 [("Mischfinanzierung aus Arbeitgeberbeiträgen, Steuern und Budgetmitteln; zentral ist der FLAF.",[("m6",11),("m7",5)]),
  ("Anspruch über den Lebensmittelpunkt in Österreich, keine vorherige Einzahlung nötig.",[("m7",5)]),
  ("Ca. 70 % monetäre Transfers, 30 % Sachleistungen.",[("m6",11)]),
  ("Geld: Familienbeihilfe, Kinderbetreuungsgeld, Familienbonus Plus.",[("m6",13)]),
  ("Infrastruktur: Schulbuchaktion, Schüler*innenfreifahrt, Kinderbildung und -betreuung, beitragsfreier Pflichtkindergarten.",[("m6",13)]),
  ("Querschnittsmaterie mit Berührungspunkten zu Sozial-, Gesundheits- und vor allem Arbeitsmarktpolitik.",[("m6",15)])],"mo6")
OPEN(11,"Einheit 6","Welche Ziele verfolgt die österreichische Familienpolitik, und wie gut erreicht sie sie?","Von Armutsvermeidung zu Vereinbarkeit; Daten zu Armut, Teilzeit, Väterbeteiligung.",
 [("Ursprünglich: Armutsvermeidung und Existenzsicherung von Familien und Kindern.",[("m6",17)]),
  ("Später: Kinderbetreuung, partnerschaftliche Aufteilung, Wiedereinstieg von Frauen, mehr Zielgruppen, Bildungschancen, Geburtenrate.",[("m6",17)]),
  ("Alleinerziehende und kinderreiche Haushalte bleiben stark armutsgefährdet.",[("m6",18),("m6",19)]),
  ("Für niedrige Einkommen sind Familienleistungen ein großer Teil des Einkommens.",[("m6",20)]),
  ("Mütter arbeiten sehr oft Teilzeit, Väter beziehen in Österreich kaum Kindergeld.",[("m6",22),("m6",23)]),
  ("Gender Pay Gap: bei Jahresgehältern rund 33 %, vor allem durch Teilzeit.",[("m6",24)])],"mo6")
OPEN(12,"Einheit 7","Wie wird Ungleichheit gemessen, und wie ungleich sind Einkommen und Vermögen in Österreich verteilt?","Gini, Umverteilung, Vermögen, Messprobleme.",
 [("Gini-Koeffizient: 0 völlige Gleichverteilung, 1 eine Person besitzt alles.",[("m7",9)]),
  ("Pensionen, Transfers und Abgaben senken den Gini der Markteinkommen von 0,49 auf 0,26, um 47 %.",[("m7",10)]),
  ("Beim Vermögen ist Österreich eines der ungleichsten Länder Europas, beim Einkommen unter dem Durchschnitt.",[("m7",11)]),
  ("Vermögensbezogene Steuern sind in Österreich im OECD-Vergleich sehr niedrig.",[("m7",12)]),
  ("Messprobleme: kaum Daten zu sehr hohen Vermögen, Befragungen erfassen die Spitze nicht, Reichtum nicht definiert, Gini gewichtet die Mitte.",[("m7",13)]),
  ("Überreichtum: Vermögen wird zu wirtschaftlicher und politischer Macht und untergräbt politische Gleichheit.",[("m7",15)])],"mo7")
OPEN(13,"Einheit 7","Was hat die Klimakrise mit Verteilung und Gerechtigkeit zu tun?","Verursachung ungleich, Betroffenheit umgekehrt.",
 [("Die Menschheit verbraucht zu schnell zu viele Ressourcen, die Rohstoffentnahme ist stark gestiegen.",[("m7",17),("m7",18)]),
  ("Verursacht vor allem durch ressourcenintensive Produktion und Konsum in den Industriestaaten.",[("m7",22)]),
  ("11 % der Weltbevölkerung verursachen etwa 50 % des CO2-Ausstoßes, die Hälfte der Menschen nur 11 %.",[("m7",22)]),
  ("Die reichsten 10 % verursachten 46 % des Emissionswachstums, die ärmsten 50 % nur 6 %.",[("m7",20)]),
  ("Umweltgerechtigkeit: Verursacher und Betroffene liegen weit auseinander, global und regional.",[("m7",23)])],"mo7")
OPEN(14,"Einheit 5 und 6","Warum verdeckt die Messung am Haushaltseinkommen die Armut von Frauen? Beziehe Teilzeit und Gender Pay Gap ein.","Person oder Haushalt, Abhängigkeit vom Partner.",
 [("Das Äquivalenzeinkommen nimmt an, dass alle im Haushalt das Einkommen teilen.",[("m5",10)]),
  ("Frauen mit Kind: 33 % laut eigenem Einkommen erwerbsarmutsgefährdet, nur 7 % laut Haushaltseinkommen.",[("m5",24)]),
  ("Viele Frauen wären ohne Partner nicht abgesichert, im konservativen Modell sind sie oft nur mitversichert.",[("m5",24),("m2",25)]),
  ("Mütter arbeiten großteils Teilzeit, Care-Arbeit ist familiär organisiert.",[("m6",22),("m2",24)]),
  ("Der Gender Pay Gap bei Jahresgehältern ist mit rund 33 % viel größer als bei Stundenlöhnen.",[("m6",24)])],"mo5")

# ================================================================ Karten
# Einheit 1
MC("cd-staat",[],"Wie beschreibt die Definition aus dem Podcast den Sozialstaat?","Als gemeinsam gebautes Sicherheitsnetz für ein Leben in Würde",["Als Almosen der Reichen für die Ärmsten der Gesellschaft","Als staatliche Kontrolle über die Arbeitswilligkeit aller","Als Versicherung, die nur Erwerbstätige freiwillig abschließen"],"Der Sozialstaat ist das soziale Sicherheitsnetz, das wir uns gemeinsam gebaut haben. Wenn etwas Schlimmes passiert, stellt er sicher, dass wir gut und in Würde leben können.")
MULTI("cd-wozu",[1],"Welche Aufgaben des Sozialstaats nennt die Folie „Wozu ein Sozialstaat?“",["Abfederung von Marktrisiken","Herstellung von sozialer Gleichheit","Ermöglichung von Inklusion und Teilhabe"],["Steigerung der Exporte durch niedrige Löhne","Schutz vor Konkurrenz aus dem Ausland"],"Genannt werden: Marktrisiken in kapitalistischen Gesellschaften abfedern, Gleichheit herstellen, Gerechtigkeit herstellen sowie Inklusion und Teilhabe aller gesellschaftlichen Gruppen ermöglichen.")
TF("cd-wozu",[1],"Laut Folie federt der Sozialstaat Risiken ab, die in kapitalistischen Gesellschaften durch den Markt entstehen.",True,"Richtig. Die Abfederung von Marktrisiken ist die erste der vier Aufgaben. Gemeint sind etwa Arbeitslosigkeit, Krankheit oder Alter, die der Markt selbst nicht absichert.")
BUCKET("cd-def",[1],"Enges oder weites Verständnis von Sozialpolitik?",["eng","weit"],[("Staatliche Sozialleistungen des Systems sozialer Sicherung",0),("Maßnahmen des Sozialstaats",0),("Gestaltung von Lebensbedingungen",1),("Gestaltung von Partizipationschancen",1),("Gestaltungsspielraum des Sozialstaats",1)],"Eng gefasst geht es um die staatlichen Sozialleistungen, also die Maßnahmen des Sozialstaats. Weit gefasst ist Sozialpolitik eine Interventionsform zur sozialen Absicherung und zur Gestaltung von Lebensbedingungen und Partizipationschancen.")
MC("cd-def",[1],"Was meint Sozialpolitik im weiteren Sinn?","Eine Interventionsform, die Lebensbedingungen und Teilhabe gestaltet",["Nur die Auszahlung von Pensionen und Arbeitslosengeld","Die Kontrolle der Sozialausgaben durch das Parlament","Die private Vorsorge der Haushalte für Notlagen"],"Weiter reichende Definitionen sehen Sozialpolitik als Interventionsform zur sozialen Absicherung sowie zur Gestaltung von Lebensbedingungen und Partizipationschancen. Das enge Verständnis meint nur die staatlichen Sozialleistungen.")
MULTI("cd-sa",[2],"In welchen Rollen arbeiten Fachkräfte der Sozialen Arbeit laut Folie?",["Als Frontline-Worker im behördlichen Auftrag","In öffentlich geförderten Sozialeinrichtungen","Bei zivilgesellschaftlichen Organisationen"],["Als Gesetzgeber*innen im Parlament","Als Prüfer*innen des Rechnungshofs"],"Fachkräfte übernehmen meist als Frontline-Worker staatliche Aufgaben im behördlichen Auftrag, arbeiten in Sozialeinrichtungen, die mit öffentlichen Mitteln gefördert sind, oder sind bei zivilgesellschaftlichen Organisationen beschäftigt.")
MC("cd-sa",[2],"Was bedeutet es, dass Sozialarbeiter*innen „Frontline-Worker“ sind?","Sie setzen staatliche Aufgaben im direkten Kontakt mit Menschen um",["Sie entwerfen die Gesetze, die später für alle gelten","Sie arbeiten nur in Krisengebieten im Ausland","Sie verteilen Spenden ohne jeden staatlichen Auftrag"],"Frontline-Worker übernehmen staatliche Aufgaben im behördlichen Auftrag, also dort, wo der Sozialstaat auf die Menschen trifft. Deshalb hängt ihre Arbeit direkt von Sozialpolitik ab.")
MATCH("cd-floete",[3],"Welches Gerechtigkeitskonzept steckt hinter dem Argument?",[["Bert: Ich bin so arm, dass ich mir keine Flöte leisten kann","Bedarf"],["Carla: Ich habe die Flöte wochenlang gebaut","Leistung und Besitz"],["Anna: Ich kann als einzige darauf spielen","Größter Nutzen"]],"Bert argumentiert mit seinem Bedarf, Carla mit ihrer Arbeit und dem Besitz am Ergebnis, Anna mit dem Nutzen, den die Flöte nur bei ihr stiftet. Das Beispiel zeigt, dass alle drei gut begründete Ansprüche haben.")
TF("cd-floete",[3],"Das Flöten-Beispiel zeigt, dass es eine eindeutig richtige Lösung gibt, wenn man genau genug nachdenkt.",False,"Falsch. Alle drei Kinder können ihren Anspruch gut begründen. Welche Lösung man für gerecht hält, hängt vom Gerechtigkeitskonzept ab, und politische Philosophien bauen auf unterschiedlichen Konzepten auf.")

# Einheit 2
MATCH("cd-gerecht",[3],"Welche politische Philosophie baut auf welchem Gerechtigkeitskonzept auf?",[["Sozialismus","Bedarfsgerechtigkeit"],["Liberalismus","Leistungsgerechtigkeit"],["Konservativismus","Besitzstandsgerechtigkeit"]],"So ordnet es die Folie zu. Verschiedene Annahmen, Kriterien und Begründungen führen zu unterschiedlichen Prinzipien und Geltungsansprüchen.")
MC("cd-gerecht",[3],"Auf welchem Gerechtigkeitskonzept baut der Liberalismus laut Folie auf?","Leistungsgerechtigkeit",["Bedarfsgerechtigkeit","Besitzstandsgerechtigkeit","Generationengerechtigkeit"],"Der Liberalismus baut auf Leistungsgerechtigkeit, der Sozialismus auf Bedarfsgerechtigkeit, der Konservativismus auf Besitzstandsgerechtigkeit.")
MC("cd-gerecht",[3],"Auf welchem Gerechtigkeitskonzept baut der Konservativismus laut Folie auf?","Besitzstandsgerechtigkeit",["Leistungsgerechtigkeit","Bedarfsgerechtigkeit","Startchancengerechtigkeit"],"Der Konservativismus verbindet sich mit Besitzstandsgerechtigkeit: Was man hat, soll man behalten. Das passt zum Ziel des Statuserhalts im konservativen Wohlfahrtsstaat.")
MC("cd-bedarf",[3],"Worauf beruht Bedarfsgerechtigkeit?","Auf der Erkenntnis, dass Menschen ungleiche Bedarfe haben",["Auf der Annahme, dass alle Menschen gleich viel brauchen","Auf dem Markterfolg, den jemand erzielt hat","Auf dem Besitz, den jemand rechtmäßig erworben hat"],"Bedarfsgerechtigkeit geht von ungleichen Bedarfen aus, je nach Lebenssituation, Ausgangslage oder Gesundheitszustand. Ziel ist ein sozio-kulturelles Existenzminimum und die Vermeidung von Armut.")
TF("cd-bedarf",[3],"In der Praxis stehen bei der Bedarfsgerechtigkeit meist Familien und Haushalte im Zentrum, nicht einzelne Personen.",True,"Richtig. Das steht ausdrücklich auf der Folie. Darum misst man Armut auch über das Haushaltseinkommen, was eigene Probleme schafft, wie Einheit 5 zeigt.")
MC("cd-bedarf",[3],"Welches Ziel verfolgt Bedarfsgerechtigkeit?","Ein sozio-kulturelles Existenzminimum sichern und Armut vermeiden",["Hohe Leistungen für alle, die viel eingezahlt haben","Den erreichten Lebensstandard im Alter erhalten","Gleiche Chancen beim Start ins Berufsleben schaffen"],"Bedarfsgerechtigkeit bezieht sich auf die minimale oder angemessene Deckung von Grundbedürfnissen. Daraus folgt die Absicherung eines sozio-kulturellen Existenzminimums und die Vermeidung von Armut.")
MULTI("cd-leistung",[3],"Welche Probleme der Leistungsgerechtigkeit nennt die Folie?",["Was Leistung ist, hängt von Anerkennung und Kontext ab","Viele Leistungen werden nicht über den Markt erbracht","Der Zusammenhang von Leistung und Erbschaft ist umstritten"],["Leistung lässt sich objektiv in Stunden messen","Markterfolg spielt heute keine Rolle mehr"],"Was als Leistung gilt, ist eine Frage der gesellschaftlichen Anerkennung. Der gängige Maßstab ist der Markterfolg, dabei fallen unentgeltliche Leistungen in Familie und Versorgung heraus. Bei Erbschaften fragt sich, welchen Stellenwert individuelle Leistung hat.")
MC("cd-leistung",[3],"Was ist laut Folie derzeit der gängige Maßstab für Leistung?","Der Markterfolg, also das verdiente Geld",["Die Zahl der geleisteten Arbeitsstunden","Der Nutzen einer Tätigkeit für die Gesellschaft","Die Dauer der Ausbildung vor dem Berufsstart"],"Derzeit gilt der Markterfolg als Maßstab. Das ist umstritten, weil viele Leistungen wie Versorgung in der Familie unentgeltlich erbracht werden und dann gar nicht als Leistung zählen.")
TF("cd-leistung",[3],"Pflege von Angehörigen zählt im gängigen Maßstab der Leistungsgerechtigkeit voll als Leistung.",False,"Falsch. Der gängige Maßstab ist der Markterfolg. Unentgeltliche Leistungen in der Familie und Versorgungstätigkeiten werden nicht über den Markt erbracht und fallen dadurch heraus.")
MC("cd-besitz",[3],"Was ist der Kern der Besitzstandsgerechtigkeit?","Ungleiches Vermögen ist gerecht, wenn es gerecht erworben wurde",["Vermögen soll nach dem Bedarf neu verteilt werden","Jede*r soll gleich viel Vermögen besitzen dürfen","Vermögen soll an die Leistung im Beruf gebunden sein"],"Nach der Anspruchstheorie ist ungleiches Vermögen gerecht verteilt, weil es gerecht erworben wurde. Die Folie fragt kritisch, wie man Vermögen in einer Feudal- oder Lohngesellschaft erwirbt.")
TF("cd-besitz",[3],"Die Folie zur Besitzstandsgerechtigkeit fragt kritisch, wie man Vermögen in einer Feudalgesellschaft und in einer kapitalistischen Lohngesellschaft erwirbt.",True,"Richtig. Mit diesen Fragen zeigt die Folie, dass „gerecht erworben“ nicht selbstverständlich ist: Wer in einer Feudalgesellschaft geboren wurde, hatte andere Chancen als andere.")
MULTI("cd-start",[3],"Was kann Ungleichheit der Startchancen vor dem Berufsleben bedeuten?",["Unterschiedliche Möglichkeiten der Eltern","Unterschiedliche Bildungs- und Ausbildungswege","Schenkungen und Erbschaften"],["Unterschiedliche Pensionshöhen im Alter","Unterschiedliche Steuersätze für Unternehmen"],"Die Folie nennt die Möglichkeiten der Eltern zur Sozialisation und Positionierung ihrer Kinder, unterschiedliche Bildungs- und Ausbildungswege sowie Schenkungen und Vererbungen des ungleich verteilten Vermögens.")
MC("cd-start",[3],"Was meint Startchancengerechtigkeit?","Gleiche Chancen für eine selbstbestimmte Lebensführung",["Gleiche Einkommen für alle Erwerbstätigen","Gleiche Pensionen für alle Generationen","Gleiche Steuern für alle Vermögen"],"Startchancengerechtigkeit fragt nach der Gleichheit der Chancen. Der Start kann sich auf den Beginn des Lebens, den Start ins Bildungssystem oder den beruflichen Start beziehen.")
MATCH("cd-weitere",[3],"Welches Gerechtigkeitskonzept passt?",[["Transfers zwischen Generationen","Generationengerechtigkeit"],["Verursachung und Betroffenheit von Umweltschäden","Umweltgerechtigkeit"],["Gleiche Chancen beim Bildungs- und Berufsstart","Startchancengerechtigkeit"]],"Das sind die weiteren Konzepte neben Bedarf, Leistung und Besitzstand. Umweltgerechtigkeit kommt in Einheit 7 bei der Klimakrise wieder.")
ORD("cd-entw",[4],"Bring die Entwicklung moderner Sozialstaaten in die richtige Reihenfolge.",["Erste kollektive Organisation sozialer Risiken","Institutionalisierung und Ausweitung der Sicherungssysteme","Deregulierung und Flexibilisierung"],"Im 19. Jahrhundert entstehen mit der Industrialisierung Kranken-, Unfall- und Rentenversicherung, im 20. Jahrhundert werden die Systeme institutionalisiert und etwa um die Arbeitslosenversicherung erweitert, im 20./21. Jahrhundert folgen Deregulierung und Flexibilisierung.")
MC("cd-entw",[4],"Was kennzeichnet laut Folie die Entwicklung im 20./21. Jahrhundert?","Deregulierung und Flexibilisierung",["Erste Kranken- und Unfallversicherungen","Einführung der Arbeitslosenversicherung","Industrialisierung und Landflucht"],"Die jüngste Phase bringt Deregulierung und Flexibilisierung. Die ersten Versicherungen gehören ins 19. Jahrhundert, die Ausweitung um die Arbeitslosenversicherung ins 20. Jahrhundert.")
MC("cd-entw",[4],"Womit begann die kollektive Organisation sozialer Risiken im 19. Jahrhundert?","Mit Kranken-, Unfall- und Rentenversicherung",["Mit der Arbeitslosenversicherung","Mit einer allgemeinen Grundsicherung","Mit dem Ausbau von Kindergärten"],"Mit der Industrialisierung entstanden erste Formen der kollektiven Organisation sozialer Risiken: Kranken-, Unfall- und Rentenversicherung. Die Arbeitslosenversicherung kam erst mit der Ausweitung im 20. Jahrhundert.")
MULTI("cd-warum",[4],"Warum hat die Politik laut Folie ein Interesse an sozialer Absicherung?",["Stabilisierung und Legitimation von Herrschaft","Ergebnis sozialer Kämpfe","Wettbewerbsvorteil in der Demokratie"],["Senkung der Staatsausgaben","Schwächung der Gewerkschaften"],"Die Folie nennt Stabilisierung und Legitimation von Herrschaft, das Ergebnis sozialer Kämpfe, eine Notwendigkeit im Kapitalismus und einen Wettbewerbsvorteil in der Demokratie. Die Liste ist offen.")
MC("cd-modelle",[5],"Was kennzeichnet das Beveridge-Modell?","Steuerfinanziert, mit allgemeinen Ansprüchen",["Beitragsfinanziert, mit Ansprüchen für Versicherte","Privat finanziert, mit freiwilligen Ansprüchen","Kirchlich finanziert, mit Ansprüchen für Mitglieder"],"Das Beveridge-Modell ist steuerfinanziert und kennt allgemeine Ansprüche. Das Bismarck-Modell ist beitragsfinanziert, Ansprüche haben die Versicherten. Österreich folgt dem Bismarck-Modell.")
BUCKET("cd-modelle",[5],"Beveridge- oder Bismarck-Modell?",["Beveridge","Bismarck"],[("Steuerfinanziert",0),("Allgemeine Ansprüche",0),("Beitragsfinanziert",1),("Ansprüche für Versicherte",1),("Österreich",1)],"Beveridge: Steuern und allgemeine Ansprüche. Bismarck: Beiträge und Ansprüche für Versicherte. Österreich wird in der Wiederholung als Bismarck-Modell eingeordnet.",[("m2",15),("m4",5)])
MULTI("cd-modelle",[5],"Zwischen wem wird soziale Absicherung laut Folie aufgeteilt?",["Staat","Markt","Familie"],["Europäische Zentralbank","Internationale Gerichte"],"Soziale Absicherung wird aufgeteilt zwischen Staat, Markt und Familie, dazu kommt die Zivilgesellschaft. Wie diese Aufteilung aussieht, variiert je nach historischen Machtverhältnissen.")
MATCH("cd-dimension",[5],"Welche Frage stellt welche Dimension?",[["Dekommodifizierung","Wie unabhängig ist die Existenz vom Verkauf der Arbeitskraft?"],["Stratifizierung","Wie beeinflusst Sozialpolitik die Ungleichheit?"],["Familiarisierung","Wie weit ist Sicherung vom Familienverband entkoppelt?"]],"Die ersten zwei Dimensionen stammen aus der ursprünglichen Typologie von 1990. Familiarisierung wurde nach Kritik ergänzt.")
MC("cd-dimension",[5],"Was misst Dekommodifizierung?","Wie unabhängig Existenz und Teilhabe vom Verkauf der Arbeitskraft sind",["Wie stark die Familie für die Pflege zuständig ist","Wie viele Waren ein Staat exportiert","Wie hoch die Steuern auf Vermögen sind"],"Kommodifizierung heißt, die Arbeitskraft wird zur Ware. Hohe Dekommodifizierung heißt, man kann auch ohne Erwerbsarbeit gut leben, etwa in sozialdemokratischen Wohlfahrtsstaaten.")
TF("cd-dimension",[5],"Die Dimension der (De)Familiarisierung war von Anfang an Teil der Typologie der Wohlfahrtsregime.",False,"Falsch. Sie wurde erst nach Kritik ergänzt. Sie fragt, inwieweit soziale Sicherung vom Familienverband entkoppelt ist.")
TF("cd-dimension",[5],"Die Typologie zeigte erstmals, dass es nicht nur mehr oder weniger Staat gibt, sondern sehr unterschiedliche Varianten.",True,"Richtig. Das ist laut Folie der zentrale Beitrag der Typologie von 1990. Unterschieden wird nach Dekommodifizierung und Stratifizierung, später auch Familiarisierung.")
BUCKET("cd-konserv",[5],"Welcher Typ von Wohlfahrtsstaat?",["liberal","sozialdemokratisch","konservativ"],[("Geringe, steuerfinanzierte Grundsicherung",0),("Private Zusatzversicherungen",0),("Umfassende Solidarität",1),("Umfassende, steuerfinanzierte Sozialleistungen",1),("Statusgebundene, beitragsfinanzierte Leistungen",2),("Zentrale Rolle für die Familie",2)],"Liberal: wenig Staat, viel Markt. Sozialdemokratisch: umfassende steuerfinanzierte Leistungen und Solidarität. Konservativ: Beiträge, Status, Familie.",[("m2",20),("m2",22),("m2",24)])
MATCH("cd-konserv",[5],"Welche Länder nennt die Folie als Beispiel?",[["Liberal","USA, Großbritannien"],["Sozialdemokratisch","Schweden, Dänemark"],["Konservativ","Österreich, Deutschland"]],"Die Länderbeispiele helfen, die Typen einzuordnen. Österreich ist konservativ, ausgerichtet auf Statuserhalt.",[("m2",20),("m2",22),("m2",24)])
MC("cd-liberal",[5],"Was ist im liberalen Wohlfahrtsstaat die Grundvoraussetzung für Sozialleistungen?","Arbeit und Arbeitswilligkeit",["Der Lebensmittelpunkt im Land","Die Zugehörigkeit zu einer Berufsgruppe","Die Mitgliedschaft in einer Kirche"],"Der Grad an Dekommodifizierung ist gering: Arbeit und Arbeitswilligkeit sind die Grundvoraussetzung für Sozialleistungen. Bestehende Ungleichheit wird so verfestigt.")
TF("cd-liberal",[5],"Liberale Wohlfahrtsstaaten verfestigen bestehende soziale Ungleichheit.",True,"Richtig. Mit geringer Grundsicherung und privaten Zusatzversicherungen bleibt, wer viel hat, gut abgesichert, wer wenig hat, nur knapp. So steht es auf der Folie.")
MC("cd-sozdem",[5],"Welcher Grad an Dekommodifizierung kennzeichnet sozialdemokratische Wohlfahrtsstaaten?","Ein hoher Grad",["Ein geringer Grad","Ein mittlerer Grad","Kein bestimmter Grad"],"Sozialdemokratische Wohlfahrtsstaaten haben umfassende, steuerfinanzierte Sozialleistungen und einen hohen Grad an Dekommodifizierung. Liberale haben einen geringen, konservative einen mittleren.")
MC("cd-konserv",[5],"Welches Ziel verfolgt der konservative Wohlfahrtsstaat vorwiegend?","Den Statuserhalt",["Die Gleichheit aller","Die Senkung der Steuern","Die Stärkung des Marktes"],"Konservative Wohlfahrtsstaaten sind vorwiegend auf Statuserhalt gerichtet: Wer viel verdient hat, bekommt auch bei Arbeitslosigkeit oder im Alter mehr.")
MULTI("cd-konserv",[5],"Was zeigt laut Folie die zentrale Rolle der Familie im konservativen Wohlfahrtsstaat?",["Wenig Anreize für Erwerbsarbeit von Frauen","Care-Arbeit weitestgehend familiär organisiert"],["Umfassende staatliche Kinderbetreuung von Geburt an","Hoher Väteranteil beim Kindergeld"],"Die Folie nennt die Familienpolitik als Beispiel: wenig Anreize für Erwerbsarbeit von Frauen, Care-Arbeit weitestgehend familiär organisiert. Einheit 6 zeigt das mit Daten.")
TF("cd-konserv",[5],"Im konservativen Wohlfahrtsstaat gibt es unterschiedliche Versicherungssysteme für unterschiedliche Berufsgruppen.",True,"Richtig. Die Leistungen sind statusgebunden und beitragsfinanziert, mit getrennten Systemen nach Berufsgruppen.")
MULTI("cd-at",[5],"Was kennzeichnet den österreichischen Wohlfahrtsstaat laut Folien?",["Ausgelegt auf Statuserhalt","Bismarck-Modell","Ansprüche über Erwerbsarbeit oder Mitversicherung"],["Hoher Grad an Dekommodifizierung","Allgemeine steuerfinanzierte Grundsicherung für alle"],"Österreich ist ein konservativer Wohlfahrtsstaat nach dem Bismarck-Modell, mit mittlerem Grad an Dekommodifizierung und dem Ziel Statuserhalt. Ansprüche entstehen durch Erwerbsarbeit oder als Mitversicherte.",[("m2",25),("m4",5)])
MC("cd-at",[5],"Wer ist laut Folie die Basis des österreichischen Wohlfahrtsstaats?","Der männliche Alleinverdiener in lebenslanger Vollzeit",["Die alleinerziehende Mutter mit Teilzeitstelle","Die selbständige Unternehmerin mit eigener Firma","Der Student mit geringfügiger Beschäftigung"],"Basis ist der (männliche) Alleinverdiener mit lebenslangem Vollzeitarbeitsverhältnis, dem Normalarbeitsverhältnis. Wer davon abweicht, ist oft nur über andere mitversichert.")

# Einheit 3
TF("cd-ausgaben",[6],"2025 betrugen die Sozialausgaben in Österreich 33,3 % des BIP.",True,"Richtig. Das ist die Sozialquote. In absoluten Zahlen waren es 171 762 Mio. Euro.",[("m3",17)])
MC("cd-ausgaben",[6],"Was ist die Sozialquote?","Der Anteil der Sozialausgaben am BIP",["Der Anteil der Armutsgefährdeten an der Bevölkerung","Der Anteil der Beiträge an den Staatseinnahmen","Der Anteil der Arbeitslosen an den Erwerbstätigen"],"Die Sozialquote setzt die Sozialausgaben ins Verhältnis zur Wirtschaftsleistung. 2025 lag sie bei 33,3 %.",[("m3",13),("m3",17)])
MC("cd-ausgaben",[6],"Wann erreichte die Sozialquote laut Grafik ihre Spitze?","In der Pandemie 2020",["In der Ölkrise der 1970er","Beim EU-Beitritt 1995","Im Jahr 2005"],"Die Sozialquote sprang 2020 in der Pandemie auf ihre Spitze. Auch die Wirtschaftskrise ab 2009 brachte einen Sprung.",[("m3",13)])
MC("cd-bereiche",[6],"Welcher Bereich ist der größte Teil der österreichischen Sozialausgaben?","Alter",["Gesundheit","Familie und Kinder","Arbeitslosigkeit"],"Alter ist mit ca. 46 % 2025 der größte Bereich, vor Gesundheit mit ca. 27 %.",[("m3",19),("m3",20)])
ORD("cd-bereiche",[6],"Ordne die Bereiche nach ihrem Anteil an den Sozialausgaben 2025, vom größten zum kleinsten.",["Alter","Gesundheit","Familie","Arbeitslosigkeit","Wohnen und soziale Ausgrenzung"],"Alter ca. 46 %, Gesundheit ca. 27 %, Familie rund 9 %, Arbeitslosigkeit ca. 4,9 %, Wohnen und soziale Ausgrenzung 2,2 %.",[("m3",19),("m3",20),("m3",22),("m3",23),("m3",24)])
TF("cd-bereiche",[6],"Der Anteil der Familie an den Sozialausgaben ist seit 1990 gestiegen.",False,"Falsch. Er sank von 10,4 % 1990 auf rund 9 % 2025. Gestiegen ist vor allem der Anteil für Alter, von 39 % auf ca. 46 %.",[("m3",22),("m3",19)])
MC("cd-finanz",[6],"Was war 2024 der größte Finanzierungsblock des österreichischen Sozialstaats?","Allgemeine Steuermittel",["Arbeitgeber-Sozialbeiträge","Beiträge der geschützten Personen","Transfers aus anderen Bereichen"],"Allgemeine Steuermittel lagen bei 64 777 Mio. Euro, vor den Arbeitgeber-Sozialbeiträgen mit 53 127 und den Beiträgen der Versicherten mit 40 128.")
ORD("cd-finanz",[6],"Ordne die Finanzierungsquellen 2024 vom größten zum kleinsten Betrag.",["Allgemeine Steuermittel","Arbeitgeber-Sozialbeiträge","Sozialbeiträge der geschützten Personen","Transfers","Sonstige Einnahmen"],"64 777, 53 127, 40 128, 23 296 und 2 259 Mio. Euro. Zusammen tragen Arbeitgeber und Versicherte mehr als die Steuermittel, einzeln liegen die Steuermittel vorn.")
TF("cd-finanz",[6],"Der österreichische Sozialstaat wird fast ausschließlich über Beiträge finanziert.",False,"Falsch. Allgemeine Steuermittel sind 2024 der größte einzelne Block. Beiträge von Arbeitgebern und Versicherten sind aber zusammen ebenfalls sehr wichtig.")
MULTI("cd-alter",[6],"Was gehört laut Folie zum Bereich Alter?",["Alterspensionen","Andere Pensionen für Personen über 60","Pflegegeld für Personen über 60"],["Familienbeihilfe für Enkelkinder","Kinderbetreuungsgeld"],"Zum Bereich Alter zählen Pensionen, also Alterspensionen und andere Pensionen für Personen über 60, und das Pflegegeld für Personen über 60.")
MC("cd-alter",[6],"Wie wird der Bereich Alter finanziert?","Beiträge etwa je zur Hälfte von beiden Seiten plus Steuermittel",["Nur aus allgemeinen Steuermitteln ohne jede Beitragsleistung","Nur aus Beiträgen der Arbeitgeber*innen ohne Steuermittel","Aus privaten Versicherungen der Pensionist*innen selbst"],"Der Bereich ist beitragsfinanziert, zu ungefähr gleichen Anteilen von Arbeitnehmer*innen und Arbeitgeber*innen, plus zusätzliche allgemeine Steuermittel. Anspruch entsteht durch Versicherung oder Mitversicherung.")
MC("cd-gesund",[6],"Wer zahlt laut Folie im Bereich Gesundheit den größeren Anteil an Beiträgen?","Die Arbeitnehmer*innen",["Die Arbeitgeber*innen","Bund und Länder je zur Hälfte","Die privaten Krankenversicherungen"],"Gesundheit ist überwiegend beitragsfinanziert, wobei Arbeitnehmer*innenbeiträge einen größeren Anteil haben als Arbeitgeber*innenbeiträge. Dazu kommen Transfers aus anderen Bereichen.")
MULTI("cd-gesund",[6],"Für welche Gruppen gibt es laut Folie Lücken in der Krankenversicherung?",["Ältere Studierende","Unregistrierte Migrant*innen","Schwer psychisch Erkrankte"],["Beamt*innen im Ruhestand","Kinder von Versicherten"],"Laut Hauptverband sind 99,9 % versichert, es gibt aber kleine Lücken, insbesondere bei älteren Studierenden, unregistrierten Migrant*innen, Arbeitslosen und schwer psychisch Erkrankten. Laut Befragungen könnten ca. 2 % nicht versichert sein.")
TF("cd-gesund",[6],"Laut Befragungsdaten könnten ca. 2 % der Bevölkerung nicht krankenversichert sein, obwohl die Verwaltungsdaten 99,9 % Versicherte zeigen.",True,"Richtig. Die beiden Datenquellen kommen zu unterschiedlichen Ergebnissen. Nur 0,3 % geben in EU-SILC an, sich benötigte Gesundheitsleistungen nicht leisten zu können.")
MC("cd-fam3",[6],"Wie ist der Bereich Familie überwiegend finanziert?","Durch allgemeine Steuermittel",["Durch Beiträge der Eltern","Durch Beiträge der Kinder","Durch private Stiftungen"],"Laut Folie ist der Bereich Familie überwiegend durch allgemeine Steuermittel finanziert, die Mehrheit der Leistungen ist universell. Einheit 6 zeigt genauer, dass der FLAF vor allem aus Dienstgeberbeiträgen gespeist wird.",[("m3",22)])
TF("cd-fam3",[6],"Österreich hat im EU-Vergleich einen hohen Anteil an Sachleistungen für Familien.",False,"Falsch. Der Anteil an Sachleistungen wie Kinderbetreuungseinrichtungen ist EU-weit vergleichsweise niedrig. Die meisten Familienleistungen sind Geld.")
MC("cd-al3",[6],"Wie entsteht der Leistungsanspruch im Bereich Arbeitslosigkeit?","Durch Versicherung in einem Erwerbsarbeitsverhältnis",["Durch den Lebensmittelpunkt in Österreich","Durch eine Bedarfsprüfung auf Haushaltsebene","Durch die Mitgliedschaft in einer Gewerkschaft"],"Arbeitslosengeld und Notstandshilfe setzen eine Versicherung in einem Erwerbsarbeitsverhältnis voraus. Finanziert wird überwiegend durch Beiträge, zu ca. gleichen Teilen von Arbeitnehmer*innen und Arbeitgeber*innen.")
TF("cd-al3",[6],"In den Pandemiejahren stieg der Anteil der Arbeitslosigkeit an den Sozialausgaben auf bis zu 10 %.",True,"Richtig. Normalerweise liegt er bei rund 5 %, 2025 bei ca. 4,9 %. Die Pandemie brachte einen Peak.")
MC("cd-wohnen",[6],"Was ist die wichtigste Leistung im Bereich Wohnen und soziale Ausgrenzung?","Sozialhilfe bzw. Bedarfsorientierte Mindestsicherung",["Familienbeihilfe für alle Kinder","Arbeitslosengeld aus der Versicherung","Pflegegeld für Personen über 60"],"Die Sozialhilfe bzw. Mindestsicherung ist das letzte soziale Netz. Sie unterliegt einer Bedarfsprüfung auf Haushaltsebene und ist steuerfinanziert.")
MULTI("cd-wohnen",[6],"Was gilt laut Folie für die Sozialhilfe bzw. Mindestsicherung?",["Letztes soziales Netz","Bedarfsprüfung auf Haushaltsebene","Steuerfinanziert"],["Anspruch nur nach Beitragszahlung","Größter Bereich der Sozialausgaben"],"Sie ist das letzte soziale Netz, mit Bedarfsprüfung auf Haushaltsebene, steuerfinanziert. Der ganze Bereich macht nur 2,2 % der Sozialausgaben aus.")
BUCKET("cd-wohnen",[6],"Wie entsteht der Anspruch?",["Versicherung","Lebensmittelpunkt","Bedarfsprüfung"],[("Arbeitslosengeld",0),("Alterspension",0),("Familienbeihilfe",1),("Sozialhilfe",2)],"Arbeitslosengeld und Pension setzen eine (Mit-)Versicherung voraus. Familienleistungen hängen am Lebensmittelpunkt in Österreich. Die Sozialhilfe prüft den Bedarf des Haushalts.",[("m3",23),("m3",19),("m7",5),("m3",24)])

# Einheit 4
MC("cd-aldef",[7],"Wer ist nach der EU-Definition arbeitslos?","Wer nicht erwerbstätig ist, aktiv sucht und bald verfügbar wäre",["Wer am Monatsende beim AMS als arbeitslos vorgemerkt ist","Wer seit mindestens zwölf Monaten beim AMS gemeldet ist","Wer weniger als 12 Stunden pro Woche erwerbstätig ist"],"Nach der EU-Definition ist arbeitslos, wer in der abgefragten Woche nicht erwerbstätig war, aktiv einen Arbeitsplatz sucht und innerhalb von zwei Wochen verfügbar wäre. Die AMS-Definition stellt auf die Vormerkung ab.")
BUCKET("cd-aldef",[7],"EU- oder AMS-Definition von Arbeitslosigkeit?",["EU","AMS"],[("Abgefragte Woche",0),("Aktive Arbeitssuche",0),("Binnen zwei Wochen verfügbar",0),("Stichtag am letzten Werktag im Monat",1),("Beim AMS als arbeitslos vorgemerkt",1)],"Die EU fragt nach dem Verhalten in einer bestimmten Woche, das AMS zählt, wer an einem Stichtag bei einer regionalen Geschäftsstelle vorgemerkt ist.")
TF("cd-aldef",[7],"Nach der AMS-Definition zählt, wer zum Stichtag am letzten Werktag im Monat beim AMS als arbeitslos vorgemerkt war.",True,"Richtig. Hier zählt die Registrierung bei den regionalen Geschäftsstellen, nicht eine Befragung.")
MC("cd-alzahl",[7],"Wie hoch war die Arbeitslosenquote im September 2026?","7,1 %",["3,2 %","12,4 %","15,9 %"],"Im September 2026 gab es 306.624 Arbeitslose und 74.535 Schulungsteilnehmer*innen, die Arbeitslosenquote lag bei 7,1 %.")
TF("cd-alzahl",[7],"Schulungsteilnehmer*innen werden in der Zahl der Arbeitslosen mitgezählt.",False,"Falsch. Sie werden getrennt ausgewiesen: Im September 2026 gab es 306.624 Arbeitslose und zusätzlich 74.535 Schulungsteilnehmer*innen.")
MC("cd-lzbl",[7],"Wer gilt als langzeitbeschäftigungslos?","Wer mindestens zwölf Monate beim AMS gemeldet war",["Wer mindestens sechs Monate ohne Schulung arbeitslos war","Wer seit Schulabschluss nie gearbeitet hat","Wer älter als 50 Jahre und arbeitslos ist"],"Langzeitbeschäftigungslos sind Personen, die zumindest zwölf Monate beim AMS gemeldet waren. Schulungen und Lehrstellensuche zählen dabei wie Arbeitslosigkeit.")
TF("cd-lzbl",[7],"Bei der Langzeitbeschäftigungslosigkeit unterbricht eine Schulung die Dauer, bei der Langzeitarbeitslosigkeit nicht.",False,"Falsch, es ist umgekehrt. Bei der Langzeitbeschäftigungslosigkeit werden Schulungszeiten und Lehrstellensuche gleich wie Arbeitslosigkeit behandelt, sie unterbrechen also nicht.")
BUCKET("cd-amp",[7],"Aktive oder passive Arbeitsmarktpolitik?",["aktiv","passiv"],[("Bewerbungstraining",0),("Eingliederungsbeihilfe",0),("Sozialökonomische Betriebe",0),("Leistungen zur Existenzsicherung",1),("Arbeitslosengeld",1)],"Passive Arbeitsmarktpolitik sichert die Existenz, etwa mit dem Arbeitslosengeld. Aktive Arbeitsmarktpolitik verbessert die Integration in den Arbeitsmarkt.",[("m4",16),("m4",18),("m3",23)])
MC("cd-amp",[7],"Was ist das Ziel aktiver Arbeitsmarktpolitik?","Bessere Arbeitsmarktintegration durch Matching",["Existenzsicherung während der Arbeitslosigkeit","Senkung der Beiträge zur Arbeitslosenversicherung","Kontrolle von Unternehmen bei Kündigungen"],"Aktive Arbeitsmarktpolitik soll die Arbeitsmarktintegration verbessern, durch Matching von Arbeitssuchenden und freien Stellen. Existenzsicherung ist passive Arbeitsmarktpolitik.")
MC("cd-amp",[7],"Was zeigt die Grafik zu den Ausgaben für Arbeitsmarktpolitik?","Aktive Ausgaben steigen langfristig und holen die passiven ein",["Passive Ausgaben sind seit 1990 durchgehend gesunken","Aktive Ausgaben gibt es erst seit der Pandemie","Gesamtausgaben blieben seit 1990 immer gleich hoch"],"Die passiven Ausgaben lagen lange über den aktiven, die aktiven stiegen aber langfristig. In den letzten Jahren liegen beide etwa gleich hoch. 2020 sprangen die Gesamtausgaben an.",[("m4",17)])
MULTI("cd-aktiv",[7],"Was zählt laut Folie zur aktiven Arbeitsmarktpolitik?",["Förderung von Aus- und Weiterbildung","Beschäftigungsförderung im öffentlichen Sektor","Hilfe bei der Suche nach Kinderbetreuung"],["Auszahlung der Notstandshilfe","Kürzung von Pensionen"],"Zur aktiven Arbeitsmarktpolitik gehören Unterstützung bei der Arbeitssuche, Aus- und Weiterbildung, Beschäftigungsförderung privat und öffentlich, Mobilitätsförderung und Hilfe bei persönlichen Problemen. Die Notstandshilfe ist passiv.")
MATCH("cd-aktiv",[7],"Welches Beispiel nennt die Folie für den Bereich?",[["Beschäftigungsförderung privater Sektor","Eingliederungsbeihilfe"],["Beschäftigungsförderung öffentlicher Sektor","Sozialökonomische Betriebe"],["Förderung der Mobilität","Hilfe bei der Kinderbetreuung"],["Persönliche Probleme","Sucht, Schulden, Wohnungslosigkeit"]],"Die Beispiele stehen in Klammern auf der Folie. Gerade der letzte Bereich zeigt, wie eng Arbeitsmarktpolitik und Soziale Arbeit zusammenhängen.")
TF("cd-aktiv",[7],"Zur aktiven Arbeitsmarktpolitik gehört auch Unterstützung bei persönlichen Problemen wie Sucht, Schulden oder Wohnungslosigkeit.",True,"Richtig. Das ist einer der sechs Bereiche auf der Folie. Persönliche Probleme können eine Arbeitsaufnahme verhindern, deshalb setzt die Arbeitsmarktpolitik auch hier an.")
MC("cd-arbeit",[7],"Warum hat Erwerbsarbeit im österreichischen Sozialstaat so großes Gewicht?","Viele Ansprüche entstehen erst durch Versicherung über Erwerbsarbeit",["Weil alle Leistungen nur an Erwerbstätige ausgezahlt werden","Weil Erwerbsarbeit die einzige Steuerquelle des Staates ist","Weil Familienleistungen an die Arbeitszeit gebunden sind"],"Im konservativen Wohlfahrtsstaat entstehen Ansprüche durch Erwerbsarbeit oder Mitversicherung, etwa auf Arbeitslosengeld. Familienleistungen dagegen hängen am Lebensmittelpunkt.",[("m2",25),("m3",23)])

# Einheit 5
MC("cd-absrel",[8],"Was ist ein Beispiel für eine relative Armutsdefinition?","Weniger als 60 % des Medianeinkommens im Land",["Weniger als 2 Dollar pro Tag zum Leben","Kein Dach über dem Kopf in der Nacht","Keine tägliche warme Mahlzeit"],"Relative Definitionen orientieren sich am gesellschaftlich Üblichen, etwa an 60 % des Medianeinkommens. Die 2 Dollar pro Tag sind ein Beispiel für eine absolute Definition.")
BUCKET("cd-absrel",[8],"Absolute oder relative Armutsdefinition?",["absolut","relativ"],[("Festes Minimum als Armutsgrenze",0),("Existenzielle Armut",0),("Weniger als 2 Dollar pro Tag",0),("Orientiert am gesellschaftlich Üblichen",1),("Unter 60 % des Medianeinkommens",1)],"Absolut legt ein Minimum fest, relativ vergleicht mit dem, was in einer Gesellschaft üblich ist. In Österreich spricht man bei der relativen Grenze von Armutsgefährdung.")
MULTI("cd-einkarm",[8],"Welche Kritik an der Einkommensarmut nennt die Folie?",["Unterschiedliche Bedürfnisse bleiben unberücksichtigt","Gleiches Einkommen wirkt nicht für alle gleich","Relative Einkommensarmut kann nie beseitigt werden"],["Einkommen lässt sich überhaupt nicht messen","Sie ist die seltenste Definition von Armut"],"Einkommensarmut ist die gängigste Definition, aber sie berücksichtigt unterschiedliche Bedürfnisse und Lebenslagen nicht, gleiches Einkommen wirkt nicht gleich, und relative Armut kann nie beseitigt werden.")
TF("cd-einkarm",[8],"Relative Einkommensarmut kann man laut Folie nie ganz „beseitigen“.",True,"Richtig. Weil sie sich an der Verteilung orientiert, gibt es immer Menschen am unteren Rand. Das ist einer der drei Kritikpunkte.")
MATCH("cd-haeq",[8],"Mit welchem Gewicht zählt die Person im Haushaltsäquivalenzeinkommen?",[["Erste erwachsene Person","1,0"],["Jede weitere erwachsene Person über 14","0,5"],["Jedes Kind unter 14 Jahren","0,3"]],"Das Haushaltseinkommen wird durch die Summe dieser Gewichte geteilt. So werden Größenvorteile beim gemeinsamen Wohnen berücksichtigt.")
MC("cd-haeq",[8],"Warum gibt es Gewichte im Haushaltsäquivalenzeinkommen?","Weil Haushalte Güter wie Wohnraum gemeinsam nutzen",["Weil Kinder kein eigenes Einkommen haben dürfen","Weil Erwachsene mehr Steuern zahlen als Kinder","Weil größere Haushalte weniger Sozialleistungen bekommen"],"Im gemeinsamen Haushalt werden viele Güter, vor allem Wohnraum, gemeinsam genutzt. Daraus ergeben sich Größenvorteile: Zwei Erwachsene brauchen nicht das Doppelte.")
TF("cd-haeq",[8],"Das Haushaltsäquivalenzeinkommen passt gut für Wohngemeinschaften, in denen jede*r getrennt wirtschaftet.",False,"Falsch. Genau das nennt die Folie als Problem: Wohnen mehrere Personen in einer Wohnung, ohne einen gemeinsamen Haushalt zu führen, stimmt die Annahme der Größenvorteile nicht.")
MC("cd-schwelle",[8],"Wo liegt die Armutsgefährdungsschwelle?","Bei 60 % des Medianeinkommens",["Bei 50 % des Durchschnittseinkommens","Bei 40 % des Medianeinkommens","Bei 75 % des Durchschnittseinkommens"],"Die Armutsgefährdungsschwelle liegt bei 60 % des Median-Einkommens. Für einen Einpersonenhaushalt sind das laut EU-SILC 2025 1.827 Euro im Monat, 12 Mal im Jahr.")
TF("cd-schwelle",[8],"Für jede weitere erwachsene Person im Haushalt erhöht sich die Armutsgefährdungsschwelle um den Faktor 0,5, für jedes Kind unter 14 um 0,3.",True,"Richtig. Die Schwelle folgt den Gewichten des Äquivalenzeinkommens. Ein Haushalt mit zwei Erwachsenen hat also die 1,5-fache Schwelle eines Einpersonenhaushalts.")
MC("cd-refbud",[8],"Was zeigen Referenzbudgets?","Die notwendigen monatlichen Ausgaben eines Haushalts",["Das durchschnittliche Einkommen eines Haushalts","Die Steuerlast eines Haushalts pro Jahr","Das Vermögen eines Haushalts nach Abzug der Schulden"],"Referenzbudgets sind eine Orientierungshilfe für notwendige monatliche Ausgaben: Miete und Energie, Nahrungsmittel, unregelmäßige Ausgaben und soziale Teilhabe.")
MULTI("cd-refbud",[8],"Welche Annahmen liegen den Referenzbudgets zugrunde?",["Mietwohnung","Kein Autobesitz","Keine regionalen Unterschiede"],["Eigentumswohnung mit Garten","Zwei Autos pro Haushalt"],"Die Folie nennt: monatliche Kosten, Mietwohnung, kein Autobesitz, keine regionalen Unterschiede.")
TF("cd-refbud",[8],"Laut Folie liegen die Referenzbudgets 2026 für alle gezeigten Haushaltstypen über der Armutsgefährdungsschwelle.",True,"Richtig. Bei allen vier Haushaltstypen ist das Referenzbudget höher, der Abstand ist bei Haushalten mit Kindern am größten. Wer an der Schwelle lebt, kann also das Notwendige kaum decken.")
MC("cd-depriv",[8],"Was meint Armut als Deprivation?","Mangelnde Teilhabe durch fehlenden Zugang zu einem Lebensstandard",["Ein Einkommen unter 60 % des Medianeinkommens","Langzeitarbeitslosigkeit von mehr als zwölf Monaten","Der Verlust der Staatsbürgerschaft"],"Armut ist hier mangelnde soziale Teilhabe aufgrund eines Mangels an Ressourcen. Deprivation meint beschränkten Zugang zu einem gewissen Lebensstandard, und zwar unabhängig von monetärer Armut.")
TF("cd-depriv",[8],"Deprivation erfasst soziale Ausgrenzung auch unabhängig von monetärer Armut.",True,"Richtig. Jemand kann über der Einkommensgrenze liegen und trotzdem in notwendigen Lebensbereichen ausgeschlossen sein.")
MC("cd-erhdep",[8],"Ab wann gilt ein Haushalt als erheblich materiell depriviert?","Wenn er sich mindestens sieben von zwölf Ausgaben nicht leisten kann",["Wenn er sich mindestens drei von zwölf Ausgaben nicht leisten kann","Wenn er sich keine einzige der zwölf Ausgaben leisten kann","Wenn er sich mindestens eine Ausgabe im Jahr nicht leisten kann"],"Die Folie nennt zwölf Merkmale; ab sieben nicht leistbaren gilt ein Haushalt als erheblich materiell depriviert.")
MULTI("cd-erhdep",[8],"Welche Merkmale gehören zur erheblichen materiellen Deprivation?",["Einmal im Jahr auf Urlaub fahren","Unerwartete Ausgaben tätigen","Freund*innen zum Essen treffen"],["Eine Eigentumswohnung besitzen","Ein Studium finanzieren"],"Zu den zwölf Merkmalen gehören Urlaub, unerwartete Ausgaben, laufende Kosten, vollwertige Mahlzeit, Auto, Möbel, Internet, Kleidung, 2 Paar Schuhe, Geld für sich, Freizeit und Freund*innen zum Essen treffen.",[("m5",14)])
MC("cd-erhdep",[8],"Was können sich laut EU-SILC 2025 die meisten Menschen nicht leisten?","Unerwartete Ausgaben tätigen",["Mindestens zwei Paar Schuhe besitzen","Eine Internetverbindung haben","Freund*innen zum Essen treffen"],"20,9 % können keine unerwarteten Ausgaben tätigen, 17,8 % nicht einmal im Jahr auf Urlaub fahren. Schuhe und Internet betreffen nur rund 1 %.",[("m5",19)])
MC("cd-eusilc",[9],"Wie viel Prozent der Bevölkerung waren 2025 armuts- oder ausgrenzungsgefährdet?","18,6 %",["15,9 %","6,9 %","2,9 %"],"Insgesamt 1 686 000 Personen oder 18,6 %. 15,9 % ist nur die Armutsgefährdung nach Einkommen, 6,9 % die niedrige Erwerbsintensität, 2,9 % die erhebliche Benachteiligung.")
MULTI("cd-eusilc",[9],"Welche drei Merkmale kombiniert der EU-Indikator für Armuts- oder Ausgrenzungsgefährdung?",["Armutsgefährdung nach Einkommen","Erhebliche materielle und soziale Benachteiligung","Keine oder sehr niedrige Erwerbsintensität"],["Fehlende Staatsbürgerschaft","Hohe Schulden bei Banken"],"Wer mindestens eines der drei Merkmale erfüllt, gilt als armuts- oder ausgrenzungsgefährdet. 392 000 Personen erfüllen mehrere.")
TF("cd-eusilc",[9],"2025 waren in Österreich 15,9 % der Bevölkerung armutsgefährdet, das sind 1 441 000 Personen.",True,"Richtig. Das ist die Armutsgefährdung nach Einkommen. Zusammen mit den anderen beiden Merkmalen sind 18,6 % armuts- oder ausgrenzungsgefährdet.")
MC("cd-wer",[9],"Welche Gruppe ist laut Grafik nach Sozialleistungen am stärksten armutsgefährdet?","Menschen ohne österreichische Staatsbürgerschaft",["Frauen über 65 Jahre","Kinder und Jugendliche unter 17","Die Bevölkerung insgesamt"],"Nach Sozialleistungen sind Menschen ohne österreichische Staatsbürgerschaft zu rund 37 % armutsgefährdet, Kinder unter 17 zu rund 22 %, Frauen über 65 zu rund 19 %, gesamt rund 16 %.")
TF("cd-wer",[9],"Sozialleistungen senken die Armutsgefährdung von Kindern und Jugendlichen unter 17 deutlich.",True,"Richtig. Vor Sozialleistungen wären rund 37 % armutsgefährdet, danach rund 22 %. Familienleistungen wirken hier stark.")
MC("cd-erwerb",[9],"Welche Gruppe ist laut Grafik nach Erwerbsstatus am stärksten armutsgefährdet?","Arbeitslose",["Vollzeit Erwerbstätige","Teilzeit Erwerbstätige","Teilzeit unter 12 Stunden"],"Arbeitslose sind nach Sozialleistungen zu rund 47 % armutsgefährdet, vor Sozialleistungen zu rund 67 %. Vollzeit Erwerbstätige liegen bei rund 8 %.")
ORD("cd-erwerb",[9],"Ordne nach der Armutsgefährdung nach Sozialleistungen, von der niedrigsten zur höchsten.",["Vollzeit erwerbstätig","Teilzeit erwerbstätig","Teilzeit unter 12 Stunden","Arbeitslos"],"Rund 8 %, rund 12 %, rund 22 % und rund 47 %. Je weniger Erwerbsarbeit, desto höher das Risiko.",[("m5",21)])
TF("cd-erwerb",[9],"Je länger jemand arbeitslos ist, desto höher ist die Armutsgefährdung.",True,"Richtig. Nach Sozialleistungen: 1 bis 5 Monate rund 19 %, 6 bis 11 Monate rund 33 %, ganzjährig rund 48 %.",[("m5",22)])
MC("cd-famstand",[9],"Welche Familienform ist laut Grafik am stärksten armutsgefährdet?","Einelternhaushalte",["Mehrpersonenhaushalte ohne Kinder","Mehrpersonenhaushalte mit einem Kind","Paare ohne Erwerbsarbeit über 65"],"Einelternhaushalte sind nach Sozialleistungen zu rund 44 % armutsgefährdet, Haushalte mit mindestens 3 Kindern zu rund 34 %, Haushalte ohne Kinder zu rund 9 %.")
MC("cd-paar",[14],"Was zeigt der Vergleich von Personen- und Haushaltseinkommen bei Frauen mit Kind?","Am eigenen Einkommen gemessen wären viel mehr armutsgefährdet",["Am Haushaltseinkommen gemessen wären viel mehr armutsgefährdet","Beide Messungen kommen auf genau denselben Wert","Frauen mit Kind sind seltener betroffen als Männer mit Kind"],"Laut Personeneinkommen wären 33 % der Frauen mit Kind erwerbsarmutsgefährdet, laut Haushaltseinkommen nur 7 %. Die Haushaltsmessung verdeckt die Abhängigkeit vom Partner.")
TF("cd-paar",[14],"Bei Männern mit Kind ist die Erwerbsarmutsgefährdung laut Haushaltseinkommen höher als laut eigenem Einkommen.",True,"Richtig. 10 % laut Haushaltseinkommen, 5 % laut Personeneinkommen. Wer allein verdient, muss mit seinem Einkommen mehrere Personen versorgen.")

# Einheit 6
MC("cd-famfin",[10],"Was ist das zentrale Instrument der österreichischen Familienpolitik?","Der Familienlastenausgleichsfonds (FLAF)",["Die Arbeitslosenversicherung (ALV)","Die Pensionsversicherungsanstalt (PVA)","Der Wohnbauförderungsfonds (WBF)"],"Zentral ist der FLAF. Er wird zu 80 % aus Dienstgeberbeiträgen und zu 10 % aus Steuermitteln gespeist.")
MC("cd-famfin",[10],"Woraus wird der FLAF laut Folie vor allem gespeist?","Aus Dienstgeberbeiträgen",["Aus Beiträgen der Eltern","Aus Vermögensteuern","Aus Spenden von Unternehmen"],"Laut Folie stammen 80 % aus Dienstgeberbeiträgen und 10 % aus Steuermitteln.")
TF("cd-famfin",[10],"Für Familienleistungen ist meist der Lebensmittelpunkt in Österreich Voraussetzung, nicht eine vorherige Einzahlung ins System.",True,"Richtig. Das unterscheidet Familienpolitik etwa von Pension oder Arbeitslosengeld, die eine Versicherung voraussetzen.",[("m6",11),("m7",5)])
MC("cd-famfin",[10],"Wie teilen sich die Familienleistungen auf Geld und Sachleistungen auf?","Ca. 70 % monetäre Transfers, 30 % Sachleistungen",["Ca. 30 % monetäre Transfers, 70 % Sachleistungen","Je zur Hälfte Geld und Sachleistungen","Fast nur Sachleistungen, kaum Geld"],"Ca. 70 % sind monetäre Transfers, also Geld und Steuererleichterungen, 30 % Sachleistungen. Das passt dazu, dass Österreich im EU-Vergleich wenig Sachleistungen hat.")
BUCKET("cd-famleist",[10],"Geldleistung oder Infrastruktur?",["Geld","Infrastruktur"],[("Familienbeihilfe",0),("Kinderbetreuungsgeld",0),("Familienbonus Plus",0),("Schulbuchaktion",1),("Schüler*innenfreifahrt",1),("Beitragsfreier Pflichtkindergarten",1)],"So teilt die Folie die Leistungen für Familien ein. Der Familienbonus Plus ist eine steuerliche Entlastung, zählt aber zu Geld.")
MATCH("cd-famleist",[10],"Wofür steht die Leistung?",[["Familienbeihilfe","Alle Familien mit Kindern bis max. 24 Jahre"],["Kinderbetreuungsgeld","Jungeltern mit Kindern bis ca. 3 Jahre"],["Familienbonus Plus","Steuerliche Entlastung für Kinder unter 18"],["Pflichtkindergarten","Letztes Jahr vor dem Schuleintritt"]],"Familienbeihilfe und Kinderbetreuungsgeld kommen aus dem FLAF, der Familienbonus Plus ist steuerfinanziert, der Pflichtkindergarten kommt aus dem allgemeinen Budget.")
MC("cd-famleist",[10],"Wie wird der Familienbonus Plus finanziert?","Steuerfinanziert",["Aus dem FLAF","Aus Beiträgen der Eltern","Von den Gemeinden"],"Der Familienbonus Plus ist eine steuerliche Entlastung für Eltern von Kindern unter 18 Jahren und steuerfinanziert. Familienbeihilfe, Kinderbetreuungsgeld und Schulbuchaktion kommen aus dem FLAF.")
MC("cd-flaf",[10],"Wofür gibt der FLAF laut Grafik 2019 am meisten aus?","Für die Familienbeihilfe",["Für das Kinderbetreuungsgeld","Für Schulbücher und Freifahrten","Für Unterhaltsvorschüsse"],"Die Hälfte, 50 %, geht in die Familienbeihilfe. Danach folgen Transfers an Sozialversicherungsträger mit 22 % und das Kinderbetreuungsgeld mit 17 %.")
TF("cd-flaf",[10],"Der FLAF zahlt auch Beiträge an die Sozialversicherung, etwa Pensionsbeiträge für Kindererziehungszeiten.",True,"Richtig. Diese Transfers an Sozialversicherungsträger machen 22 % der Auszahlungen 2019 aus, dazu gehört auch das Wochengeld.")
MULTI("cd-famquer",[10],"Mit welchen Politikfeldern hat Familienpolitik laut Zitat deutliche Berührungspunkte?",["Sozialpolitik","Gesundheitspolitik","Arbeitsmarktpolitik"],["Außenpolitik","Verteidigungspolitik"],"Familienpolitik ist eine Querschnittsmaterie, weil Familien Menschen aller Altersgruppen in verschiedenen Lebenssituationen umfassen. Besonders betont wird die Arbeitsmarktpolitik.")
MC("cd-famziele",[11],"Was war das ursprüngliche Ziel der österreichischen Familienpolitik?","Armutsvermeidung und Existenzsicherung",["Erhöhung der Geburtenrate","Wiedereinstieg von Frauen in den Beruf","Ausbau der Kinderbetreuung"],"Ursprünglich ging es um Armutsvermeidung und Existenzsicherung von Familien und Kindern. Die anderen Ziele kamen in den letzten Jahrzehnten dazu.")
MULTI("cd-famziele",[11],"Welche Ziele kamen laut Folie in den letzten Jahrzehnten dazu?",["Ausbau der Kinderbetreuung","Anreize zur partnerschaftlichen Aufteilung","Erweiterung der Zielgruppe"],["Abschaffung der Familienbeihilfe","Senkung der Frauenerwerbsquote"],"Dazu kamen Kinderbetreuung, partnerschaftliche Aufteilung, Arbeitsmarktintegration und Wiedereinstieg von Frauen, Zielgruppenerweiterung (etwa Großeltern, Patchworkfamilien), Bildungschancen und Geburtenrate.")
MC("cd-famarmut",[11],"Für wen sind Familienleistungen laut Grafik am bedeutendsten?","Für Haushalte mit niedrigem Einkommen",["Für Haushalte mit hohem Einkommen","Für Haushalte ohne Kinder","Für alle Haushalte gleich stark"],"Im untersten Einkommenszehntel machen Familienleistungen über 40 % des Einkommens aus, im obersten unter 5 %. Den größten Teil bilden direkte Geldleistungen.")
TF("cd-famarmut",[11],"Alleinerziehende sind laut Grafik seit Jahren die am stärksten von Armut oder Ausgrenzung bedrohte Haushaltsform.",True,"Richtig. Zwischen 2008 und 2018 lag ihr Wert stets am höchsten, vor Haushalten mit drei oder mehr Kindern.",[("m6",19)])
MC("cd-erwerbsq",[11],"Welche Gruppe hat laut Grafik die höchste Teilzeitquote?","Frauen mit Kindern bis 15 Jahre",["Frauen ohne Kinder","Männer mit Kindern bis 15 Jahre","Männer ohne Kinder"],"Die Teilzeitquote von Frauen mit Kindern bis 15 stieg von rund 63 % 2005 auf rund 74 % 2025. Männer mit Kindern arbeiten dagegen kaum Teilzeit.")
TF("cd-erwerbsq",[11],"Männer mit Kindern bis 15 Jahre haben eine niedrigere Erwerbstätigenquote als Männer insgesamt.",False,"Falsch. Sie haben die höchste Erwerbstätigenquote von allen Gruppen, rund 91 bis 93 %. Kinder wirken bei Männern und Frauen entgegengesetzt.")
MC("cd-kgeld",[11],"Wie steht Österreich beim Männeranteil am Kindergeldbezug da?","Unter den Ländern mit dem geringsten Männeranteil",["Unter den Ländern mit dem höchsten Männeranteil","Genau im europäischen Mittelfeld","Männer beziehen hier mehr als Frauen"],"In Österreich beziehen Männer nur wenige Prozent, ähnlich wie in Frankreich, Tschechien oder Polen. In Luxemburg beziehen Männer mehr als die Hälfte.")
MC("cd-gpg",[11],"Bei welchem Vergleich ist der Gender Pay Gap 2024 am größten?","Bei den Bruttojahresgehältern",["Bei den Bruttostundenlöhnen","Bei ganzjährig Vollzeitbeschäftigten","Bei allen drei Vergleichen gleich"],"Bei den Jahresgehältern beträgt er rund 33 %, bei Stundenlöhnen rund 18 %, bei ganzjährig Vollzeit rund 12 %. Der Unterschied entsteht vor allem durch Teilzeit.")
TF("cd-gpg",[11],"Branchen mit hohem Frauenanteil haben laut Grafik oft einen niedrigen Vollzeitanteil und niedrigere Medianeinkommen.",True,"Richtig. Etwa das Gesundheits- und Sozialwesen oder Erziehung und Unterricht. Branchen wie Bergbau oder Bau haben viele Männer und hohe Vollzeitanteile.",[("m6",25)])
MULTI("cd-famkons",[11],"Welche Daten aus Einheit 6 zeigen Schwächen der Familienpolitik im konservativen Wohlfahrtsstaat?",["Hohe Armutsgefährdung von Alleinerziehenden","Hohe Teilzeitquote von Müttern","Geringer Väteranteil beim Kindergeld"],["Hoher Anteil an Sachleistungen","Sinkende Armut bei kinderreichen Familien"],"Familie trägt im konservativen Modell viel der Wohlfahrtserbringung, der Staat unterstützt dabei vor allem mit Geld. Alleinerziehende bleiben armutsgefährdet, Mütter arbeiten Teilzeit, Väter beziehen kaum Kindergeld.",[("m6",18),("m6",22),("m6",23),("m3",22)])

# Einheit 7
MC("cd-gini",[12],"Was bedeutet ein Gini-Koeffizient von 0?","Völlige Gleichverteilung",["Eine Person besitzt alles","Keine Daten vorhanden","Mittlere Ungleichheit"],"Der Gini-Koeffizient liegt zwischen 0 und 1. 0 bedeutet völlige Gleichverteilung, 1 bedeutet, eine Person besitzt alles, der Rest nichts.")
TF("cd-gini",[12],"Ein Gini-Koeffizient von 1 bedeutet, dass eine Person alles besitzt und alle anderen nichts.",True,"Richtig. Je näher an 1, desto ungleicher. Österreichs Nettovermögen hat einen der höchsten Werte in Europa.")
MC("cd-umvert7",[12],"Was senkt die Ungleichheit der Markteinkommen 2024 am stärksten?","Pensionen",["Transfers","Abgaben","Vermögensteuern"],"Pensionen senken den Gini-Koeffizienten um 27 %, von 0,49 auf 0,36. Transfers senken ihn um weitere 12 %, Abgaben um 18 %.")
TF("cd-umvert7",[12],"Durch Pensionen, Transfers und Abgaben sinkt der Gini-Koeffizient von 0,49 auf 0,26, also um 47 %.",True,"Richtig. Der Sozialstaat halbiert die Einkommensungleichheit fast. Beim S80/S20-Verhältnis sinkt sie sogar um 57 %.")
ORD("cd-umvert7",[12],"Bring die Einkommensstufen der Berechnung in die richtige Reihenfolge, von der ungleichsten zur gleichsten.",["Markteinkommen","Markteinkommen inkl. Pensionen","Bruttoeinkommen inkl. Transfers","Verfügbares Einkommen"],"Gini 0,49, dann 0,36, dann 0,32, am Ende 0,26 beim verfügbaren Einkommen nach Abgaben.")
MC("cd-vermvert",[12],"Was zeigt der Europavergleich des Gini-Koeffizienten für Österreich?","Vermögen sehr ungleich, Einkommen unter dem Durchschnitt",["Vermögen und Einkommen beide sehr gleich verteilt","Einkommen sehr ungleich, Vermögen sehr gleich","Vermögen und Einkommen genau im Durchschnitt"],"Beim Nettovermögen gehört Österreich zu den ungleichsten Ländern Europas, beim verfügbaren Einkommen liegt es unter dem Durchschnitt. Der Sozialstaat gleicht Einkommen aus, Vermögen kaum.")
TF("cd-vermvert",[12],"Der Anteil vermögensbezogener Steuern am BIP ist in Österreich im OECD-Vergleich hoch.",False,"Falsch. Er ist mit rund 0,5 % besonders niedrig und liegt weit unter dem OECD-Durchschnitt.")
MULTI("cd-messung",[12],"Welche Probleme bei der Messung von Vermögen nennt die Folie?",["Kaum Daten zu sehr hohen Vermögen","Befragungen erfassen die Spitze kaum","Reichtum ist nicht wissenschaftlich definiert"],["Vermögen ändert sich nie","Banken veröffentlichen alle Konten"],"Dazu kommt: Reichstenlisten folgen keiner wissenschaftlichen Methodik und beruhen auf Schätzungen, und der Gini-Koeffizient gewichtet die Mitte stärker als die Ränder.")
TF("cd-messung",[12],"„Reichtum“ ist wie „Armutsgefährdung“ wissenschaftlich klar definiert.",False,"Falsch. Laut Folie ist Reichtum, anders als Armutsgefährdung, nicht wissenschaftlich definiert. Das ist eines der Messprobleme.")
MC("cd-messung",[12],"Was gilt laut Folie für Listen der Reichsten wie die Forbes-Liste?","Sie beruhen auf Schätzungen ohne wissenschaftliche Methodik",["Sie beruhen auf den Steuererklärungen der Reichsten","Sie sind die genaueste Quelle für Vermögensdaten","Sie werden von Statistik Austria jährlich geprüft"],"Solche Listen folgen keiner wissenschaftlichen Methodik und basieren auf Schätzungen. Befragungsdaten wiederum erfassen das oberste Vermögensprozent kaum.")
MULTI("cd-warumverm",[12],"Warum ist es laut Folie wichtig, Vermögen in den Blick zu nehmen?",["Der Sozialstaat ist mehr als Umverteilung von Einkommen","Er schützt und ermöglicht Privateigentum","Eigentum erlaubt, andere auszuschließen"],["Vermögen ist gleicher verteilt als Einkommen","Vermögen ist leicht zu messen"],"Staatliche Infrastruktur und der Sozialstaat umfassen auch die Ermöglichung und den Schutz von Privateigentum. Vermögen und Eigentum gehen mit Möglichkeiten zur Privatnutzung und zum Ausschluss anderer einher.")
MC("cd-ueber",[12],"Was soll der Begriff Überreichtum fassen?","Vermögen, das zu wirtschaftlicher und politischer Macht wird",["Einkommen knapp über der Armutsgefährdungsschwelle","Erbschaften innerhalb der Familie","Ersparnisse für das Alter"],"Überreichtum ist ein Gegenbegriff zu Armut: Die Quantität des Vermögens geht in Qualität über, in wirtschaftliche und politische Macht. Das unterminiert politische Gleichheit in der Demokratie.")
TF("cd-ueber",[12],"Überreichtum unterminiert laut Folie das Prinzip der politischen Gleichheit in einer Demokratie.",True,"Richtig. Wer überreich ist, hat wirtschaftliche und politische Macht, die anderen fehlt. Wo die Grenze liegt, ist offen.")
MC("cd-klima",[13],"Was zeigt die Grafik „Material Flows“?","Die weltweite Rohstoffentnahme ist seit 1970 stark gestiegen",["Die Rohstoffentnahme ist seit 1970 deutlich gesunken","Biomasse macht den Großteil des Wachstums aus","Der Verbrauch ist seit 1990 gleich geblieben"],"Von rund 27 Milliarden Tonnen 1970 stieg die Rohstoffentnahme auf über 90 Milliarden Tonnen 2017, am stärksten bei nicht-metallischen Mineralien.")
MC("cd-klimavert",[13],"Welcher Anteil der Weltbevölkerung ist laut Folie für etwa 50 % des CO2-Ausstoßes verantwortlich?","11 %",["50 %","33 %","1 %"],"Nur 11 % der Weltbevölkerung verursachen etwa 50 % des CO2-Ausstoßes, während 50 % der Menschen nur 11 % emittieren.")
TF("cd-klimavert",[13],"Die ärmsten 50 % der Weltbevölkerung waren laut Grafik für die Hälfte des Emissionswachstums 1990 bis 2015 verantwortlich.",False,"Falsch. Die ärmsten 50 % waren nur für 6 % verantwortlich. Die reichsten 10 % für 46 %, die mittleren 40 % für 49 %.",[("m7",20)])
MC("cd-klimavert",[13],"Was macht beim CO2-Fußabdruck des reichsten Prozents in der EU den größten Teil aus?","Flugreisen",["Ernährung","Kleidung","Wohnen"],"Das reichste Prozent kommt auf rund 55 Tonnen CO2 pro Kopf, davon 22,6 Tonnen durch Flugreisen. Die ärmere Hälfte kommt auf rund 5 Tonnen.",[("m7",21)])
MULTI("cd-klimavert",[13],"Welche Beispiele für die Verteilungsdimension der Klimakrise nennt die Folie?",["Wenige verursachen den Großteil des CO2","Ein kleiner Teil verbraucht über die Hälfte des Stroms","Europas Fleischproduktion nutzt viel Stickstoffbudget"],["Arme Länder emittieren am meisten","Alle Menschen verbrauchen gleich viel"],"11 % verursachen etwa 50 % des CO2, ca. 16 % verbrauchen 57 % der Elektrizität, und 33 % des globalen nachhaltigen Stickstoffbudgets werden für Fleisch in Europa genutzt, wo ca. 7 % der Weltbevölkerung leben.",[("m7",22)])
MC("cd-umweltg",[13],"Was beschreibt Umweltgerechtigkeit laut Folie?","Verursacher und Betroffene liegen oft weit auseinander",["Alle sind gleich stark von Umweltproblemen betroffen","Wer Schäden verursacht, leidet auch am meisten","Umweltprobleme betreffen nur die globale Ebene"],"Die reichsten Teile der Bevölkerung sind für den Großteil der Probleme verantwortlich, leiden aber kaum unter den Folgen. Das gilt global und regional.")
TF("cd-umweltg",[13],"Die Kluft zwischen Verursachern und Betroffenen von Umweltproblemen gibt es laut Folie nur zwischen reichen und armen Ländern, nicht innerhalb eines Landes.",False,"Falsch. Laut Folie gilt sie sowohl auf globaler als auch auf regionaler Ebene.")

CHAIN("cd-at",[5,6],"Österreich einordnen","Eine Kollegin fragt dich, wie der österreichische Sozialstaat funktioniert. Beantworte Schritt für Schritt.",[
 ("Welcher Typ von Wohlfahrtsstaat ist Österreich?","Konservativ",["Liberal","Sozialdemokratisch","Mediterran"],"Österreich ist ein konservativer Wohlfahrtsstaat, ausgelegt auf Statuserhalt.",[("m2",25)]),
 ("Nach welchem Grundmodell ist er gebaut?","Bismarck-Modell",["Beveridge-Modell","Marktmodell","Fürsorgemodell"],"Beitragsfinanziert, Ansprüche für Versicherte. So fasst es die Wiederholung zusammen.",[("m4",5)]),
 ("Welcher Bereich verursacht die meisten Sozialausgaben?","Alter",["Familie","Arbeitslosigkeit","Wohnen"],"Alter ist mit ca. 46 % der größte Teil, vor Gesundheit mit ca. 27 %.",[("m3",19),("m3",20)]),
 ("Welche Leistung ist das letzte soziale Netz?","Die Sozialhilfe",["Das Arbeitslosengeld","Die Familienbeihilfe","Das Pflegegeld"],"Sozialhilfe bzw. Mindestsicherung ist das letzte Netz, mit Bedarfsprüfung auf Haushaltsebene und steuerfinanziert.",[("m3",24)])],
 "Konservativ, Bismarck, Alter vorn, Sozialhilfe als letztes Netz: Damit lässt sich jede Frage zum österreichischen Sozialstaat einordnen.")
CHAIN("cd-famstand",[9,14],"Frau S. und ihre Kinder","Frau S. ist alleinerziehend mit zwei Kindern unter 14 und arbeitet 10 Stunden pro Woche. Ordne ihre Lage mit den Folien ein.",[
 ("Welches Gewicht hat ihr erstes Kind im Haushaltsäquivalenzeinkommen?","0,3",["0,5","1,0","0,7"],"Kinder unter 14 zählen mit 0,3, weitere Erwachsene mit 0,5, die erste erwachsene Person mit 1,0.",[("m5",10)]),
 ("Welche zwei Merkmale erhöhen laut Grafiken ihr Armutsrisiko besonders?","Einelternhaushalt und Teilzeit unter 12 Stunden",["Vollzeit und zwei Kinder im Haushalt","Österreichische Staatsbürgerschaft und Alter","Kinder über 14 und eigener Pkw"],"Einelternhaushalte sind nach Sozialleistungen zu rund 44 % armutsgefährdet, Teilzeit unter 12 Stunden zu rund 22 %.",[("m5",23),("m5",21)]),
 ("Welche Familienleistung bekommt sie ohne vorherige Einzahlung?","Familienbeihilfe",["Arbeitslosengeld","Alterspension","Krankengeld"],"Familienbeihilfe gibt es für alle Familien mit Kindern, Voraussetzung ist der Lebensmittelpunkt in Österreich.",[("m6",13),("m7",5)])],
 "Der Fall zeigt, warum Familienleistungen für Haushalte mit niedrigem Einkommen so viel ausmachen und warum Alleinerziehende trotzdem stark armutsgefährdet bleiben.")

# ================================================================ Begriffe
for t,x,s in [
 ("Sozialpolitik (eng)","Staatliche Sozialleistungen des Systems sozialer Sicherung.",[("m1",10)]),
 ("Sozialpolitik (weit)","Interventionsform zur Absicherung und Gestaltung von Lebensbedingungen und Partizipationschancen.",[("m1",10)]),
 ("Bedarfsgerechtigkeit","Ungleiche Bedarfe; Existenzminimum sichern, Armut vermeiden.",[("m2",6)]),
 ("Leistungsgerechtigkeit","Verteilung nach Leistung, derzeit gemessen am Markterfolg.",[("m2",7)]),
 ("Besitzstandsgerechtigkeit","Gerecht erworbenes Vermögen gilt als gerecht verteilt.",[("m2",8)]),
 ("Startchancengerechtigkeit","Gleiche Chancen für eine selbstbestimmte Lebensführung.",[("m2",9)]),
 ("Beveridge-Modell","Steuerfinanziert, allgemeine Ansprüche.",[("m2",15)]),
 ("Bismarck-Modell","Beitragsfinanziert, Ansprüche für Versicherte.",[("m2",15)]),
 ("Dekommodifizierung","Unabhängigkeit von Existenz und Teilhabe vom Verkauf der Arbeitskraft.",[("m2",16)]),
 ("Stratifizierung","Wie Sozialpolitik die Gesellschaftsstruktur und Ungleichheit beeinflusst.",[("m2",16)]),
 ("Familiarisierung","Wie weit soziale Sicherung vom Familienverband entkoppelt ist.",[("m2",16)]),
 ("Sozialquote","Sozialausgaben in % des BIP, 2025 33,3 %.",[("m3",17)]),
 ("Langzeitbeschäftigungslos","Mindestens zwölf Monate beim AMS gemeldet, Schulungen unterbrechen nicht.",[("m4",13)]),
 ("Passive Arbeitsmarktpolitik","Leistungen zur Existenzsicherung.",[("m4",16)]),
 ("Aktive Arbeitsmarktpolitik","Arbeitsmarktintegration, Matching von Suchenden und Stellen.",[("m4",16)]),
 ("Armutsgefährdungsschwelle","60 % des Medianeinkommens.",[("m5",11)]),
 ("Haushaltsäquivalenzeinkommen","Haushaltseinkommen geteilt durch Gewichte 1,0, 0,5, 0,3.",[("m5",10)]),
 ("Referenzbudget","Notwendige monatliche Ausgaben eines Haushalts.",[("m5",12)]),
 ("Erhebliche materielle Deprivation","Mindestens sieben von zwölf Ausgaben nicht leistbar.",[("m5",14)]),
 ("FLAF","Familienlastenausgleichsfonds, zentrales Instrument der Familienpolitik.",[("m6",11)]),
 ("Querschnittsmaterie","Politikfeld mit Berührungspunkten zu vielen anderen Feldern.",[("m6",15)]),
 ("Gini-Koeffizient","Ungleichheitsmaß von 0 (gleich) bis 1 (eine Person hat alles).",[("m7",9)]),
 ("Überreichtum","Vermögen, das zu wirtschaftlicher und politischer Macht wird.",[("m7",15)]),
 ("Umweltgerechtigkeit","Verursachung und Betroffenheit von Umweltschäden sind ungleich verteilt.",[("m7",23),("m2",10)]),
]: TERM(t,x,s)

TRAP("Gruppen haben andere Folien","Gruppe C, D hat eigene Folien. Vieles überschneidet sich mit Gruppe A, B (Flöte, Gerechtigkeitskonzepte, drei Wohlfahrtsregime, Gini, Klima), die Zahlen stammen aber teils aus anderen Jahren: Gruppe C, D zeigt die Sozialausgaben 2025, Gruppe A, B jene 2024. Lerne die Zahlen deiner Gruppe.",[("m3",17),("s3",13)])
TRAP("Familie: Steuern oder Dienstgeberbeiträge?","Einheit 3 sagt, der Bereich Familie sei überwiegend durch allgemeine Steuermittel finanziert. Einheit 6 sagt, der FLAF komme zu 80 % aus Dienstgeberbeiträgen und zu 10 % aus Steuermitteln. Die Folien widersprechen sich hier; für die Familienpolitik im Detail gilt Einheit 6, und Einheit 7 spricht von Mischfinanzierung.",[("m3",22),("m6",11),("m7",5)])
TRAP("Langzeitbeschäftigungslos ist nicht langzeitarbeitslos","Bei Langzeitbeschäftigungslosigkeit unterbrechen Schulungen und Lehrstellensuche die Dauer nicht. Bei Langzeitarbeitslosigkeit schon.",[("m4",13)])
TRAP("Armutsgefährdet ist nicht armuts- oder ausgrenzungsgefährdet","15,9 % sind armutsgefährdet (Einkommen), 18,6 % armuts- oder ausgrenzungsgefährdet (EU-Indikator mit drei Merkmalen). Lies genau, welche Zahl gefragt ist.",[("m5",18)])
TRAP("Diagrammwerte sind abgelesen","Bei den Balkendiagrammen zur Armutsgefährdung und zum Gender Pay Gap stehen keine Zahlen auf den Folien. Die Werte in Sprengel sind abgelesen und gerundet („rund“). In der Prüfung zählen Rangfolgen und Größenordnungen.",[("m5",20),("m6",24)])
