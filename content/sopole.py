"""SoPol Gruppe E (Norman Wagner, WS 2026), über other/Jakob am 29.11.2026.
Eigene Kurs-id `sopole`; in der App als Gruppe E neben Gruppe A (`sopol`) wählbar.
Quellen: Folien der Einheiten I bis VII und IX/X (Einheit VIII fehlt in der Lieferung) und die Zusammenfassung der vier Prüfungstexte (`wp`).
Namen von Wissenschafter*innen werden nicht abgefragt (Wunsch vom 29.11.2026); die Pflichttexte tragen den Namen nur im Thementitel zur Orientierung."""
from dsl import Course
c = Course("sopole", name="Sozialpolitik, Gruppe E, F", short="SoPol", term="WS 2026/27", lecturer="Norman Wagner",
           exams=[], accent="#8C2F39", lineTitle="Die Einheiten", stopWord="Einheit",
           openName="Kernfrage", openNamePl="Kernfragen", openLead="Die Folien und die Zusammenfassung der Prüfungstexte sind die Grundlage. Beantworte die Fragen frei, vergleiche danach mit den Punkten.",
           ranks=[[0,"Wohlfahrtsneuling"],[100,"Zeitungsleser*in"],[250,"Umverteiler*in"],[500,"Steuerprofi"],[850,"Arbeitsmarktkenner*in"],[1300,"Betriebsrät*in"],[1900,"Sozialpartner*in"],[2700,"Armutskonferenz"],[3700,"Sozialbericht"],[5000,"Policy-Analyst*in"],[6500,"Sozialstaatsarchitekt*in"],[8500,"Sozialminister*in"]],
           modes=["chains","blitz"], group="E",
           source="Gruppe E, F (gleiche Inhalte): Folien von Norman Wagner (Einheiten I bis VII sowie IX und X) und die Zusammenfassung der vier Prüfungstexte. Einheit VIII war nicht dabei. Namen von Wissenschafter*innen werden nicht abgefragt.",
           upcoming="Einheit VIII fehlt noch. Den Prüfungstermin der Gruppe E kannst du unten selbst eintragen.")
CH,T,MC,TF,ORD,MATCH,MULTI,BUCKET,CHAIN,OPEN,TERM,TRAP = c.CH,c.T,c.MC,c.TF,c.ORD,c.MATCH,c.MULTI,c.BUCKET,c.CHAIN,c.OPEN,c.TERM,c.TRAP

CH("w1","Einheit I: Was ist Sozialpolitik?","Einstieg","Sozialstaat im Alltag, Fortschritt seit 1970",["w1"])
CH("w2","Einheit II: Sozialpolitik, Gerechtigkeit, Ungleichheit","","Vom Fordismus zur Aktivierung, Vermögensverteilung",["w2"])
CH("w3","Einheit III: Umverteilung und Konjunktur","","Wer zahlt, wer bekommt, wann der Staat gegensteuert",["w3"])
CH("w4","Einheit IV: Finanzierung und Arbeitswelt","","Progressiv, proportional, regressiv; Normalarbeitsverhältnis",["w4"])
CH("w5","Einheit V: Atypisch und prekär","","Gründe der Atypisierung, Prekarisierung, Formen der Arbeitslosigkeit",["w5"])
CH("w6","Einheit VI: Arbeitslosigkeit und Arbeitsmarktpolitik","","Arbeitslosengeld, Notstandshilfe, zweiter und dritter Arbeitsmarkt",["w6"])
CH("w7","Einheit VII: Sozialpartnerschaft","","WKÖ, LKÖ, BAK, ÖGB; AK und Gewerkschaft",["w7"])
CH("w8","Einheit VIII","fehlt","Diese Folien waren nicht in der Lieferung",[],pending=True)
CH("w9","Einheit IX und X: Armut und Armutsbekämpfung","","Armut messen, Sozialhilfe, Reform 2026",["w9"])
CH("wt","Prüfungstexte: vier Pflichttexte","Zusammenfassung","Aktivierungsstaat, Fachkräfte, Mitleidsökonomie, Missbrauchsdiskurse",["wp"])

# ---------------- Einheit I ----------------
T("e-staat","w1","Was alles Sozialstaat ist",
  "Der Einstieg sammelt, was alles zum Sozialstaat gehört, und die Liste ist lang: Familienbeihilfe, öffentliche Kranken-, Pensions- und Unfallversicherung, Arbeitslosengeld und Notstandshilfe, Mindestsicherung und Sozialhilfe, Pflege, sozialer Wohnbau und Mietbeihilfe. "
  "Dazu gehören aber auch Dinge, an die man nicht sofort denkt: kostenlose Schulbücher, Schüler*innenfreifahrt, Eltern-Kind-Pass-Untersuchungen, Entgeltfortzahlung im Krankheitsfall, mindestens 5 Wochen bezahlter Urlaub, Kollektivverträge und kollektivvertragliche Mindestlöhne, Betriebsrat, Mitbestimmung und Arbeiterkammern. "
  "Sozialpolitik ist also nicht nur Geld für Arme, sondern prägt den Alltag fast aller Menschen.",
  [("w1",3)])
T("e-fortschritt","w1","Sozialpolitischer Fortschritt seit 1970",
  "Die Folie zeigt, was sich seit 1970 verbessert hat. Die Kindersterblichkeit fiel von 26 auf 3 von 1.000 Kindern, die Lebenserwartung stieg um 12 Jahre, von 70 auf 82 Jahre. "
  "Rechtlich kamen die Familienrechtsreform mit gleichen Rechten in der Familie (1975), das Gleichbehandlungsgesetz (1979), der Anspruch auf fünf Wochen Urlaub (1986) und das Pflegegeld (1993). Ab 1971 wurden Kindererziehungszeiten schrittweise für die Pension angerechnet. "
  "Die Arbeitszeit sank von der 43-Stundenwoche 1970 auf 38,5 Stunden in den meisten Kollektivverträgen, und die Zahl der Studierenden stieg von 53.000 (25 % Frauen) auf 402.000 (56 % Frauen).",
  [("w1",4),("w1",5)])

# ---------------- Einheit II ----------------
T("e-def","w2","Was Sozialpolitik bedeutet",
  "Die Folien nähern sich der Sozialpolitik über mehrere Definitionen. Sozialpolitik ist die Politik der ökonomischen Sicherung, vor allem als Versicherungs- oder Risikoschutzkonzeption. Sie hat die Funktion, Marktergebnisse zu korrigieren und mit gesellschaftspolitischen Zielvorstellungen in Einklang zu bringen; das nennt man sekundäre Einkommensverteilung. "
  "Andere Definitionen sprechen von der Summe der Bemühungen, die Arbeits- und Lebensbedingungen der Bürger*innen durch öffentliche Maßnahmen zu verbessern, oder von Maßnahmen für die wirtschaftliche und soziale Situation besonders benachteiligter Gruppen. "
  "Kernaufgaben sind Absicherung von Risiken, Korrektur von Marktergebnissen und Chancengerechtigkeit. Ob Sozialpolitik vor allem die Schwachen schützen oder Missbrauch vermeiden soll, ob sie nur vor dem Verhungern bewahrt oder Teilhabe ermöglicht, ist immer eine Frage des gesellschaftlichen Konsenses.",
  [("w2",7),("w2",8),("w2",9)])
T("e-gerecht","w2","Was ist gerecht? Vier Grundprinzipien",
  "Was gerecht ist, hängt von persönlichen Normen und Werten ab. Die Folie nennt vier Grundprinzipien. Leistungsprinzip: Hart arbeitende Menschen sollen mehr verdienen als andere, das ist de facto die Grundnorm der Leistungsgesellschaft. "
  "Bedarfsprinzip: Arme und Bedürftige sollen unterstützt werden, unabhängig davon, was sie zurückgeben. Gleichheitsprinzip: Einkommen und Vermögen sollen gleichmäßig auf alle verteilt sein. Statusprinzip: Privilegien für Menschen aus Familien mit hoher gesellschaftlicher Stellung. "
  "In der Regel sind alle Elemente vorhanden, nur unterschiedlich stark betont.",
  [("w2",10)])
T("e-fordismus","w2","Vom Fordismus zum Neoliberalismus",
  "Die Nachkriegszeit war von Stabilität und einem Klassenkompromiss geprägt: Der Sozialstaat, seine Arbeitsfelder und die Professionalisierung der Sozialen Arbeit wurden ausgebaut, ausgerichtet an der Normalbiographie. "
  "Mit der Systemkrise in den 1970ern kam die Standortkonkurrenz. Der Sozialstaat galt nun als Wettbewerbsnachteil, Ziel wurde die Verbesserung der Konkurrenzfähigkeit, und die Zunahme der Ungleichheit wurde als Systemnotwendigkeit dargestellt. "
  "Die Zusammenfassung der Prüfungstexte ergänzt: Im fordistisch-keynesianischen Wohlfahrtsstaat beruhte der Ausbau sozialer Rechte auf dem sozialpartnerschaftlichen Kompromiss zwischen Staat, Kapital und Gewerkschaften.",
  [("w2",1),("wp",1)])
T("e-aktiv","w2","Der aktivierende Sozialstaat",
  "Im aktivierenden Sozialstaat zählen Flexibilität und Aktivität. Menschen sollen ökonomische und moralische Verantwortung gegenüber der Gesellschaft übernehmen, der liberalen Rationalität entsprechen und sich im Sinn gesellschaftlicher Produktivität verhalten; Denk- und Verhaltensweisen der Gesellschaft werden umgeformt. "
  "Soziale Arbeit droht dabei zur aktivierungspädagogischen Akteurin zu werden, die für das Wachstum des Systems arbeitet und nicht für die Betroffenen. Wer sich in diesem Sinn unmoralisch verhält, wird von der Gesellschaft sanktioniert. "
  "Die Folien fragen ausdrücklich: Was ist die Aufgabe der Sozialen Arbeit laut dem Text zum Aktivierungsstaat?",
  [("w2",2),("w2",3)])
T("e-ungleich","w2","Ungleichheit: Einkommen und Vermögen",
  "Ungleichheit hat zwei Seiten: Einkommensungleichheit und Vermögensungleichheit. Die Vermögen sind in Österreich extrem ungleich verteilt und wachsen viel schneller als die Einkommen aus Arbeit. Sie zu besteuern wäre ökonomisch vernünftig, nicht nur sozial. "
  "Politische Mehrheiten für eine stärkere Besteuerung von Vermögen und Vermögenszuwachs sind aber nicht in Sicht, und die Allgemeinheit lässt sich von Vermögenden für deren Interessen einspannen, etwa mit Debatten über Omas Sparbuch oder kleine Häuslbauer. "
  "Sozialpolitik ist dabei Gestaltungsinstrument, der Sozialstaat die Institution, mit der man gegen Ungleichheit vorgehen kann.",
  [("w2",6),("w2",11),("w3",2)])
T("e-vermzahl","w2","Wie ungleich Vermögen verteilt ist",
  "Laut AK-Grafik besitzt das reichste Prozent der Bevölkerung 39 % des Vermögens, das 2. bis 5. Prozent 16 %, das 6. bis 10. Prozent 11 %. Zusammen besitzen 10 % der Bevölkerung zwei Drittel des Vermögens. Das 11. bis 50. Prozent hat 31 %, die ärmere Hälfte nur 3 %. "
  "Eine Karte macht das anschaulich: Wäre Österreichs Fläche so verteilt wie das Vermögen, gehörten dem obersten Prozent fast 40 % der Fläche, und die ärmere Hälfte der Bevölkerung müsste sich 2,8 % teilen. "
  "Beim Einkommen ist der Abstand kleiner und wird durch den Sozialstaat stark verringert: Die reichsten 10 % haben 30-mal so viel Einkommen wie die ärmsten 10 %, nach der sozialstaatlichen Umverteilung nur mehr das 6-fache.",
  [("w2",13),("w2",14),("w2",12)])

# ---------------- Einheit III ----------------
T("e-konjunktur","w3","Konjunkturpolitik",
  "Konjunkturpolitik hat zwei Instrumente. Fiskalpolitik lenkt die Wirtschaft, indem der Staat Einnahmen wie Steuern und Beiträge und Ausgaben wie sozialpolitische Maßnahmen erhöht oder senkt. Geldpolitik lenkt über die Anreize zu sparen oder zu investieren. "
  "Antizyklische Konjunkturpolitik soll einer gesamtwirtschaftlichen Entwicklung wie Rezession, Depression oder Boom entgegenwirken. Prozyklische Politik verfestigt dagegen die bestehende Entwicklung, etwa Sparen in der Krise, Steuersenken in der Hochkonjunktur oder verzögerte antizyklische Maßnahmen.",
  [("w3",4),("w3",5)])
T("e-umvert","w3","Umverteilung durch den Sozialstaat",
  "Der Sozialstaat verteilt in viele Richtungen um: von jung zu alt, von kinderlosen zu kinderreichen Familien, von reich zu arm oder umgekehrt. Umverteilen kann er über Staatseinnahmen, also Steuern, Beiträge und Gebühren, oder über Staatsausgaben wie Gratiskindergärten, Pensionen, Wohnbeihilfe, Arbeitslosengeld oder Spitäler. "
  "In Österreich wird fast ausschließlich über die Staatsausgaben umverteilt. Die WIFO-Umverteilungsstudie zeigt, dass rund 44 % aller Geld- und Sachleistungen in Gesundheit und Pflege gehen; davon erhalten niedrige Einkommen 38 %, mittlere 33 % und hohe 29 %. "
  "Am stärksten nach unten wirken die Leistungen bei Arbeitslosigkeit und Sozialhilfe: Davon gehen 83 % an niedrige Einkommen.",
  [("w3",7),("w3",9)])
T("e-prinzip","w3","Finanzierungsprinzipien",
  "Wie soll der Sozialstaat finanziert werden? Zwei Prinzipien stehen sich gegenüber. Nach dem Leistungsfähigkeitsprinzip trägt jede*r zur Finanzierung öffentlicher Leistungen nach der eigenen ökonomischen Leistungsfähigkeit bei: Wer mehr hat, zahlt mehr. "
  "Nach dem Äquivalenzprinzip richtet sich der Beitrag nach dem Vorteil, der aus der Leistung entsteht: Wer mehr bekommt, zahlt mehr. Mit der Finanzierung muss man sich beschäftigen, weil sie mitentscheidet, wer am Ende profitiert und wer belastet wird.",
  [("w3",11),("w4",2),("w3",6)])

# ---------------- Einheit IV ----------------
T("e-progr","w4","Progressiv, proportional, regressiv",
  "Abgaben verteilen unterschiedlich. Progressive Abgaben: Wer mehr Einkommen hat, zahlt auch einen höheren Anteil, etwa die Lohnsteuer in Österreich, bei der der Abzug mit dem Gehalt prozentuell steigt. Nur sie verteilen von reich zu arm um. "
  "Proportionale Abgaben: Die Belastung bleibt unabhängig vom Einkommen gleich hoch, etwa der Beitrag zum Familienlastenausgleichsfonds (FLAF) mit 3,7 % der Bruttolohnsumme. "
  "Regressive Abgaben: Je niedriger das Einkommen, desto größer der Anteil, etwa die Gesundheitspauschale in Deutschland, ein fixer Betrag, der bei kleinem Einkommen prozentuell viel stärker ins Gewicht fällt.",
  [("w4",3),("w4",4),("w4",5),("w4",6)])
T("e-nav","w4","Das Normalarbeitsverhältnis",
  "Das typische unbefristete Normalarbeitsverhältnis ist ein Konzept der männlich dominierten Industriegesellschaft. Es bedeutet Vollzeit (mindestens 36 Stunden), unbefristet und ohne Leih- oder Zeitarbeit, den Status als Arbeitnehmer*in, arbeitsrechtliche Absicherung mit kollektivvertraglicher Bezahlung, entsprechende soziale Absicherung und stabile Arbeitsbeziehungen. "
  "Am Normalarbeitsverhältnis misst man, was als atypisch gilt.",
  [("w4",11)])
T("e-atyp","w4","Atypisierung",
  "Atypisierung ist die Abweichung von der Norm des Normalarbeitsverhältnisses. Sie unterscheidet grundsätzlich nicht nach den Lebensumständen. Erfasst wird sie über die Arbeitskräfteerhebung von Statistik Austria und Verwaltungsdaten; bei neuen Selbständigen ist die Datenlage teils sehr unübersichtlich. "
  "Atypisch beschäftigt sind bei den Unselbständigen Teilzeitbeschäftigte (über und unter der Geringfügigkeitsgrenze), überlassene Arbeitskräfte, befristet Beschäftigte ohne Lehrlinge, freie Dienstnehmer*innen in einer Zwitterstellung, Personen mit All-in-Vereinbarungen und neue Beschäftigungsformen, bei den Selbständigen die neuen Selbständigen. "
  "2025 waren 56,2 % der unselbständig beschäftigten Frauen atypisch beschäftigt, aber nur 22,1 % der Männer. Oft werden Atypisierung und Prekarisierung verwechselt.",
  [("w4",12),("w4",13),("w4",14)])
T("e-teilzeit","w4","Gründe für Teilzeit",
  "Die Gründe für Teilzeit unterscheiden sich stark nach Geschlecht. Bei Frauen ist die Betreuung von Kindern oder pflegebedürftigen Erwachsenen mit 38,4 % der häufigste Grund, bei Männern nur 6,8 %. "
  "Männer arbeiten öfter Teilzeit wegen schulischer oder beruflicher Aus- und Fortbildung (20,4 %). Dass keine Vollzeit gewünscht ist, geben beide Geschlechter ähnlich oft an. Damit zeigt sich: Teilzeit von Frauen hängt eng mit unbezahlter Sorgearbeit zusammen.",
  [("w4",10)])

# ---------------- Einheit V ----------------
T("e-gruende","w5","Gründe für Atypisierung und Prekarisierung",
  "Die Folie nennt fünf Gründe. Die Tertiärisierung der Arbeitswelt: Der Dienstleistungssektor wuchs von 45,3 % der Beschäftigung 1974 auf 73,1 % 2025. Die kontinuierlich steigende Erwerbsbeteiligung von Frauen: von 1,17 Millionen auf 2,14 Millionen erwerbstätige Frauen, ein Plus von 83 %. "
  "Flexibilität als Vorteil für Unternehmen und Beschäftigte, etwa für Auslastungsspitzen oder die Vereinbarkeit von Beruf und Familie. Verstärkter internationaler Wettbewerb, der Kosten und Risiken auf die Arbeitnehmer*innen verschiebt. Und die Individualisierung der Lebensformen.",
  [("w5",1),("w5",2)])
T("e-struktur","w5","Erwerbsstruktur 1970 und 2025",
  "1970 war die Erwerbsstruktur traditionell-konservativ: Männer arbeiteten in Industrie und Handwerk, Landwirtschaft und Transport; Frauen waren oft nicht erwerbstätig oder arbeiteten etwa als Näherinnen, Verkäuferinnen, Reinigungskräfte oder mithelfende Familienangehörige. Die Frauen-Erwerbsbeteiligung war deutlich niedriger, Frauen in Führungspositionen extrem unterrepräsentiert. "
  "2025 arbeiten Männer häufig in technischen Berufen, Handel, Produktion, IT, Logistik und Bau, Frauen vor allem in Sozial- und Gesundheitsberufen, Handel, Büro und Verwaltung, Bildung, Gastronomie und Reinigung. "
  "Die Beschäftigung in der Landwirtschaft schrumpfte seit 1974 stark, jene im Dienstleistungssektor stieg auf 3.288.000 Personen.",
  [("w5",3),("w5",4),("w5",2)])
T("e-indiv","w5","Individualisierung der Lebensformen",
  "Zwischen 1971 und 2021 haben sich die Lebensformen stark verändert. Die Zahl der Alleinlebenden stieg um 134,7 %, die der Paare ohne Kinder um 66,7 % und die der Elternteile in Ein-Eltern-Familien um 62,7 %. "
  "Paare mit Kindern gingen dagegen leicht zurück (minus 2,1 %), die Zahl der Kinder um 10,5 %. Diese Individualisierung ist einer der Gründe für die Atypisierung der Arbeit.",
  [("w5",6)])
T("e-prekaer","w5","Prekarisierung",
  "Prekär heißt schwierig, heikel, misslich. Anders als Atypisierung ist Prekarisierung eine Frage der Lebensumstände: Sie hängt vom Haushaltseinkommen (finanziell), von der Arbeitsplatzsicherheit (sozial) und von privaten Faktoren ab und ist unabhängig vom Normalarbeitsverhältnis. "
  "Statistisch erfasst werden Haushaltseinkommen nur im Rahmen von EU-SILC. Prekarisierung steht in Zusammenhang mit Armut und Ausgrenzung. "
  "Für die Betroffenen bedeutet sie finanzielle Einschränkungen bis zur Armutsgefährdung, geringere Arbeitsplatzsicherheit und zum Teil geringe soziale Absicherung. Für die Gesellschaft bedeutet sie wachsende Ungleichheit, soziale Spannungen und steigenden Reformdruck auf das Sozialsystem.",
  [("w5",7),("w5",8)])
T("e-beispiele","w5","Atypisch oder prekär? Beispiele",
  "Die Folien stellen Fälle zur Diskussion, ohne die Lösung vorzugeben: eine FH-Lektorin, 20 Stunden als freie Dienstnehmerin, deren Mann ein Geschäftsführergehalt bezieht; eine Verkäuferin mit 20 Stunden, alleinerziehend mit zwei Kindern; eine Abteilungsleiterin mit All-in-Vertrag; ein Facharbeiter als Alleinverdiener mit drei Kindern; "
  "eine Langzeitstudierende ohne Beschäftigung, die einen luxuriösen Landsitz geerbt hat; ein ungarischer Wochenpendler als selbständiger Regalbetreuer; eine wohnungslose Augustin-Verkäuferin; ein Pensionist, der gelegentlich als Konsulent arbeitet. "
  "Der Schlüssel: Atypisch hängt an der Form der Beschäftigung, prekär an der gesamten Lebenslage. Eine atypische Beschäftigung muss nicht prekär sein, und auch ein Normalarbeitsverhältnis kann bei niedrigem Haushaltseinkommen prekär werden.",
  [("w5",9),("w5",10),("w5",7)])
T("e-alformen","w5","Formen der Arbeitslosigkeit",
  "Nach den Ursachen unterscheidet man saisonale Arbeitslosigkeit, meist kurzfristig und regelmäßig zu bestimmten Jahreszeiten, konjunkturelle Arbeitslosigkeit, die mittelfristig auftritt, und strukturelle Arbeitslosigkeit, regional oder sektoral, die langfristig ist. "
  "Begrifflich unterscheidet man außerdem Langzeitbeschäftigungslosigkeit ab 1 Jahr Dauer, Langzeitarbeitslosigkeit (bei der eine Kursmaßnahme die Dauer unterbricht) und Jugendarbeitslosigkeit, also die Arbeitslosigkeit der 15- bis 25-Jährigen. "
  "Die Grafik zu Arbeitslosen und offenen Stellen seit 1946 zeigt: Nicht alle, die suchen, finden auch eine Arbeit.",
  [("w5",13),("w5",11),("w5",12)])

# ---------------- Einheit VI ----------------
T("e-alg","w6","Arbeitslosengeld",
  "Das Arbeitslosengeld ist eine Versicherungsleistung nach dem Versicherungsprinzip. Es gebührt 20 bis höchstens 52 Wochen und beträgt 55 % des bisherigen Nettoeinkommens. "
  "Die Zumutbarkeitsregeln schützen in der ersten Zeit: In den ersten 100 Tagen ist eine Vermittlung außerhalb des bisherigen Tätigkeitsbereichs nur zumutbar, wenn sie eine künftige Beschäftigung im bisherigen Beruf nicht wesentlich erschwert (Berufsschutz). "
  "Beim Entgeltschutz gilt eine Stelle als zumutbar, wenn sie in den ersten 120 Tagen mindestens 80 % und danach mindestens 75 % des letzten Entgelts bietet.",
  [("w6",1)])
T("e-nh","w6","Notstandshilfe",
  "Die Notstandshilfe ist ebenfalls eine Versicherungsleistung, hat aber Fürsorgeprinzip-Charakter. Die Bezugsdauer beträgt 52 Wochen, der Antrag ist aber immer wieder erneuerbar, sie ist also praktisch unbeschränkt. Sie beträgt 92 bis 95 % des Arbeitslosengeldes. "
  "Berücksichtigt werden Alter, familiäre und wirtschaftliche Situation, seit der Gesetzesänderung 2017 aber nicht mehr das Einkommen der im gemeinsamen Haushalt lebenden Partner*innen. Einen Berufsschutz gibt es in der Notstandshilfe nicht mehr.",
  [("w6",2)])
T("e-alquote","w6","Arbeitslosenquote national und europäisch",
  "Es gibt zwei Berechnungen. Die österreichische Berechnung des AMS zählt Personen, die beim AMS arbeitslos gemeldet sind, egal ob sie Arbeitslosengeld beziehen, und setzt sie ins Verhältnis zu allen Arbeitslosen plus unselbständig Beschäftigten; 2025 ergab das 7,4 %. "
  "Die europäische Berechnung von EUROSTAT beruht auf dem Mikrozensus: Arbeitslos ist, wer in der letzten Woche nicht mindestens 1 Stunde gearbeitet hat, aktiv einen Arbeitsplatz sucht und innerhalb von 2 Wochen eine Arbeit antreten kann. Bezugsgröße sind alle Erwerbspersonen; 2025 waren das 5,7 %. "
  "Die nationale Quote liegt also höher, weil sie anders zählt und eine kleinere Bezugsgröße hat.",
  [("w6",3),("w6",4)])
T("e-beschalo","w6","Beschäftigung und Arbeitslosigkeit",
  "Ein Anstieg der Beschäftigung führt nicht gleichzeitig zu einem Rückgang der Arbeitslosigkeit. Bei guter Beschäftigungslage drängen zusätzliche Personen auf den Arbeitsmarkt, etwa Frauen, Ältere und Migrant*innen. "
  "Dazu kommen Produktivitätssteigerungen, und auf Vollzeitarbeitsplätze folgen oft Teilzeitarbeitsplätze. Bildung schützt stark: 2023 lag die Arbeitslosenquote bei Menschen mit Pflichtschulabschluss bei 19,6 %, bei Hochschulabschluss bei 2,6 %, insgesamt bei 6,4 %.",
  [("w6",5),("w6",6)])
T("e-bildung","w6","Bildung, Lebenserwartung und Kinder",
  "Bildung hängt auch mit Lebenserwartung zusammen. Ein 35-jähriger Mann mit Pflichtschulabschluss hatte 2024 noch 43,07 Jahre zu erwarten, einer mit Hochschulabschluss 50,04 Jahre; bei Frauen lagen die Werte bei 48,32 und 52,75 Jahren. "
  "Beim Kinderkriegen zeigt sich ebenfalls ein Bildungsunterschied: Frauen mit Pflichtschulabschluss bekamen 2023 im Schnitt 1,53 Kinder, insgesamt waren es 1,32. Das durchschnittliche Fertilitätsalter steigt mit der Bildung von 29,21 auf 33,50 Jahre.",
  [("w6",7),("w6",8)])
T("e-amp","w6","Passive und aktive Arbeitsmarktpolitik",
  "Passive Arbeitsmarktpolitik zahlt Ersatzleistungen aus, also Arbeitslosengeld, Notstandshilfe und Ähnliches. Aktive Arbeitsmarktpolitik bietet Qualifizierungsmaßnahmen, Berufsorientierung und Trainingsprogramme. "
  "Für die Zukunft des Arbeitsmarkts nennt die Folie die Pensionierung der Babyboomer, zunehmenden Qualifizierungsdruck, die Präferenzen jüngerer Beschäftigter, KI und Arbeitskräftemangel bis zur Vollbeschäftigung. Offen bleibt die Grundsatzfrage: Fördern oder Strafen?",
  [("w6",9),("w6",12)])
T("e-arbmarkt","w6","Zweiter und dritter Arbeitsmarkt",
  "Der zweite Arbeitsmarkt wird mit staatlichen Förderungen aus der aktiven Arbeitsmarktpolitik geschaffen. Die Arbeitsplätze sind befristet, sollen arbeitsmarktferne Menschen beschäftigen und schrittweise auf den ersten Arbeitsmarkt vorbereiten. Meist stellen sie gemeinnützige Arbeitgeber wie Vereine oder gemeindenahe Einrichtungen zur Verfügung, etwa Transitarbeitsplätze in sozialen Integrationsunternehmen. "
  "Der dritte Arbeitsmarkt, auch Ersatzarbeitsmarkt, bietet dauerhaft geförderte Arbeitsplätze in einem geschützten Bereich für Menschen, die am regulären Arbeitsmarkt keine Chance haben, etwa geschützte Werkstätten für Menschen mit Behinderungen.",
  [("w6",10),("w6",11)])

# ---------------- Einheit VII ----------------
T("e-spart","w7","Was Sozialpartnerschaft ist",
  "Die österreichische Wirtschafts- und Sozialpartnerschaft ist ein System der wirtschafts- und sozialpolitischen Zusammenarbeit zwischen den Interessenverbänden der Arbeitgeber und Arbeitnehmer untereinander und mit der Regierung. "
  "Auf Bundesebene gehören vier Verbände dazu: auf Arbeitgeberseite die Wirtschaftskammer Österreich (WKÖ) und die Landwirtschaftskammer Österreich (LKÖ), auf Arbeitnehmerseite die Bundesarbeitskammer (BAK) und der Österreichische Gewerkschaftsbund (ÖGB). "
  "Die Zusammenarbeit ist freiwillig und braucht darum hohes wechselseitiges Vertrauen. Das Konzept: Durch koordiniertes Vorgehen der großen gesellschaftlichen Gruppen werden die Ziele der Politik besser erreicht als durch Konflikte. Sie ist Instrument der Mitbestimmung und Problemlösung, ihr Kernstück ist die Einkommenspolitik.",
  [("w7",1),("w7",2),("w7",3)])
T("e-spaufg","w7","Aufgaben der Sozialpartner",
  "Die wichtigste Aufgabe sind die Kollektivverträge, die für über 98 Prozent der Arbeitnehmer*innen gelten. Sie regeln Mindestlöhne, Lehrlingsentschädigung, Vorrückungen, Urlaubs- und Weihnachtsgeld sowie Zuschläge für Überstunden und Nachtarbeit. "
  "Dazu kommt die duale Berufsbildung, also die Lehre: Rahmenbedingungen, Modernisierung und neue Lehrberufe, Lehrabschlussprüfungen. "
  "Außerdem gestalten die Sozialpartner Politik mit: bei der Gesetzgebung, in der Verwaltung durch Kommissionen und Beiräte (etwa beim AMS), in der Gerichtsbarkeit durch Vorschläge für Laienrichter*innen bei Arbeits- und Sozialgerichten und in der Sozialversicherung durch Vertreter*innen in Pensions-, Kranken- und Unfallversicherung.",
  [("w7",4),("w7",5)])
T("e-ak","w7","Die Arbeiterkammer",
  "Die Bundesarbeitskammer hat 3,736.000 Mitglieder und 2.700 Expert*innen. Die AK unterstützt ihre Mitglieder in vielen Lebenslagen mit Beratungen und Services, etwa zu Arbeitsrecht, Konsumentenschutz, Steuer, Pension, Wohnen, Pflegegeld oder Mutterschutz und Karenz. "
  "Ihre politischen Themen sind unter anderem Verteilungsgerechtigkeit, faire Einkommen und gute Arbeitsbedingungen, leistbares Wohnen, Aus- und Weiterbildung, Vereinbarkeit von Beruf und Familie, die ökosoziale Transformation der Arbeitswelt und ein soziales Europa.",
  [("w7",6),("w7",7),("w7",9)])
T("e-akoegb","w7","AK und ÖGB: Arbeitsteilung",
  "AK und ÖGB arbeiten zusammen, teilen sich aber die Aufgaben. Die AK macht Rechtsberatung, Rechtsschutz und Konsumentenschutz, sammelt und bereitet Informationen auf, vertritt Interessen vor allem gegenüber staatlichen Institutionen, hat gesetzliche Mitgliedschaft und einen Expert*innenstab. "
  "Der ÖGB verhandelt Lohn- und Gehaltsabschlüsse und Kollektivverträge, unterstützt und betreut die Betriebsräte, vertritt Interessen vor allem gegenüber Betrieb und Branche, hat freiwillige Mitgliedschaft und ist eine Kampforganisation.",
  [("w7",10)])
T("e-spumfeld","w7","Sozialpartnerschaft unter Druck",
  "Die Sozialpartnerschaft ist durch Rechtspopulismus und Neoliberalismus bedroht. Ihr innerer Zusammenhalt hängt davon ab, ob sie Kompromisse nach innen und außen durchtragen kann. "
  "Das Umfeld hat sich verändert: neue Konkurrenz der Expert*innen, Machtverschiebung innerhalb der Sozialpartnerschaft, Entscheidungen fallen verstärkt auf EU- statt auf nationaler Ebene, dazu Flexibilisierung der Arbeitswelt, Globalisierung und Digitalisierung.",
  [("w7",3),("w7",11)])

# ---------------- Einheit IX und X ----------------
T("e-armut","w9","Absolute und relative Armut",
  "Absolute Armut heißt, Probleme zu haben, das Überleben zu sichern, etwa durch Hunger; sie ist vom sozialen Umfeld der Betroffenen unabhängig. Relative Armut heißt, ein Mindestmaß an gesellschaftlicher Teilhabe nicht zu erreichen; sie hängt vom sozialen Umfeld ab, etwa als Anteil am Medianeinkommen. "
  "Die Folie macht den Unterschied an einem Betrag fest: 800 Euro pro Person können absolute Armut in Österreich verhindern, relative Armut aber nicht.",
  [("w9",3)])
T("e-messen","w9","Armut messen mit EU-SILC",
  "Armut wird durch den Vergleich von Haushaltseinkommen gemessen, mit der Erhebung EU-SILC. Die Armutsgrenze liegt bei 1.827 Euro im Monat für Alleinstehende, für eine zweite erwachsene Person kommen 50 % dazu, pro Kind 30 %. "
  "1.441.000 Menschen, das sind 15,9 %, gelten als armutsgefährdet (Einkommensarmut), davon 360.000 Kinder. 261.000 davon gelten als erheblich materiell und sozial benachteiligt, 361.000 sind trotz Erwerbstätigkeit armutsgefährdet (working poor), das sind 8,9 % der Erwerbstätigen. "
  "Die Grenze sagt aber nichts darüber aus, ob sich die notwendigen Ausgaben damit ausgehen.",
  [("w9",4)])
T("e-risiko","w9","Wer armutsgefährdet ist",
  "Laut EU-SILC 2024 sind manche Gruppen weit über dem Durchschnitt von 14,3 % armutsgefährdet. Am höchsten ist das Risiko bei Menschen mit ausländischer Staatsbürgerschaft außerhalb von EU und EFTA (43 %), bei Arbeitslosen (42 %), Ein-Eltern-Haushalten (36 %) und Menschen, die aus gesundheitlichen Gründen nicht erwerbstätig sind (35 %). "
  "Auch Single-Frauen mit Pension (32 %), Paare mit mindestens 3 Kindern (30 %) und Menschen im Gemeindebau sind stark betroffen. Paare ohne Kinder haben mit 6 % das niedrigste Risiko.",
  [("w9",5)])
T("e-refbudget","w9","Referenzbudgets oder EU-SILC?",
  "EU-SILC dient dazu, die Einkommensverteilung zu erheben, misst das vorhandene Haushaltseinkommen und liefert statistische Daten für politische Entscheidungen, sagt aber nichts über die leistbaren Ausgaben. "
  "Referenzbudgets der Schuldenberatung sind eine Orientierungshilfe für Schuldner*innen. Sie beziffern die notwendigen Ausgaben, also was allen zum Leben zur Verfügung stehen sollte, quantifizieren aber nicht, wie viele Menschen betroffen sind. "
  "Der Vergleich zeigt, dass die existenzsichernden Leistungen wie Notstandshilfe, Sozialhilfe und Ausgleichszulage unter der Armutsgefährdungsschwelle und unter dem Referenzbudget liegen.",
  [("w9",6),("w9",7),("w9",8)])
T("e-existenz","w9","Existenzsicherung in Österreich",
  "Die Existenzsicherung hat in Österreich mehrere Ebenen: bei Leistungsanspruch aus der Arbeitslosenversicherung, bei Leistungsanspruch aus der Pensionsversicherung (mit der Ausgleichszulage) und darunter die Sozialhilfe als letztes soziales Netz, die Armut lindern soll. "
  "Die Ausgleichszulage wird 14-mal im Jahr ausgezahlt, die Sozialhilfe höchstens 12-mal.",
  [("w9",11),("w9",8),("w9",13)])
T("e-wozush","w9","Wozu Sozialhilfe?",
  "Die Folie nennt vier Gründe. Sie lindert Armut als letztes soziales Netz. Sie verhindert Armutskarrieren von Kindern, denn Armut wird vererbt: Aus armen Kindern werden arme Erwachsene. "
  "Sie kurbelt den Wirtschaftskreislauf an, weil existenzsichernde Leistungen die Inlandsnachfrage stärken; Sozialhilfe fließt praktisch zur Gänze in den Kreislauf zurück. "
  "Und sie verringert Lohndruck, denn Druck auf Arbeitslose wird zu Druck auf Beschäftigte: Gemeinnützige Arbeit ohne Kollektivvertrag in der Sozialhilfe schafft Konkurrenz, und Lohndruck führt zu einem Unterbietungswettbewerb im Niedriglohnsektor.",
  [("w9",12)])
T("e-sh","w9","Sozialhilfe: Was ist das?",
  "Die Sozialhilfe ist das letzte soziale Netz und soll vor Armut schützen. Sie wird nur gewährt, wenn keine oder ungenügende andere Ansprüche bestehen, ist also subsidiär. Sie ist als bundesweite Maximalleistung konzipiert und als Pauschalleistung aufgebaut: 60 % für den Lebensunterhalt, 40 % für Wohnen. "
  "Die Höhe ist an die Ausgleichszulage angelehnt (2026 rund 1.230 Euro netto), wird aber höchstens 12-mal im Jahr ausgezahlt, die Ausgleichszulage 14-mal. Sie wurde als Nachfolgeregelung der Bedarfsorientierten Mindestsicherung konzipiert.",
  [("w9",13)])
T("e-shfakten","w9","Fakten zur Sozialhilfe",
  "Im Durchschnitt beziehen 206.000 Personen in Österreich Sozialhilfe oder Mindestsicherung, davon 149.000 in Wien; seit 2017 ging die Zahl um 14 % zurück. In Wien sind 82 % Aufstocker*innen, die zusätzlich zu Arbeitseinkommen oder AMS-Leistungen beziehen. Asylwerber*innen haben keinen Anspruch. "
  "Nur rund ein Drittel der Bezieher*innen ist arbeitslos und arbeitsfähig (36 %); 8 % arbeiten bereits. Die übrigen stehen dem Arbeitsmarkt nicht zur Verfügung, weil sie Kinder oder Jugendliche, Pensionist*innen, krank oder mit Kleinkindbetreuung beschäftigt sind. "
  "Und die Sozialhilfe ist nicht teuer: Sie macht nur 0,82 % der gesamten Sozialausgaben aus.",
  [("w9",15),("w9",23),("w9",24)])
T("e-shneu","w9","Sozialhilfe NEU 2026",
  "Die Verhandlungen zur neuen Sozialhilfe stehen unter Reformdruck; es gibt keine progressive Mehrheit, und trotz Harmonisierungsversuchen bleiben enorme Unterschiede zwischen den Bundesländern. Gefordert wird auch eine Schlechterstellung von Menschen mit Migrationshintergrund. "
  "Die Änderungen bauen auf dem Sozialhilfegrundsatzgesetz von 2019 auf, das schon viele kritisierte Verschlechterungen enthielt, vor allem für Paare und WGs. Der Wohnkostenanteil am Richtsatz bleibt hoch (40 %) und muss nachgewiesen werden; was darüber hinausgeht, bleibt den Ländern überlassen. "
  "Bei den Kinderrichtsätzen kommt ein Korridor mit scharf abfallender Untergrenze pro Kind, nach dem Modell Niederösterreich und Oberösterreich, und eine Vereinheitlichung nach unten bei Familien mit 5 oder mehr Kindern. Die im Regierungsprogramm vorgesehene Kindergrundsicherung wird nicht umgesetzt.",
  [("w9",16),("w9",17),("w9",19)])
T("e-shbeh","w9","Sozialhilfe NEU: Menschen mit Behinderung und Eltern",
  "Für Menschen mit Behinderung gibt es wichtige Verbesserungen: keine Verfolgung von Unterhalt gegenüber den Eltern ab 25 Jahren, ein doppelter Vermögensfreibetrag und keine Anrechnung von Pflegegeld, auch nicht bei der pflegenden Person. "
  "Für Alleinerziehende wird ein Zuschlag verpflichtend, den bisher alle Bundesländer außer Burgenland, Tirol und Wien hatten. "
  "Dagegen gilt die Arbeitspflicht für Eltern schon ab dem 2. Geburtstag des Kindes statt bisher ab dem 3., sofern Kinderbetreuung zur Verfügung steht; die Folie sieht darin Probleme für die Praxis.",
  [("w9",20)])
T("e-sharbeit","w9","Sozialhilfe NEU: Arbeitsfähige",
  "Schon bisher gab es eine Arbeitspflicht mit Leistungskürzungen. Neu drohen Entfall der Leistung, Rückzahlung und Verwaltungsstrafen. Statt Höchstsätzen gibt es Fixsätze, aber stark reduziert durch ein strenges 3-stufiges Regime für Arbeitsfähige. "
  "Um höhere Sätze zu erreichen, müssen Betroffene dauerhaft an Integrations- und Arbeitsmarktmaßnahmen von ÖIF oder AMS teilnehmen, etwa Deutschkursen und Trainings; der Zuschlag zur ersten Stufe kommt erst nach 4 Monaten Teilnahme. Angebote zur Anerkennung mitgebrachter Qualifikationen sind nicht vorgesehen. "
  "Die volle Höhe gibt es erst nach vollversicherter Erwerbstätigkeit wie für einen Anspruch auf Arbeitslosengeld: 13 Wochen unter 25 Jahren, 26 Wochen ab 25. Nach der 3-jährigen Integrationsphase bleiben nur Härtefallregelungen der Länder.",
  [("w9",21),("w9",22)])
T("e-bekaempf","w9","Armutsbekämpfung: Was zu tun ist",
  "Politik, die erst eingreift, wenn Armut bereits besteht, greift jedenfalls zu kurz. Notwendig sind Eingriffe in die Primärverteilung, also die Arbeitseinkommen: ein existenzsicherndes Lohnniveau, Regeln für den Wettbewerb und Infrastruktur, etwa ein durchlässiges Bildungssystem. "
  "Dazu braucht es eine ausgleichende Sekundärverteilung mit angemessener Finanzierung: Sachleistungen für gesellschaftliche Teilhabe, etwa kostenlose Kinderbetreuung, und Transferleistungen gegen wirtschaftliche Risiken, etwa die Arbeitslosenversicherung. "
  "Vor allem braucht es das Bewusstsein, dass Armut ein gesellschaftliches Problem ist und kein individuelles.",
  [("w9",25),("w9",26)])

# ---------------- Prüfungstexte ----------------
T("e-txt-aktiv","wt","Pflichttext: Soziale Arbeit im Aktivierungsstaat (Bettinger 2010)",
  "Der Text beschreibt das Verhältnis von Sozialpolitik und Sozialer Arbeit als konstitutives, aber von Macht- und Steuerungsverhältnissen geprägtes Bindeglied und zeichnet den Wandel vom fordistisch-keynesianischen Wohlfahrtsstaat zum neoliberalen Aktivierungsstaat nach. "
  "Im neuen Regierungsmodus (Gouvernementalität) wirkt Herrschaft nicht mehr nur durch äußeren Zwang, sondern über die Anleitung zur Selbstführung: Das Individuum wird als ökonomisch und moralisch eigenverantwortliches Subjekt angerufen, das sich laufend an die Verwertbarkeit am Arbeitsmarkt anpassen muss. "
  "Soziale Arbeit läuft Gefahr, zur Aktivierungspädagogik zu verkommen: Sie verpflichtet Adressat*innen zur Selbstregulierung, statt Bedürfnisse und gesellschaftliche Ursachen von Not zu bearbeiten. Wer sich entzieht, wird als unwillig oder abweichend konstruiert und über mediale Kampagnen kriminalisiert. "
  "Der Text fordert eine politische Soziale Arbeit, die Machtverhältnisse skandalisiert.",
  [("wp",1)])
T("e-txt-fach","wt","Pflichttext: Fachkräfte der Sozialen Arbeit (Pollak 2022)",
  "Der Text untersucht die Rahmenbedingungen Sozialer Arbeit in Österreich. Fachkräfte arbeiten meist als Frontline-Worker an der Schnittstelle von Institutionen und Adressat*innen. Die Profession hat ein ethisches Selbstmandat als Menschenrechtsprofession, steht aber im Spannungsfeld eines Mehrfachmandats zwischen Staat und Träger, Adressat*innen und Berufsethik. "
  "Fünf Problembereiche: die Ausbildungsspaltung zwischen Sozialarbeit (FH) und Sozialpädagogik (schulisch bis universitär), der fehlende Berufsschutz (Stand 2022), fehlende verbindliche Qualitätsstandards, prekäre Beschäftigungs- und Förderbedingungen mit kurzen Förderzeiträumen und unbezahlten Pflichtpraktika sowie Überlastung und Branchenflucht. "
  "Seit Mai 2024 schützt das Sozialarbeits-Bezeichnungsgesetz (SozBezG) die Bezeichnungen Sozialarbeiter*in und Sozialpädagog*in; ein umfassendes Berufsausübungs- oder Qualitätsgesetz ist es aber nicht.",
  [("wp",2)])
T("e-txt-mitleid","wt","Pflichttext: Die neue Mitleidsökonomie (Kessl u. a. 2015)",
  "Seit Ende der 1990er-Jahre etabliert sich mit Tafeln, Kleiderkammern und Sozialkaufhäusern ein sekundäres Verteilungssystem für überschüssige Elementargüter. Das markiert den Wandel von staatlicher Armutsbekämpfung zu zivilgesellschaftlicher Armutslinderung. "
  "Im Wohlfahrtsmix greifen drei Sphären ineinander: Die Zivilgesellschaft bringt Ehrenamt und Philanthropie, erzeugt aber asymmetrische Reziprozität, weil die milde Gabe zur Dankbarkeit verpflichtet statt einen Rechtsanspruch zu geben. Der Markt verwertet Überproduktion, Unternehmen sparen Entsorgungskosten und gewinnen Steuervorteile und Image. Der Staat fördert steuerlich und über Beschäftigungsmaßnahmen, Jobcenter verweisen faktisch auf Tafeln. "
  "Kernkritik: Gabe statt Rechtsanspruch. Die Mitleidsökonomie mildert akute Not, bekämpft aber keine strukturellen Ursachen und entbindet den Wohlfahrtsstaat schrittweise von seiner Verantwortung für die Existenzsicherung.",
  [("wp",2),("wp",3)])
T("e-txt-miss","wt","Pflichttext: Diskurse zum Missbrauch von Sozialleistungen (Knecht 2025)",
  "Der Text untersucht, wie Missbrauchsdiskurse wie soziale Hängematte, Totalverweigerer oder Sozialtourismus in Politik und Medien immer wiederkehren. Die Diskreditierung Armutsbetroffener als unwürdige Arme erfüllt gesellschaftliche Funktionen: Sie dient als Reservearmee zur Lohnsenkung, stabilisiert Normen durch Abschreckung und legitimiert die soziale Hierarchie, indem Armut auf individuelles Versagen zurückgeführt wird. "
  "Tatsächlicher Leistungsmissbrauch ist empirisch verschwindend gering. In der Praxis dominiert Non-Take-Up, die Nichtinanspruchnahme zustehender Leistungen aus Scham, wegen Komplexität oder aus Angst vor Stigmatisierung, oft 30 bis 50 %. "
  "Dass Sozialhilfebezieher*innen skandalisiert, gravierender Steuerbetrug aber verharmlost wird, verweist auf strukturellen Klassismus. Lösungsansätze: Aufklärung über reale Daten, Abbau von Zugangsbarrieren, Entstigmatisierung.",
  [("wp",3),("wp",4)])

# ================= Kernfragen =================
OPEN(1,"Einheit II","Was bedeutet Sozialpolitik? Nenne Definitionen und Kernaufgaben.","Ökonomische Sicherung, Korrektur von Marktergebnissen, Verbesserung der Lebensbedingungen; was genau, entscheidet der gesellschaftliche Konsens.",
 [("Politik der ökonomischen Sicherung, vor allem als Versicherungs- bzw. Risikoschutzkonzeption.",[("w2",7)]),
  ("Sie korrigiert Marktergebnisse und bringt sie mit gesellschaftspolitischen Zielen in Einklang (sekundäre Einkommensverteilung).",[("w2",7)]),
  ("Summe der Bemühungen, die Arbeits- und Lebensbedingungen durch öffentliche Maßnahmen zu verbessern, besonders für benachteiligte Gruppen.",[("w2",8)]),
  ("Kernaufgaben: Absicherung von Risiken, Korrektur von Marktergebnissen und Ausgleich, Chancengerechtigkeit.",[("w2",9)]),
  ("Ob Schutz der Schwachen oder Missbrauchsvermeidung, ob nur nicht verhungern oder teilhaben: immer eine Frage des gesellschaftlichen Konsenses.",[("w2",9)])],"w2")
OPEN(2,"Einheit II","Was ist gerecht? Beschreibe die vier Grundprinzipien.","Leistung, Bedarf, Gleichheit, Status; meist alle zugleich, unterschiedlich gewichtet.",
 [("Was gerecht ist, hängt von persönlichen Normen und Werten ab.",[("w2",10)]),
  ("Leistungsprinzip: Wer hart arbeitet, soll mehr verdienen; de facto die Grundnorm der Leistungsgesellschaft.",[("w2",10)]),
  ("Bedarfsprinzip: Arme und Bedürftige werden unterstützt, unabhängig davon, was sie zurückgeben.",[("w2",10)]),
  ("Gleichheitsprinzip: Einkommen und Vermögen sollen gleichmäßig auf alle verteilt sein.",[("w2",10)]),
  ("Statusprinzip: Privilegien für Menschen aus Familien mit hoher gesellschaftlicher Stellung.",[("w2",10)]),
  ("In der Regel sind alle Elemente vorhanden, mit unterschiedlich starker Betonung.",[("w2",10)])],"w2")
OPEN(3,"Einheit II","Wie hat sich der Sozialstaat vom Fordismus zum aktivierenden Sozialstaat gewandelt, und was bedeutet das für die Soziale Arbeit?","Klassenkompromiss und Ausbau, dann Standortkonkurrenz und Aktivierung; Soziale Arbeit droht Aktivierungspädagogik zu werden.",
 [("Fordismus: Stabilität und Klassenkompromiss, Ausbau des Sozialstaats und Professionalisierung, ausgerichtet an der Normalbiographie.",[("w2",1)]),
  ("Systemkrise der 1970er: Standortkonkurrenz, Sozialstaat als Wettbewerbsnachteil, Ungleichheit als Systemnotwendigkeit.",[("w2",1)]),
  ("Aktivierender Staat: Flexibilität, Aktivität, ökonomische und moralische Verantwortung der Einzelnen gegenüber der Gesellschaft.",[("w2",2)]),
  ("Regieren über Selbstführung: Menschen sollen sich selbst laufend an die Verwertbarkeit am Arbeitsmarkt anpassen.",[("wp",1)]),
  ("Soziale Arbeit droht zur aktivierungspädagogischen Akteurin für das Wachstum des Systems zu werden, nicht für die Betroffenen.",[("w2",2),("wp",1)]),
  ("Wer sich entzieht, wird sanktioniert, als unwillig konstruiert und kriminalisiert.",[("w2",2),("wp",1)]),
  ("Gefordert ist eine politische Soziale Arbeit, die Machtverhältnisse skandalisiert.",[("wp",1)])],"w2")
OPEN(4,"Pflichttexte","Wo liegen die zentralen Herausforderungen im Feld der Sozialen Arbeit in Österreich?","Mehrfachmandat und fünf Problembereiche; seit 2024 Bezeichnungsschutz.",
 [("Fachkräfte arbeiten als Frontline-Worker an der Schnittstelle zwischen Institutionen und Adressat*innen.",[("wp",2)]),
  ("Mehrfachmandat: Staat und Träger, Adressat*innen und Berufsethik als Menschenrechtsprofession.",[("wp",2)]),
  ("Ausbildungsspaltung zwischen Sozialarbeit (FH) und Sozialpädagogik.",[("wp",2)]),
  ("Fehlender Berufsschutz und fehlende verbindliche Qualitätsstandards.",[("wp",2)]),
  ("Prekäre Beschäftigungs- und Förderbedingungen: fragmentierte Kollektivverträge, kurze Förderzeiträume, unbezahlte Pflichtpraktika.",[("wp",2)]),
  ("Überlastung und Branchenflucht, Burnout.",[("wp",2)]),
  ("Seit Mai 2024 schützt das SozBezG die Berufsbezeichnungen, ist aber kein umfassendes Berufsgesetz.",[("wp",2)])],"wt")
OPEN(5,"Einheit II","Was bedeutet Ungleichheit, und wie ungleich sind Einkommen und Vermögen in Österreich verteilt?","Vermögen extrem ungleich, Einkommen durch den Sozialstaat stark ausgeglichen.",
 [("Zu unterscheiden sind Einkommensungleichheit und Vermögensungleichheit.",[("w2",6)]),
  ("Vermögen sind extrem ungleich verteilt: 10 % besitzen zwei Drittel, das reichste Prozent 39 %, die ärmere Hälfte 3 %.",[("w2",11),("w2",13)]),
  ("Vermögen wachsen viel schneller als Einkommen aus Arbeit.",[("w2",11)]),
  ("Vermögen zu besteuern wäre ökonomisch vernünftig, aber es gibt keine politischen Mehrheiten dafür.",[("w2",11)]),
  ("Die Allgemeinheit lässt sich von Vermögenden einspannen, etwa mit der Debatte um Omas Sparbuch.",[("w2",11)]),
  ("Einkommen der reichsten 10 % ist 30-mal so hoch wie das der ärmsten 10 %, nach Umverteilung nur das 6-fache.",[("w2",12)])],"w2")
OPEN(6,"Einheit III und IV","Wie verteilt der Sozialstaat um, und nach welchen Prinzipien kann er sich finanzieren?","Umverteilung über Ausgaben, Leistungsfähigkeit oder Äquivalenz, progressive bis regressive Abgaben.",
 [("Umverteilung in viele Richtungen: von jung zu alt, von kinderlos zu kinderreich, von reich zu arm oder umgekehrt.",[("w3",7)]),
  ("Umverteilt werden kann über Einnahmen (Steuern, Beiträge, Gebühren) oder Ausgaben (Leistungen).",[("w3",7)]),
  ("In Österreich wird fast ausschließlich über die Staatsausgaben umverteilt.",[("w3",7)]),
  ("Leistungsfähigkeitsprinzip: Beitrag nach der ökonomischen Leistungsfähigkeit.",[("w3",11)]),
  ("Äquivalenzprinzip: Beitrag nach dem Vorteil aus der Leistung.",[("w3",11)]),
  ("Progressive Abgaben wie die Lohnsteuer verteilen von reich zu arm, proportionale wie der FLAF-Beitrag belasten gleich, regressive wie eine Pauschale treffen niedrige Einkommen stärker.",[("w4",4),("w4",5),("w4",6)])],"w3")
OPEN(7,"Einheit III","Welche Instrumente hat die Konjunkturpolitik, und was ist antizyklisch und prozyklisch?","Fiskal- und Geldpolitik; gegensteuern oder verstärken.",
 [("Fiskalpolitik: Lenkung über Einnahmen (Steuern, Beiträge) und Ausgaben (etwa sozialpolitische Maßnahmen).",[("w3",4)]),
  ("Geldpolitik: Lenkung über die Anreize zu sparen oder zu investieren.",[("w3",4)]),
  ("Antizyklisch: wirkt einer Entwicklung wie Rezession oder Boom entgegen.",[("w3",5)]),
  ("Prozyklisch: verfestigt die Entwicklung, etwa Sparen in der Krise, Steuersenken in der Hochkonjunktur, verzögerte Maßnahmen.",[("w3",5)])],"w3")
OPEN(8,"Einheit IV und V","Was ist das Normalarbeitsverhältnis, was Atypisierung, und warum nimmt sie zu?","Vollzeit, unbefristet, abgesichert; Abweichung davon ist atypisch; fünf Gründe.",
 [("Normalarbeitsverhältnis: Vollzeit, unbefristet, Arbeitnehmer*innenstatus, kollektivvertragliche Bezahlung, soziale Absicherung, stabile Arbeitsbeziehungen.",[("w4",11)]),
  ("Konzept der männlich dominierten Industriegesellschaft.",[("w4",11)]),
  ("Atypisierung: Abweichung von dieser Norm, unabhängig von den Lebensumständen.",[("w4",12)]),
  ("Formen: Teilzeit, geringfügig, Leiharbeit, befristet, freie Dienstverträge, All-in, neue Selbständige.",[("w4",13)]),
  ("Frauen sind viel häufiger atypisch beschäftigt als Männer (2025: 56,2 % zu 22,1 %).",[("w4",14)]),
  ("Gründe: Tertiärisierung, steigende Frauenerwerbsbeteiligung, Flexibilität, internationaler Wettbewerb, Individualisierung der Lebensformen.",[("w5",1)])],"w4")
OPEN(9,"Einheit V","Wie unterscheiden sich Atypisierung und Prekarisierung, und was bedeutet Prekarisierung für Betroffene und Gesellschaft?","Atypisch = Form der Arbeit, prekär = Lebenslage.",
 [("Prekarisierung ist eine Frage der Lebensumstände, unabhängig vom Normalarbeitsverhältnis.",[("w5",7)]),
  ("Sie hängt ab von Haushaltseinkommen (finanziell), Arbeitsplatzsicherheit (sozial) und privaten Faktoren.",[("w5",7)]),
  ("Statistisch nur über EU-SILC erfasst, steht in Zusammenhang mit Armut und Ausgrenzung.",[("w5",7)]),
  ("Für Betroffene: finanzielle Einschränkungen bis Armutsgefährdung, weniger Arbeitsplatzsicherheit, zum Teil geringe soziale Absicherung.",[("w5",8)]),
  ("Für die Gesellschaft: wachsende Ungleichheit, soziale Spannungen, Reformdruck auf das Sozialsystem.",[("w5",8)])],"w5")
OPEN(10,"Einheit V und VI","Welche Formen der Arbeitslosigkeit gibt es, und wie wird die Arbeitslosenquote gemessen?","Saisonal, konjunkturell, strukturell; AMS zählt Gemeldete, EUROSTAT fragt nach.",
 [("Saisonal (kurzfristig, regelmäßig), konjunkturell (mittelfristig), strukturell (regional oder sektoral, langfristig).",[("w5",13)]),
  ("Langzeitbeschäftigungslosigkeit ab 1 Jahr, Jugendarbeitslosigkeit bei 15- bis 25-Jährigen.",[("w5",13)]),
  ("National (AMS): beim AMS arbeitslos Gemeldete, Anteil an Arbeitslosen plus unselbständig Beschäftigten.",[("w6",3)]),
  ("Europäisch (EUROSTAT): nicht mindestens 1 Stunde gearbeitet, aktiv suchend, binnen 2 Wochen verfügbar; Anteil an allen Erwerbspersonen.",[("w6",3)]),
  ("Mehr Beschäftigung senkt nicht automatisch die Arbeitslosigkeit, weil zusätzliche Gruppen auf den Arbeitsmarkt drängen.",[("w6",5)])],"w6")
OPEN(11,"Einheit VI","Beschreibe Arbeitslosengeld, Notstandshilfe und die Formen der Arbeitsmarktpolitik.","Versicherungsleistungen mit Zumutbarkeitsschutz; passiv, aktiv, zweiter und dritter Arbeitsmarkt.",
 [("Arbeitslosengeld: Versicherungsleistung, 20 bis 52 Wochen, 55 % des Nettoeinkommens.",[("w6",1)]),
  ("Berufsschutz in den ersten 100 Tagen, Entgeltschutz: in den ersten 120 Tagen mindestens 80 %, danach 75 % des letzten Entgelts.",[("w6",1)]),
  ("Notstandshilfe: Versicherungsleistung mit Fürsorgecharakter, 92 bis 95 % des Arbeitslosengeldes, immer wieder verlängerbar, kein Berufsschutz.",[("w6",2)]),
  ("Seit 2017 zählt das Partnereinkommen bei der Notstandshilfe nicht mehr.",[("w6",2)]),
  ("Passive Arbeitsmarktpolitik zahlt Ersatzleistungen, aktive bietet Qualifizierung, Berufsorientierung, Training.",[("w6",9)]),
  ("Zweiter Arbeitsmarkt: befristete, geförderte Plätze zur Vorbereitung auf den ersten; dritter Arbeitsmarkt: dauerhaft geförderte, geschützte Plätze.",[("w6",10),("w6",11)])],"w6")
OPEN(12,"Einheit VII","Was ist die Sozialpartnerschaft, wer gehört dazu, und welche Aufgaben hat sie?","Freiwillige Zusammenarbeit von vier Verbänden mit der Regierung; Kollektivverträge als Kern.",
 [("System der wirtschafts- und sozialpolitischen Zusammenarbeit der Interessenverbände untereinander und mit der Regierung.",[("w7",1)]),
  ("Vier Verbände: WKÖ und LKÖ auf Arbeitgeberseite, BAK und ÖGB auf Arbeitnehmerseite.",[("w7",2)]),
  ("Freiwillig, braucht Vertrauen; koordiniertes Vorgehen statt Konflikt, Kernstück Einkommenspolitik.",[("w7",3)]),
  ("Kollektivverträge für über 98 % der Arbeitnehmer*innen, dazu die duale Berufsbildung.",[("w7",4)]),
  ("Mitgestaltung von Gesetzgebung, Verwaltung, Gerichtsbarkeit (Laienrichter*innen) und Sozialversicherung.",[("w7",5)]),
  ("Arbeitsteilung: AK mit gesetzlicher Mitgliedschaft, Beratung und Expertise gegenüber dem Staat; ÖGB freiwillig, Kollektivverträge, Betriebsräte, Kampforganisation.",[("w7",10)]),
  ("Bedroht durch Rechtspopulismus und Neoliberalismus, EU-Ebene, Flexibilisierung, Globalisierung, Digitalisierung.",[("w7",3),("w7",11)])],"w7")
OPEN(13,"Einheit IX und X","Was ist Armut, und wie wird sie gemessen?","Absolut oder relativ; EU-SILC misst Einkommen, Referenzbudgets messen Ausgaben.",
 [("Absolute Armut: Überleben ist gefährdet, unabhängig vom sozialen Umfeld.",[("w9",3)]),
  ("Relative Armut: Mindestmaß an gesellschaftlicher Teilhabe nicht erreicht, abhängig vom Umfeld, etwa vom Medianeinkommen.",[("w9",3)]),
  ("EU-SILC vergleicht Haushaltseinkommen; Schwelle für Alleinstehende, plus 50 % für eine zweite erwachsene Person, plus 30 % pro Kind.",[("w9",4)]),
  ("15,9 % sind armutsgefährdet; auch Erwerbstätige (working poor).",[("w9",4)]),
  ("Die Schwelle sagt nichts darüber, ob sich die notwendigen Ausgaben ausgehen.",[("w9",4)]),
  ("Referenzbudgets geben notwendige Ausgaben an, quantifizieren aber nicht, wie viele betroffen sind.",[("w9",6)])],"w9")
OPEN(14,"Einheit IX und X","Wozu braucht es die Sozialhilfe, und wie ist sie aufgebaut?","Letztes Netz, gegen vererbte Armut, für Nachfrage und gegen Lohndruck; subsidiär, pauschal, maximal.",
 [("Letztes soziales Netz, lindert Armut.",[("w9",12),("w9",13)]),
  ("Verhindert Armutskarrieren von Kindern, weil Armut vererbt wird.",[("w9",12)]),
  ("Stärkt die Inlandsnachfrage, fließt praktisch zur Gänze in den Wirtschaftskreislauf zurück.",[("w9",12)]),
  ("Verringert Lohndruck: Druck auf Arbeitslose wird zu Druck auf Beschäftigte.",[("w9",12)]),
  ("Subsidiär, als bundesweite Maximalleistung konzipiert, pauschal 60 % Lebensunterhalt und 40 % Wohnen, höchstens 12-mal im Jahr.",[("w9",13)]),
  ("Nur rund ein Drittel der Bezieher*innen ist arbeitslos und arbeitsfähig; die Ausgaben sind 0,82 % der Sozialausgaben.",[("w9",23),("w9",24)])],"w9")
OPEN(15,"Einheit IX und X","Was ändert sich mit der Sozialhilfe NEU 2026?","Kinderkorridor, Verbesserungen bei Behinderung, strenges Stufenregime für Arbeitsfähige.",
 [("Basis bleibt das Sozialhilfegrundsatzgesetz 2019 mit Verschlechterungen vor allem für Paare und WGs.",[("w9",17)]),
  ("Wohnkostenanteil von 40 % muss nachgewiesen werden, weitere Regelungen bleiben den Ländern überlassen.",[("w9",17)]),
  ("Korridor bei den Kinderrichtsätzen mit scharf abfallender Untergrenze pro Kind; die Kindergrundsicherung kommt nicht.",[("w9",17),("w9",19)]),
  ("Verbesserungen für Menschen mit Behinderung: kein Unterhalt von den Eltern ab 25, doppelter Vermögensfreibetrag, Pflegegeld wird nicht angerechnet.",[("w9",20)]),
  ("Arbeitspflicht für Eltern schon ab dem 2. Geburtstag des Kindes, wenn Betreuung verfügbar ist.",[("w9",20)]),
  ("Arbeitsfähige: 3-stufiges Regime, höhere Stufen nur mit dauerhafter Teilnahme an Maßnahmen, volle Höhe erst nach vollversicherter Erwerbstätigkeit.",[("w9",21),("w9",22)]),
  ("Schärfere Sanktionen: Entfall, Rückzahlung, Verwaltungsstrafen.",[("w9",21)])],"w9")
OPEN(16,"Einheit IX und X","Was ist notwendig, um Armut wirksam zu bekämpfen?","Primär- und Sekundärverteilung; Armut als gesellschaftliches Problem.",
 [("Politik, die erst eingreift, wenn Armut besteht, greift zu kurz.",[("w9",25)]),
  ("Eingriffe in die Primärverteilung: existenzsicherndes Lohnniveau, Regeln für den Wettbewerb.",[("w9",25)]),
  ("Infrastruktur wie ein durchlässiges Bildungssystem.",[("w9",25)]),
  ("Ausgleichende Sekundärverteilung mit angemessener Finanzierung: Sachleistungen wie kostenlose Kinderbetreuung, Transfers wie die Arbeitslosenversicherung.",[("w9",25)]),
  ("Bewusstsein, dass Armut ein gesellschaftliches und kein individuelles Problem ist.",[("w9",26)])],"w9")
OPEN(17,"Pflichttexte","Was ist die neue Mitleidsökonomie, und was wird an ihr kritisiert?","Tafeln und Co. im Wohlfahrtsmix; Gabe statt Rechtsanspruch.",
 [("Tafeln, Kleiderkammern und Sozialkaufhäuser bilden seit Ende der 1990er ein sekundäres Verteilungssystem für überschüssige Güter.",[("wp",2)]),
  ("Wandel von staatlicher Armutsbekämpfung zu zivilgesellschaftlicher Armutslinderung.",[("wp",2)]),
  ("Zivilgesellschaft: Ehrenamt, aber asymmetrische Reziprozität, die Gabe verpflichtet zur Dankbarkeit.",[("wp",2)]),
  ("Markt: Unternehmen sparen Entsorgungskosten, nutzen Steuervorteile und Image.",[("wp",2)]),
  ("Staat: fördert steuerlich und über Beschäftigungsmaßnahmen, Jobcenter verweisen auf Tafeln.",[("wp",2)]),
  ("Kritik: Gabe statt Rechtsanspruch, keine Bekämpfung struktureller Ursachen, der Staat zieht sich aus der Existenzsicherung zurück.",[("wp",3)])],"wt")
OPEN(18,"Pflichttexte","Welche Funktion haben Diskurse über den Missbrauch von Sozialleistungen, und was zeigen die Fakten?","Unwürdige Arme als Abschreckung; Missbrauch gering, Non-Take-Up hoch; Klassismus.",
 [("Missbrauchsdiskurse (soziale Hängematte, Totalverweigerer, Sozialtourismus) kehren in Politik und Medien immer wieder.",[("wp",3)]),
  ("Die Diskreditierung als unwürdige Arme dient als Reservearmee zur Lohnsenkung.",[("wp",3)]),
  ("Sie stabilisiert Normen durch Abschreckung und legitimiert die soziale Hierarchie, Armut gilt als individuelles Versagen.",[("wp",3)]),
  ("Tatsächlicher Missbrauch ist empirisch verschwindend gering.",[("wp",3)]),
  ("Non-Take-Up: Leistungen werden aus Scham, Komplexität oder Angst vor Stigma nicht beansprucht, oft 30 bis 50 %.",[("wp",3)]),
  ("Skandalisierung von Sozialhilfe bei Verharmlosung von Steuerbetrug zeigt Klassismus; Antwort: reale Daten, Zugangsbarrieren abbauen, entstigmatisieren.",[("wp",3)])],"wt")

# ================= Karten =================
# Einheit I
MULTI("e-staat",[1],"Was zählt laut Folie alles zum Sozialstaat?",["Kollektivvertragliche Mindestlöhne","Kostenlose Schulbücher","Entgeltfortzahlung im Krankheitsfall","Arbeiterkammern"],["Private Lebensversicherungen","Aktiendepots"],"Die Folie zeigt, wie breit der Sozialstaat ist: neben Geldleistungen wie Familienbeihilfe oder Arbeitslosengeld auch Arbeitsrecht wie Entgeltfortzahlung und Urlaub, Kollektivverträge, Mitbestimmung und Arbeiterkammern. Private Vorsorge gehört nicht dazu, sie ist gerade das Gegenstück zur öffentlichen Absicherung.",[("w1",3)])
TF("e-staat",[1],"Der Sozialstaat betrifft vor allem Armutsbetroffene, kaum den Alltag der übrigen Bevölkerung.",False,"Falsch. Kostenlose Schulbücher, Schüler*innenfreifahrt, Krankenversicherung, bezahlter Urlaub oder Eltern-Kind-Pass-Untersuchungen betreffen fast alle. Sozialpolitik prägt den Alltag der ganzen Bevölkerung, nicht nur der Ärmsten.",[("w1",3)])
MATCH("e-fortschritt",[],"Welche sozialpolitische Neuerung kam wann?",[["1975","Familienrechtsreform: gleiche Rechte in der Familie"],["1979","Gleichbehandlungsgesetz"],["1986","Anspruch auf fünf Wochen Urlaub"],["1993","Pflegegeld"]],"Die Folie zum sozialpolitischen Fortschritt seit 1970 nennt diese Meilensteine. Zusammen mit sinkender Kindersterblichkeit, steigender Lebenserwartung und kürzerer Wochenarbeitszeit zeigen sie, wie stark Sozialpolitik die Lebensbedingungen verändert hat.",[("w1",4)])
MC("e-fortschritt",[],"Wie hat sich die Wochenarbeitszeit seit 1970 verändert?","Von der 43-Stundenwoche auf 38,5 Stunden in den meisten Kollektivverträgen",["Von 40 auf 35 Stunden per Gesetz","Sie ist gleich geblieben","Von 48 auf 40 Stunden"],"1970 galt die 43-Stundenwoche, heute sehen die meisten Kollektivverträge 38,5 Stunden vor. Die Verkürzung kam großteils über Kollektivverträge, also über die Sozialpartner, nicht allein über Gesetze.",[("w1",4)])
TF("e-fortschritt",[],"Die Lebenserwartung ist seit 1970 um rund 12 Jahre gestiegen.",True,"Stimmt. Laut Folie stieg sie von 70 auf 82 Jahre. Die Grafik zeigt außerdem, dass Frauen bei der Geburt durchgehend eine höhere Lebenserwartung haben als Männer.",[("w1",4),("w1",5)])

# Einheit II: Definition und Gerechtigkeit
MC("e-def",[1],"Was meint sekundäre Einkommensverteilung?","Die Korrektur der Marktergebnisse durch Sozialpolitik im Sinn gesellschaftspolitischer Ziele",["Die Verteilung der Löhne durch den Markt","Die Verteilung von Erbschaften","Einkommen aus einem Zweitjob"],"Die primäre Verteilung entsteht am Markt, vor allem über Arbeitseinkommen. Sozialpolitik korrigiert diese Marktergebnisse und bringt sie mit gesellschaftspolitischen Zielvorstellungen in Einklang; das ist die sekundäre Einkommensverteilung.",[("w2",7)])
MULTI("e-def",[1],"Welche Kernaufgaben nennt die Folie für Sozialpolitik?",["Absicherung von Risiken","Korrektur von Marktergebnissen","Chancengerechtigkeit gewährleisten"],["Gewinne von Unternehmen sichern","Löhne staatlich festsetzen"],"Die Folie nennt Absicherung von Risiken, Korrektur von Marktergebnissen und Ausgleich sowie Chancengerechtigkeit. Ob der Schutz der Schwachen oder die Missbrauchsvermeidung im Vordergrund steht, ist eine Frage des gesellschaftlichen Konsenses.",[("w2",9)])
TF("e-def",[1],"Wie weit Sozialpolitik gehen soll, ob sie nur vor dem Verhungern schützt oder Teilhabe ermöglicht, ist laut Folie eine Frage des gesellschaftlichen Konsenses.",True,"Stimmt. Es gibt keine objektiv richtige Antwort; die Gesellschaft muss aushandeln, was sie will. Darum ist Sozialpolitik immer politisch umstritten.",[("w2",9)])
MC("e-def",[1],"Welche Definition beschreibt Sozialpolitik als Risikoschutz?","Politik der ökonomischen Sicherung, vor allem als Versicherungs- bzw. Risikoschutzkonzeption",["Politik der Wirtschaftsförderung","Politik der inneren Sicherheit","Politik der Preisstabilität"],"Diese Definition stellt die Absicherung gegen Risiken wie Krankheit, Alter oder Arbeitslosigkeit in den Mittelpunkt. Andere Definitionen betonen die Verbesserung der Lebensbedingungen insgesamt oder benachteiligte Gruppen.",[("w2",7)])
BUCKET("e-gerecht",[2],"Welches Gerechtigkeitsprinzip steckt hinter der Aussage?",["Leistung","Bedarf","Gleichheit","Status"],[("Wer hart arbeitet, soll mehr verdienen",0),("Bedürftige werden unterstützt, egal was sie zurückgeben",1),("Einkommen und Vermögen sollen gleichmäßig verteilt sein",2),("Privilegien für Familien mit hoher Stellung",3),("Grundnorm der Leistungsgesellschaft",0)],"Die Folie nennt vier Grundprinzipien. Welches Gewicht sie haben, hängt von persönlichen Normen und Werten ab; in der Regel sind alle vier vorhanden, unterschiedlich stark betont.",[("w2",10)])
TF("e-gerecht",[2],"In einer Gesellschaft gilt laut Folie in der Regel nur eines der vier Gerechtigkeitsprinzipien.",False,"Falsch. In der Regel sind alle Elemente vorhanden, nur unterschiedlich stark betont. Österreich betont etwa das Leistungsprinzip, kennt mit der Sozialhilfe aber auch das Bedarfsprinzip.",[("w2",10)])
MC("e-gerecht",[2],"Welches Prinzip ist laut Folie de facto die Grundnorm der Leistungsgesellschaft?","Das Leistungsprinzip",["Das Bedarfsprinzip","Das Gleichheitsprinzip","Das Statusprinzip"],"Das Leistungsprinzip sagt, dass hart arbeitende Menschen mehr verdienen sollen. Es ist die verbreitetste Gerechtigkeitsvorstellung und prägt etwa Versicherungsleistungen, die sich am früheren Einkommen orientieren.",[("w2",10)])

# Fordismus und Aktivierung
ORD("e-fordismus",[3],"Bring die Entwicklung in die richtige Reihenfolge.",["Stabilität und Klassenkompromiss, Ausbau des Sozialstaats","Systemkrise in den 1970ern","Standortkonkurrenz: Sozialstaat als Wettbewerbsnachteil","Aktivierender Sozialstaat"],"Nach dem Fordismus mit Klassenkompromiss kam die Systemkrise der 1970er. Daraus folgten Standortkonkurrenz und die Sicht des Sozialstaats als Wettbewerbsnachteil, schließlich der aktivierende Sozialstaat.",[("w2",1),("w2",2)])
MULTI("e-fordismus",[3],"Was folgte laut Folie aus der Systemkrise der 1970er?",["Standortkonkurrenz","Sozialstaat als Wettbewerbsnachteil","Zunahme der Ungleichheit als Systemnotwendigkeit"],["Ausbau der Normalbiographie","Mehr Klassenkompromiss"],"Nach der Krise sollte die Konkurrenzfähigkeit verbessert werden; der Sozialstaat galt als Kostenfaktor. Ungleichheit wurde nicht mehr als Problem gesehen, sondern als notwendig für das System dargestellt.",[("w2",1)])
TF("e-fordismus",[3],"Im fordistischen Wohlfahrtsstaat richtete sich soziale Sicherung an der Normalbiographie und dem Normalarbeitsverhältnis aus.",True,"Stimmt. Ausbau des Sozialstaats und Professionalisierung beruhten auf der Annahme stabiler, durchgehender Erwerbsbiographien. Wer davon abweicht, ist in diesem System schlechter abgesichert.",[("w2",1),("wp",1)])
MULTI("e-aktiv",[3],"Was wird im aktivierenden Sozialstaat von den Menschen erwartet?",["Flexibilität und Aktivität","Ökonomische und moralische Verantwortung gegenüber der Gesellschaft","Verhalten im Sinn gesellschaftlicher Produktivität"],["Ein garantiertes Einkommen ohne Bedingungen","Rückzug aus dem Arbeitsmarkt"],"Der aktivierende Sozialstaat verlangt, dass Menschen der liberalen Rationalität entsprechen. Wer sich in diesem Sinn unmoralisch verhält, wird von der Gesellschaft sanktioniert.",[("w2",2)])
MC("e-aktiv",[3],"Welche Gefahr sieht die Folie für die Soziale Arbeit im aktivierenden Sozialstaat?","Sie wird zur aktivierungspädagogischen Akteurin für das Wachstum des Systems, nicht für die Betroffenen",["Sie wird abgeschafft","Sie bekommt zu viel Geld","Sie verliert ihre Ausbildung an den FHs"],"Aktivierungspädagogik heißt, Adressat*innen vor allem wieder verwertbar für den Arbeitsmarkt zu machen. Bedürfnisse und gesellschaftliche Ursachen von Not geraten dabei aus dem Blick.",[("w2",2),("wp",1)])
MC("e-txt-aktiv",[3],"Was meint Führung durch Selbstführung (Gouvernementalität)?","Herrschaft wirkt darüber, dass Menschen sich selbst eigenverantwortlich an die Anforderungen des Arbeitsmarkts anpassen",["Die Regierung lässt alle Entscheidungen den Ländern","Menschen werden ausschließlich durch Strafen gesteuert","Sozialarbeiter*innen führen ohne Vorgesetzte"],"Herrschaft wirkt nicht mehr nur über äußeren Zwang, sondern indem das Individuum als ökonomisch und moralisch eigenverantwortliches Subjekt angerufen wird. Es soll sich laufend selbst an die Verwertbarkeit am Arbeitsmarkt anpassen.",[("wp",1),("wp",4)])
TF("e-txt-aktiv",[3],"Wer sich der Aktivierung entzieht, wird im öffentlichen Diskurs oft als unwillig oder abweichend dargestellt und kriminalisiert.",True,"Stimmt. Über mediale Kampagnen zu Jugendkriminalität oder Totalverweigerern wird die Ausgrenzung Unterprivilegierter moralisch legitimiert. Die Darstellung ist personalisierend und moralisierend, gesellschaftliche Ursachen verschwinden.",[("wp",1)])
MC("e-txt-aktiv",[3],"Was fordert der Text zum Aktivierungsstaat von der Sozialen Arbeit?","Eine politische Soziale Arbeit, die Machtverhältnisse skandalisiert",["Mehr Kontrolle der Adressat*innen","Rückzug aus der Politik","Vermittlung in jede verfügbare Arbeit"],"Die kritische Leitfrage lautet: Dient Soziale Arbeit der emanzipatorischen Partizipation oder agiert sie als disziplinierendes Anpassungsinstrument? Der Text fordert, das politische Mandat wahrzunehmen.",[("wp",1),("wp",3)])

# Pflichttext Fachkräfte
MC("e-txt-fach",[4],"Was ist mit Frontline-Workern gemeint?","Fachkräfte an der unmittelbaren Schnittstelle zwischen institutionellen Vorgaben und Adressat*innen",["Leitungskräfte in Ministerien","Ehrenamtliche in Tafeln","Forschende an Hochschulen"],"Sozialarbeiter*innen setzen staatliche und institutionelle Vorgaben direkt im Kontakt mit Adressat*innen um. Genau dort zeigt sich das Spannungsfeld des Mehrfachmandats.",[("wp",2),("wp",4)])
MULTI("e-txt-fach",[4],"Zwischen welchen Aufträgen steht Soziale Arbeit im Mehrfachmandat?",["Staat bzw. Träger","Adressat*innen","Berufsethik"],["Wirtschaftskammer","Medien"],"Das Mehrfachmandat beschreibt das Spannungsfeld zwischen den Aufträgen von Staat und Träger, den Bedürfnissen der Adressat*innen und dem eigenen Mandat der Berufsethik als Menschenrechtsprofession.",[("wp",2),("wp",4)])
MULTI("e-txt-fach",[4],"Welche Problembereiche der Sozialen Arbeit in Österreich nennt der Text?",["Ausbildungsspaltung","Fehlende verbindliche Qualitätsstandards","Prekäre Förderbedingungen","Überlastung und Branchenflucht"],["Zu viele Fachkräfte","Zu hohe Löhne"],"Der Text nennt fünf Bereiche: Ausbildungsspaltung, fehlender Berufsschutz, fehlende verbindliche Qualitätsstandards, prekäre Beschäftigungs- und Förderbedingungen sowie Überlastung und Branchenflucht.",[("wp",2)])
MC("e-txt-fach",[4],"Was regelt das Sozialarbeits-Bezeichnungsgesetz (SozBezG) seit Mai 2024?","Es schützt die Berufsbezeichnungen Sozialarbeiter*in und Sozialpädagog*in",["Es regelt die gesamte Berufsausübung und Qualität","Es legt Mindestlöhne fest","Es vereinheitlicht alle Kollektivverträge"],"Das SozBezG schützt erstmals die Bezeichnungen gesetzlich. Ein umfassendes Berufsausübungs- oder Qualitätsgesetz ist es aber noch nicht; die Forderung nach einem bundeseinheitlichen Berufsgesetz bleibt.",[("wp",2),("wp",4)])
TF("e-txt-fach",[4],"Die Trennung zwischen Sozialarbeit und Sozialpädagogik in der Ausbildung ist laut Text fachlich kaum mehr zu rechtfertigen.",True,"Stimmt. Sozialarbeit wird an der FH studiert, Sozialpädagogik schulisch bis universitär. Der Text fordert tertiäre Standards für beide.",[("wp",2)])
MC("e-txt-fach",[4],"Was folgt laut Text aus kurzen Förderzeiträumen und fragmentierten Kollektivverträgen?","Lohnkostendruck, Teilzeit und unbezahlte Pflichtpraktika",["Höhere Löhne","Mehr Fixanstellungen","Kürzere Ausbildungen"],"Prekäre Förderlogiken setzen Träger unter Kostendruck, der an die Beschäftigten weitergegeben wird. Zusammen mit Überlastung führt das dazu, dass viele kurz nach der Ausbildung die Branche verlassen.",[("wp",2)])

# Ungleichheit und Vermögen
MC("e-vermzahl",[5],"Wie viel des Vermögens besitzen die reichsten 10 % in Österreich laut AK-Grafik?","Zwei Drittel",["Ein Viertel","Die Hälfte","90 %"],"Das reichste Prozent besitzt 39 %, das 2. bis 5. Prozent 16 %, das 6. bis 10. Prozent 11 %, zusammen zwei Drittel. Die ärmere Hälfte der Bevölkerung besitzt nur 3 %.",[("w2",13)])
MC("e-vermzahl",[5],"Wie viel des Vermögens hat die ärmere Hälfte der Bevölkerung?","3 %",["15 %","25 %","31 %"],"Die ärmeren 50 % besitzen zusammen nur 3 % des Vermögens. Die Kartengrafik zeigt dasselbe: Wäre Österreichs Fläche so verteilt, müsste sich die ärmere Hälfte 2,8 % der Fläche teilen.",[("w2",13),("w2",14)])
TF("e-vermzahl",[5],"Durch sozialstaatliche Umverteilung sinkt das Verhältnis zwischen den Einkommen der reichsten und der ärmsten 10 % vom 30-fachen auf das 6-fache.",True,"Stimmt. Die Umverteilung durch den Staat schafft mehr Gleichheit beim Einkommen. Beim Vermögen wirkt sie kaum, weil Vermögen in Österreich kaum besteuert wird.",[("w2",12)])
MULTI("e-ungleich",[5],"Was sagt die Folie über Vermögen in Österreich?",["Extrem ungleich verteilt","Wachsen viel schneller als Arbeitseinkommen","Besteuerung wäre ökonomisch vernünftig"],["Es gibt klare Mehrheiten für Vermögenssteuern","Vermögen sind gleichmäßiger verteilt als Einkommen"],"Vermögen sind extrem ungleich verteilt und wachsen schneller als Einkommen aus Arbeit. Ihre Besteuerung wäre auch ökonomisch sinnvoll, politische Mehrheiten dafür sind aber nicht in Sicht.",[("w2",11)])
MC("e-ungleich",[5],"Wofür steht auf der Folie die Debatte um Omas Sparbuch und kleine Häuslbauer?","Die Allgemeinheit lässt sich von Vermögenden für deren Interessen einspannen",["Kleinsparer*innen zahlen die meisten Vermögenssteuern","Häuslbauer sind die reichste Gruppe","Sparbücher sind in Österreich verboten"],"Gegen Vermögenssteuern wird oft mit kleinen Vermögen argumentiert, obwohl solche Steuern meist auf große Vermögen zielen. So unterstützen Menschen Positionen, die vor allem Vermögenden nützen.",[("w2",11)])
TF("e-ungleich",[5],"Einkommensungleichheit und Vermögensungleichheit sind dasselbe.",False,"Falsch. Die Folie unterscheidet sie ausdrücklich. In Österreich ist das Einkommen nach Umverteilung vergleichsweise ausgeglichen, das Vermögen dagegen extrem ungleich verteilt.",[("w2",6),("w2",11)])

# Umverteilung, Finanzierung
TF("e-umvert",[6],"In Österreich wird vor allem über Steuern und Abgaben umverteilt, kaum über Staatsausgaben.",False,"Falsch. Es ist umgekehrt: In Österreich wird fast ausschließlich über die Staatsausgaben umverteilt, etwa über Gratiskindergärten, Pensionen, Wohnbeihilfe, Arbeitslosengeld und Spitäler. Die Einnahmenseite verteilt wenig um.",[("w3",7)])
MULTI("e-umvert",[6],"In welche Richtungen verteilt der Sozialstaat laut Folie um?",["Von jung zu alt","Von kinderlosen zu kinderreichen Familien","Von reich zu arm oder umgekehrt"],["Nur von Österreich ins Ausland","Nur von Frauen zu Männern"],"Umverteilung hat viele Richtungen, nicht nur von reich zu arm. Pensionen verteilen von jung zu alt, Familienleistungen von kinderlosen zu kinderreichen Haushalten.",[("w3",7)])
MC("e-umvert",[6],"Welche Leistungen gehen laut WIFO-Studie am stärksten an niedrige Einkommen?","Leistungen bei Arbeitslosigkeit und Sozialhilfe",["Bildung","Gesundheit und Pflege","Familienleistungen"],"Von den Leistungen bei Arbeitslosigkeit und Sozialhilfe gehen 83 % an niedrige Einkommen. Der größte Ausgabenblock, Gesundheit und Pflege mit rund 44 %, verteilt sich dagegen viel gleichmäßiger.",[("w3",9)])
BUCKET("e-prinzip",[6],"Welches Finanzierungsprinzip steckt dahinter?",["Leistungsfähigkeitsprinzip","Äquivalenzprinzip"],[("Wer mehr verdient, zahlt mehr",0),("Wer mehr Vorteil aus einer Leistung hat, zahlt mehr",1),("Beitrag nach der ökonomischen Leistungsfähigkeit",0),("Beitrag nach dem entstehenden Vorteil",1)],"Das Leistungsfähigkeitsprinzip fragt, was jemand tragen kann. Das Äquivalenzprinzip fragt, was jemand von der Leistung hat, und ähnelt damit einem Preis.",[("w3",11)])
BUCKET("e-progr",[6],"Wie wirkt die Abgabe?",["progressiv","proportional","regressiv"],[("Lohnsteuer in Österreich",0),("FLAF-Beitrag, immer 3,7 % der Bruttolohnsumme",1),("Gesundheitspauschale in Deutschland",2),("Höhere Einkommen zahlen einen höheren Anteil",0),("Niedrige Einkommen zahlen einen höheren Anteil",2)],"Progressiv heißt, der Anteil steigt mit dem Einkommen; proportional, er bleibt gleich; regressiv, er sinkt mit dem Einkommen. Nur progressive Abgaben verteilen von reich zu arm um.",[("w4",4),("w4",5),("w4",6)])
MC("e-progr",[6],"Welche Abgaben haben eine umverteilende Wirkung von reich zu arm?","Progressive Abgaben",["Proportionale Abgaben","Regressive Abgaben","Pauschalen"],"Bei progressiven Abgaben zahlen höhere Einkommen einen höheren Anteil. Bei der österreichischen Lohnsteuer steigt der Abzug mit dem Gehalt, darum belastet sie hohe Einkommen relativ stärker.",[("w4",3),("w4",4)])
TF("e-progr",[6],"Eine Pauschale, die alle in gleicher Höhe zahlen, belastet niedrige Einkommen prozentuell stärker.",True,"Stimmt. Ein fixer Betrag ist bei kleinem Einkommen ein größerer Anteil als bei großem. Darum wirkt eine Pauschale wie die deutsche Gesundheitspauschale regressiv.",[("w4",6)])

# Konjunktur
MATCH("e-konjunktur",[7],"Welches Instrument der Konjunkturpolitik lenkt wie?",[["Fiskalpolitik","Über staatliche Einnahmen und Ausgaben"],["Geldpolitik","Über Anreize zu sparen oder zu investieren"]],"Fiskalpolitik nutzt Steuern, Beiträge und Ausgaben wie sozialpolitische Maßnahmen. Geldpolitik verändert die Anreize, Geld zu sparen oder zu investieren.",[("w3",4)])
BUCKET("e-konjunktur",[7],"Antizyklisch oder prozyklisch?",["antizyklisch","prozyklisch"],[("Sparen in der Krise",1),("Steuersenken in der Hochkonjunktur",1),("Der Rezession entgegenwirken",0),("Verzögerung von Gegenmaßnahmen",1)],"Antizyklische Politik steuert gegen: In der Krise gibt der Staat mehr aus, im Boom bremst er. Prozyklische Politik verstärkt die Entwicklung, etwa wenn in der Krise gespart wird.",[("w3",5)])
TF("e-konjunktur",[7],"Sparen in der Krise ist ein Beispiel für antizyklische Konjunkturpolitik.",False,"Falsch. Sparen in der Krise verfestigt die Entwicklung und ist damit prozyklisch. Antizyklisch wäre, in der Krise mehr auszugeben, etwa für sozialpolitische Maßnahmen.",[("w3",5)])

# Normalarbeitsverhältnis, Atypisierung
MULTI("e-nav",[8],"Was gehört zum Normalarbeitsverhältnis?",["Vollzeit (mindestens 36 Stunden)","Unbefristet","Kollektivvertragliche Bezahlung","Stabile Arbeitsbeziehungen"],["Leiharbeit","Freier Dienstvertrag"],"Das Normalarbeitsverhältnis ist Vollzeit, unbefristet, ohne Leih- oder Zeitarbeit, mit Arbeitnehmer*innenstatus, arbeitsrechtlicher und sozialer Absicherung und stabilen Arbeitsbeziehungen. Es ist ein Konzept der männlich dominierten Industriegesellschaft.",[("w4",11)])
MULTI("e-atyp",[8],"Welche Beschäftigungen gelten als atypisch?",["Teilzeit","Leiharbeit","Befristete Beschäftigung","Neue Selbständige"],["Unbefristete Vollzeit mit Kollektivvertrag","Beamt*innen in Vollzeit"],"Atypisch ist alles, was vom Normalarbeitsverhältnis abweicht: Teilzeit über und unter der Geringfügigkeitsgrenze, Leiharbeit, Befristung, freie Dienstverträge, All-in-Vereinbarungen und neue Selbständige.",[("w4",13)])
TF("e-atyp",[8],"Atypisierung berücksichtigt die Lebensumstände der Beschäftigten.",False,"Falsch. Atypisierung unterscheidet grundsätzlich nicht nach den Lebensumständen, sie misst nur die Abweichung vom Normalarbeitsverhältnis. Die Lebensumstände sind erst bei der Prekarisierung entscheidend.",[("w4",12),("w5",7)])
MC("e-atyp",[8],"Wie hoch war 2025 der Anteil atypisch beschäftigter Frauen unter den Unselbständigen?","56,2 %",["22,1 %","43,8 %","77,9 %"],"Mehr als die Hälfte der unselbständig beschäftigten Frauen war atypisch beschäftigt, bei den Männern nur 22,1 %. Frauen arbeiten häufig wegen Betreuungspflichten Teilzeit.",[("w4",14),("w4",10)])
MC("e-atyp",[8],"Welche Stellung haben freie Dienstnehmer*innen laut Folie?","Eine Zwitterstellung zwischen unselbständig und selbständig",["Sie sind normale Angestellte","Sie gelten als Beamt*innen","Sie sind nicht versichert"],"Freie Dienstnehmer*innen nach ASVG arbeiten ähnlich wie Angestellte, sind aber nicht voll in das Arbeitsrecht eingebunden. Darum spricht die Folie von einer Zwitterstellung.",[("w4",13)])
MC("e-teilzeit",[8],"Was ist bei Frauen der häufigste Grund für Teilzeit?","Betreuung von Kindern oder pflegebedürftigen Erwachsenen",["Aus- oder Fortbildung","Keine Vollzeitstelle gefunden","Gesundheitliche Gründe"],"Bei Frauen nennen 38,4 % Betreuungspflichten, bei Männern nur 6,8 %. Männer arbeiten häufiger wegen Aus- oder Fortbildung Teilzeit.",[("w4",10)])
MULTI("e-gruende",[8],"Welche Gründe für Atypisierung nennt die Folie?",["Tertiärisierung der Arbeitswelt","Steigende Erwerbsbeteiligung von Frauen","Verstärkter internationaler Wettbewerb","Individualisierung der Lebensformen"],["Sinkende Bildung","Mehr Industriearbeitsplätze"],"Dazu kommt Flexibilität als Vorteil für Unternehmen und Beschäftigte. Der Wettbewerb verschiebt Kosten und Risiken auf die Arbeitnehmer*innen.",[("w5",1)])
MC("e-gruende",[8],"Wie entwickelte sich der Anteil des Dienstleistungssektors an der Beschäftigung?","Von 45,3 % (1974) auf 73,1 % (2025)",["Von 73,1 % auf 45,3 %","Er blieb bei rund 50 %","Von 20 % auf 30 %"],"Diese Tertiärisierung ist ein Hauptgrund der Atypisierung: Im Dienstleistungssektor sind Teilzeit und flexible Arbeitszeiten viel verbreiteter als in der Industrie.",[("w5",1)])
TF("e-indiv",[8],"Die Zahl der Alleinlebenden hat sich zwischen 1971 und 2021 mehr als verdoppelt.",True,"Stimmt. Sie stieg um 134,7 %. Auch Paare ohne Kinder und Ein-Eltern-Familien nahmen stark zu, während Paare mit Kindern leicht zurückgingen. Diese Individualisierung der Lebensformen ist ein Grund für die Atypisierung.",[("w5",6)])
MC("e-struktur",[],"Was kennzeichnete die Erwerbsstruktur 1970?","Deutlich niedrigere Frauen-Erwerbsbeteiligung und Frauen in Führungspositionen extrem unterrepräsentiert",["Mehr Akademiker*innen als heute","Mehr Frauen als Männer erwerbstätig","Überwiegend Dienstleistungsberufe"],"1970 war die Erwerbsstruktur traditionell-konservativ. Frauen waren oft nicht erwerbstätig, sondern in Haushalt und Familie oder als mithelfende Familienangehörige tätig; es gab deutlich weniger Akademiker*innen als heute.",[("w5",3)])

# Prekarisierung
MC("e-prekaer",[9],"Wovon hängt laut Folie ab, ob eine Lage prekär ist?","Vom Haushaltseinkommen, von der Arbeitsplatzsicherheit und von privaten Faktoren",["Nur von der Wochenstundenzahl","Nur davon, ob der Vertrag befristet ist","Vom Beruf der Eltern"],"Prekarisierung ist eine Frage der Lebensumstände und unabhängig vom Normalarbeitsverhältnis. Entscheidend ist die gesamte Lage: finanziell, sozial und privat.",[("w5",7)])
TF("e-prekaer",[9],"Jede atypische Beschäftigung ist auch prekär.",False,"Falsch. Atypisch beschreibt die Form der Beschäftigung, prekär die Lebenslage. Eine Teilzeitkraft in einem gut verdienenden Haushalt ist atypisch, aber nicht prekär; die Folie warnt ausdrücklich davor, die Begriffe zu verwechseln.",[("w5",7),("w4",12)])
MULTI("e-prekaer",[9],"Was bedeutet Prekarisierung für die Gesellschaft?",["Wachsende Ungleichheit","Soziale Spannungen","Steigender Reformdruck auf das Sozialsystem"],["Sinkende Sozialausgaben","Mehr Normalarbeitsverhältnisse"],"Für die Betroffenen bedeutet Prekarisierung finanzielle Einschränkungen, weniger Arbeitsplatzsicherheit und teils geringe soziale Absicherung. Für die Gesellschaft folgen Ungleichheit, Spannungen und Reformdruck.",[("w5",8)])
MC("e-prekaer",[9],"Mit welcher Erhebung werden Haushaltseinkommen statistisch erfasst?","EU-SILC",["Arbeitskräfteerhebung","AMS-Statistik","Volkszählung"],"Haushaltseinkommen werden nur im Rahmen von EU-SILC erfasst. Darum lässt sich Prekarisierung schwerer messen als Atypisierung, die über die Arbeitskräfteerhebung erfasst wird.",[("w5",7),("w4",12)])
BUCKET("e-beispiele",[9],"Einordnung nach der Abgrenzung der Folie (die Folie selbst gibt keine Lösung vor): Wohin passt der Fall am ehesten?",["Atypisch, aber kaum prekär","Atypisch und eher prekär","Normalarbeitsverhältnis, trotzdem eventuell prekär"],[("FH-Lektorin, 20 Stunden freie Dienstnehmerin, Mann mit Geschäftsführergehalt",0),("Verkäuferin, 20 Stunden, alleinerziehend mit zwei Kindern",1),("Facharbeiter, Alleinverdiener mit drei Kindern",2),("Selbständiger Regalbetreuer, Wochenpendler",1)],"Atypisch hängt an der Beschäftigungsform, prekär an der gesamten Lebenslage. Die Lektorin ist atypisch beschäftigt, über das Haushaltseinkommen aber abgesichert; der Facharbeiter hat ein Normalarbeitsverhältnis, mit einem Einkommen für fünf Personen kann der Haushalt trotzdem knapp werden. Diese Zuordnung ist von Claude aus den Kriterien abgeleitet.",[("w5",9),("w5",10),("w5",7)])

# Arbeitslosigkeit
MATCH("e-alformen",[10],"Welche Form der Arbeitslosigkeit dauert typischerweise wie lange?",[["Saisonal","Kurzfristig und regelmäßig"],["Konjunkturell","Mittelfristig"],["Strukturell","Langfristig"]],"Die Formen unterscheiden sich nach den Ursachen. Strukturelle Arbeitslosigkeit, regional oder sektoral, ist am hartnäckigsten, weil Qualifikationen oder Regionen nicht zur Nachfrage passen.",[("w5",13)])
MC("e-alformen",[10],"Ab welcher Dauer spricht man von Langzeitbeschäftigungslosigkeit?","Ab 1 Jahr",["Ab 3 Monaten","Ab 6 Monaten","Ab 2 Jahren"],"Langzeitbeschäftigungslosigkeit beginnt ab 1 Jahr Dauer. Davon unterscheidet die Folie die Langzeitarbeitslosigkeit, bei der schon eine Kursmaßnahme die Zählung unterbricht.",[("w5",13)])
MC("e-alformen",[10],"Wen umfasst Jugendarbeitslosigkeit?","15- bis 25-Jährige",["Unter 18-Jährige","Unter 30-Jährige","Lehrlinge"],"Jugendarbeitslosigkeit meint die Arbeitslosigkeit der 15- bis 25-Jährigen.",[("w5",13)])
BUCKET("e-alquote",[10],"Gehört das Merkmal zur nationalen (AMS) oder zur europäischen (EUROSTAT) Berechnung?",["AMS","EUROSTAT"],[("Beim AMS arbeitslos gemeldet",0),("In der letzten Woche nicht mindestens 1 Stunde gearbeitet",1),("Innerhalb von 2 Wochen verfügbar",1),("Anteil an Arbeitslosen plus unselbständig Beschäftigten",0),("Beruht auf dem Mikrozensus",1)],"Das AMS zählt gemeldete Personen; EUROSTAT fragt im Mikrozensus nach und bezieht sich auf alle Erwerbspersonen. Darum lag die nationale Quote 2025 mit 7,4 % höher als die europäische mit 5,7 %.",[("w6",3)])
MC("e-alquote",[10],"Welche Arbeitslosenquote ist 2025 höher?","Die nationale nach AMS (7,4 %)",["Die europäische nach EUROSTAT","Beide sind gleich","Die europäische, weil sie Schulungen zählt"],"Die nationale Quote lag bei 7,4 %, die europäische bei 5,7 %. Die Definitionen zählen unterschiedlich und haben eine andere Bezugsgröße; die Grafik zeigt, dass die nationale Quote über die Jahre durchgehend höher ist.",[("w6",3),("w6",4)])
TF("e-beschalo",[10],"Steigt die Beschäftigung, sinkt automatisch auch die Arbeitslosigkeit.",False,"Falsch. Bei guter Beschäftigungslage drängen zusätzliche Personen auf den Arbeitsmarkt, etwa Frauen, Ältere und Migrant*innen. Dazu kommen Produktivitätssteigerungen, und Vollzeit- werden durch Teilzeitstellen ersetzt.",[("w6",5)])
MC("e-beschalo",[10],"Wie hoch war 2023 die Arbeitslosenquote bei Menschen mit höchstens Pflichtschulabschluss?","19,6 %",["2,6 %","6,4 %","5,6 %"],"Menschen mit Pflichtschulabschluss sind mit Abstand am stärksten betroffen, bei Hochschulabschluss liegt die Quote bei 2,6 %. Bildung schützt also stark vor Arbeitslosigkeit.",[("w6",6)])
TF("e-bildung",[],"Menschen mit Hochschulabschluss haben laut Statistik Austria eine höhere fernere Lebenserwartung als Menschen mit Pflichtschulabschluss.",True,"Stimmt. Ein 35-jähriger Mann mit Hochschulabschluss hatte 2024 noch rund 50 Jahre vor sich, mit Pflichtschulabschluss rund 43. Bildung, Einkommen und Gesundheit hängen eng zusammen.",[("w6",7)])

# ALG, NH, AMP
MC("e-alg",[11],"Wie viel beträgt das Arbeitslosengeld laut Folie?","55 % des bisherigen Nettoeinkommens",["80 % des Bruttoeinkommens","92 bis 95 % des letzten Gehalts","Einen Pauschalbetrag"],"Das Arbeitslosengeld ist eine Versicherungsleistung und richtet sich nach dem bisherigen Einkommen. Es gebührt 20 bis höchstens 52 Wochen.",[("w6",1)])
MATCH("e-alg",[11],"Welcher Schutz gilt beim Arbeitslosengeld?",[["Berufsschutz","Erste 100 Tage: Vermittlung nur, wenn der bisherige Beruf nicht erschwert wird"],["Entgeltschutz","Erste 120 Tage mindestens 80 %, danach 75 % des letzten Entgelts"]],"Beide Regeln bestimmen, welche Stelle zumutbar ist. Nach Ablauf der Fristen werden die Anforderungen strenger; in der Notstandshilfe gibt es keinen Berufsschutz mehr.",[("w6",1),("w6",2)])
MC("e-nh",[11],"Wie hoch ist die Notstandshilfe?","92 bis 95 % des Arbeitslosengeldes",["55 % des Nettoeinkommens","50 % des Arbeitslosengeldes","Die Höhe der Sozialhilfe"],"Die Notstandshilfe folgt auf das Arbeitslosengeld. Sie ist eine Versicherungsleistung mit Fürsorgecharakter, wird für 52 Wochen gewährt und kann immer wieder neu beantragt werden.",[("w6",2)])
TF("e-nh",[11],"Seit 2017 wird bei der Notstandshilfe das Einkommen der Partnerin oder des Partners im gemeinsamen Haushalt nicht mehr berücksichtigt.",True,"Stimmt. Alter, familiäre und wirtschaftliche Situation zählen weiter, das Partnereinkommen seit der Gesetzesänderung 2017 aber nicht mehr. Damit hängt der Anspruch nicht mehr davon ab, was der Partner oder die Partnerin verdient.",[("w6",2)])
TF("e-nh",[11],"In der Notstandshilfe gilt weiterhin Berufsschutz.",False,"Falsch. Der Berufsschutz gilt nur in den ersten 100 Tagen des Arbeitslosengeldes; in der Notstandshilfe ist er nicht mehr gegeben.",[("w6",2),("w6",1)])
MC("e-nh",[11],"Welchen Charakter hat die Notstandshilfe laut Folie?","Versicherungsleistung mit Fürsorgeprinzip-Charakter",["Reine Fürsorgeleistung wie die Sozialhilfe","Universelle Leistung für alle","Private Versicherung"],"Sie setzt einen vorherigen Anspruch aus der Arbeitslosenversicherung voraus, berücksichtigt aber die Notlage wie eine Fürsorgeleistung. Darum spricht die Folie vom Versicherungsprinzip mit Fürsorgeprinzip-Charakter.",[("w6",2)])
BUCKET("e-amp",[11],"Passive oder aktive Arbeitsmarktpolitik?",["passiv","aktiv"],[("Arbeitslosengeld",0),("Notstandshilfe",0),("Qualifizierungsmaßnahmen",1),("Berufsorientierung",1),("Trainingsprogramme",1)],"Passive Arbeitsmarktpolitik zahlt Ersatzleistungen aus, aktive versucht, Menschen wieder in Beschäftigung zu bringen.",[("w6",9)])
BUCKET("e-arbmarkt",[11],"Zweiter oder dritter Arbeitsmarkt?",["zweiter Arbeitsmarkt","dritter Arbeitsmarkt"],[("Befristete Transitarbeitsplätze",0),("Dauerhaft geförderte Arbeitsplätze",1),("Schrittweise Vorbereitung auf den ersten Arbeitsmarkt",0),("Geschützte Werkstätten für Menschen mit Behinderungen",1),("Geschützter Bereich für Menschen ohne Chance am regulären Arbeitsmarkt",1)],"Der zweite Arbeitsmarkt ist ein befristetes Sprungbrett zurück in den ersten. Der dritte, auch Ersatzarbeitsmarkt, bietet dauerhafte geförderte Beschäftigung für Menschen, die am regulären Arbeitsmarkt keine Chance haben.",[("w6",10),("w6",11)])
MC("e-arbmarkt",[11],"Wer stellt die Plätze am zweiten Arbeitsmarkt in der Regel zur Verfügung?","Gemeinnützige Arbeitgeber wie Vereine oder gemeindenahe Einrichtungen",["Das AMS selbst","Große Industriebetriebe","Der Bund als Dienstgeber"],"Gefördert werden die Plätze aus der aktiven Arbeitsmarktpolitik, angeboten meist von gemeinnützigen Trägern, etwa als Transitarbeitsplätze in sozialen Integrationsunternehmen.",[("w6",10)])
MULTI("e-amp",[],"Welche Entwicklungen nennt die Folie zur Zukunft des Arbeitsmarkts?",["Pensionierung der Babyboomer","Zunehmender Qualifizierungsdruck","KI","Arbeitskräftemangel"],["Rückkehr zur 48-Stundenwoche","Abschaffung der Teilzeit"],"Die Folie stellt zum Schluss die Grundsatzfrage, wie man darauf reagieren soll: Fördern oder Strafen?",[("w6",12)])

# Sozialpartnerschaft
MULTI("e-spart",[12],"Welche vier Verbände bilden auf Bundesebene die Sozialpartnerschaft?",["Wirtschaftskammer (WKÖ)","Landwirtschaftskammer (LKÖ)","Bundesarbeitskammer (BAK)","Österreichischer Gewerkschaftsbund (ÖGB)"],["Industriellenvereinigung","Arbeitsmarktservice"],"WKÖ und LKÖ vertreten die Arbeitgeberseite, BAK und ÖGB die Arbeitnehmerseite. Sie arbeiten untereinander und mit der Regierung zusammen.",[("w7",2)])
BUCKET("e-spart",[12],"Arbeitgeber- oder Arbeitnehmerseite?",["Arbeitgeberseite","Arbeitnehmerseite"],[("WKÖ",0),("LKÖ",0),("BAK",1),("ÖGB",1)],"Die Sozialpartnerschaft besteht aus je zwei Verbänden pro Seite. Wirtschafts- und Landwirtschaftskammer vertreten Unternehmen und Landwirtschaft, Arbeiterkammer und Gewerkschaftsbund die Beschäftigten.",[("w7",2)])
MC("e-spart",[12],"Was ist das Kernstück der Sozialpartnerschaft?","Die Einkommenspolitik",["Die Außenpolitik","Die Steuerprüfung","Die Bildungsplanung an Schulen"],"Über die Einkommenspolitik, vor allem die Kollektivverträge, gestalten die Sozialpartner Löhne und Arbeitsbedingungen. Koordiniertes Vorgehen soll die Ziele der Politik besser erreichen als offene Konflikte.",[("w7",3)])
TF("e-spart",[12],"Die Zusammenarbeit in der Sozialpartnerschaft ist gesetzlich vorgeschrieben.",False,"Falsch. Sie beruht auf freiwilliger Basis und braucht darum ein hohes wechselseitiges Vertrauen. Ihr Zusammenhalt hängt davon ab, ob Kompromisse nach innen und außen durchgetragen werden.",[("w7",3)])
MC("e-spaufg",[12],"Für wie viele Arbeitnehmer*innen gelten Kollektivverträge in Österreich?","Für über 98 Prozent",["Für rund die Hälfte","Für rund 70 Prozent","Nur für Beamt*innen"],"Diese hohe Abdeckung ist im internationalen Vergleich außergewöhnlich. Kollektivverträge regeln Mindestlöhne, Lehrlingsentschädigung, Vorrückungen, Urlaubs- und Weihnachtsgeld sowie Zuschläge.",[("w7",4)])
MULTI("e-spaufg",[12],"Wo wirken die Sozialpartner an der Politikgestaltung mit?",["Gesetzgebung","Verwaltung, etwa im AMS","Gerichtsbarkeit über Laienrichter*innen","Sozialversicherung"],["Bundesheer","Polizei"],"Die Sozialpartner entsenden Vertreter*innen in Kommissionen, Beiräte und die Sozialversicherung und schlagen Laienrichter*innen bei Arbeits- und Sozialgerichten vor.",[("w7",5)])
MC("e-spaufg",[12],"Was ist mit dem dualen System gemeint, das die Sozialpartner weiterentwickeln?","Die Lehre",["Das Zusammenspiel von Bund und Ländern","Die Trennung von AK und ÖGB","Die doppelte Staatsbürgerschaft"],"In der dualen Berufsbildung schaffen die Sozialpartner Rahmenbedingungen, modernisieren Lehrberufe, entwickeln neue und wirken bei Lehrabschlussprüfungen, Förderungen und Kontrollen mit.",[("w7",4)])
BUCKET("e-akoegb",[12],"AK oder ÖGB?",["AK","ÖGB"],[("Gesetzliche Mitgliedschaft",0),("Freiwillige Mitgliedschaft",1),("Lohn- und Gehaltsabschlüsse, Kollektivverträge",1),("Rechtsberatung und Konsumentenschutz",0),("Kampforganisation",1),("Interessenvertretung vor allem gegenüber staatlichen Institutionen",0),("Betreuung der Betriebsräte",1)],"Die AK ist eine gesetzliche Interessenvertretung mit Expert*innenstab, die vor allem gegenüber dem Staat auftritt. Der ÖGB ist ein freiwilliger Verein, verhandelt Kollektivverträge und kann als Kampforganisation auch streiken.",[("w7",10)])
MC("e-ak",[],"Wie viele Mitglieder hat die Bundesarbeitskammer laut Folie?","3,736.000",["370.000","1,2 Millionen","8 Millionen"],"Mitglied sind alle Arbeitnehmer*innen kraft Gesetzes. Die AK beschäftigt 2.700 Expert*innen und berät ihre Mitglieder in vielen Lebenslagen.",[("w7",6)])
MULTI("e-spumfeld",[12],"Was hat das Umfeld der Sozialpartnerschaft verändert?",["Entscheidungen fallen verstärkt auf EU-Ebene","Flexibilisierung der Arbeitswelt","Digitalisierung","Neue Konkurrenz der Expert*innen"],["Mehr Industriejobs","Sinkende Bedeutung der EU"],"Dazu kommen Globalisierung und Machtverschiebungen innerhalb der Sozialpartnerschaft. Bedroht ist sie außerdem durch Rechtspopulismus und Neoliberalismus.",[("w7",11),("w7",3)])

# Armut
BUCKET("e-armut",[13],"Absolute oder relative Armut?",["absolute Armut","relative Armut"],[("Probleme, das Überleben zu sichern",0),("Hunger",0),("Mindestmaß an Teilhabe nicht erreicht",1),("Abhängig vom Medianeinkommen",1),("Unabhängig vom sozialen Umfeld",0)],"Absolute Armut gefährdet das Überleben, relative Armut schließt von der gesellschaftlichen Teilhabe aus. In Österreich ist vor allem relative Armut das Thema.",[("w9",3)])
TF("e-armut",[13],"Ein Betrag, der absolute Armut verhindert, verhindert in Österreich auch relative Armut.",False,"Falsch. Die Folie zeigt: Ein Betrag kann das Überleben sichern und trotzdem weit unter dem liegen, was für Teilhabe nötig ist. Relative Armut misst sich am Umfeld, etwa am Medianeinkommen.",[("w9",3)])
MC("e-messen",[13],"Wie wird die Armutsgrenze nach EU-SILC für größere Haushalte angepasst?","Plus 50 % für eine zweite erwachsene Person, plus 30 % pro Kind",["Plus 100 % für jede weitere Person","Plus 30 % für Erwachsene, plus 50 % pro Kind","Gar nicht, sie gilt pro Haushalt"],"Größere Haushalte teilen Wohnung und vieles mehr, darum steigt der Bedarf nicht proportional. Die Schwelle für Alleinstehende wird um 50 % für eine zweite erwachsene Person und um 30 % pro Kind erhöht.",[("w9",4)])
MC("e-messen",[13],"Wie viele Menschen in Österreich gelten laut EU-SILC als armutsgefährdet?","1.441.000, das sind 15,9 %",["361.000, das sind 8,9 %","261.000","Rund 5 %"],"Davon sind 360.000 Kinder. 361.000 Menschen sind trotz Erwerbstätigkeit armutsgefährdet, das sind 8,9 % der Erwerbstätigen.",[("w9",4)])
MC("e-messen",[13],"Was meint working poor?","Menschen, die trotz Erwerbstätigkeit armutsgefährdet sind",["Arbeitslose in Schulungen","Pensionist*innen mit Zuverdienst","Menschen in geschützten Werkstätten"],"Working poor sind armutsgefährdet, obwohl sie arbeiten. In Österreich betrifft das laut Folie 8,9 % der Erwerbstätigen.",[("w9",4)])
TF("e-messen",[13],"Die Armutsgefährdungsschwelle sagt aus, ob sich die notwendigen Ausgaben eines Haushalts ausgehen.",False,"Falsch. EU-SILC vergleicht nur Einkommen. Ob sich Miete, Energie und Lebensmittel damit ausgehen, zeigen erst Referenzbudgets, die die notwendigen Ausgaben auflisten.",[("w9",4),("w9",6)])
BUCKET("e-refbudget",[13],"EU-SILC oder Referenzbudgets?",["EU-SILC","Referenzbudgets"],[("Misst vorhandenes Haushaltseinkommen",0),("Gibt notwendige Ausgaben an",1),("Liefert Daten für politische Entscheidungen",0),("Orientierungshilfe für Schuldner*innen",1),("Keine Aussage über leistbare Ausgaben",0),("Keine Quantifizierung der Betroffenheit",1)],"Beide Ansätze ergänzen sich: EU-SILC zeigt, wie viele Menschen wenig Einkommen haben, Referenzbudgets zeigen, wie viel man zum Leben braucht.",[("w9",6)])
MULTI("e-risiko",[13],"Welche Gruppen sind laut EU-SILC 2024 besonders stark armutsgefährdet?",["Arbeitslose","Ein-Eltern-Haushalte","Menschen mit Staatsbürgerschaft außerhalb von EU/EFTA","Aus gesundheitlichen Gründen nicht Erwerbstätige"],["Paare ohne Kinder","Personen mit mittlerer Qualifikation"],"Diese Gruppen liegen weit über dem Durchschnitt von 14,3 %. Paare ohne Kinder haben mit 6 % das niedrigste Risiko.",[("w9",5)])
TF("e-existenz",[13],"Notstandshilfe, Sozialhilfe und Ausgleichszulage liegen laut Folie unter der Armutsgefährdungsschwelle.",True,"Stimmt. Der Vergleich auf der Folie zeigt, dass die existenzsichernden Leistungen unter der Armutsgefährdungsschwelle und unter dem Referenzbudget liegen. Ob sie die Existenz tatsächlich sichern, stellt die Folie darum in Frage.",[("w9",8)])

# Sozialhilfe
MULTI("e-wozush",[14],"Wozu braucht es laut Folie die Sozialhilfe?",["Armut lindern als letztes soziales Netz","Armutskarrieren von Kindern verhindern","Den Wirtschaftskreislauf ankurbeln","Lohndruck verringern"],["Arbeitslosigkeit verbieten","Steuern senken"],"Sozialhilfe fließt praktisch zur Gänze in den Wirtschaftskreislauf zurück und stärkt die Inlandsnachfrage. Und weil Druck auf Arbeitslose auch Druck auf Beschäftigte bedeutet, schützt eine gute Sozialhilfe indirekt auch die Löhne.",[("w9",12)])
MC("e-wozush",[14],"Warum verringert eine ausreichende Sozialhilfe laut Folie den Lohndruck?","Druck auf Arbeitslose wird zu Druck auf Beschäftigte und führt zu Unterbietung im Niedriglohnsektor",["Weil sie die Löhne gesetzlich festlegt","Weil Beziehende nicht arbeiten dürfen","Weil sie von Unternehmen bezahlt wird"],"Müssen Arbeitslose jede Arbeit annehmen, etwa gemeinnützige Arbeit ohne Kollektivvertrag, entsteht Konkurrenz für reguläre Jobs. Das drückt die Löhne im Niedriglohnsektor.",[("w9",12)])
TF("e-wozush",[14],"Armut wird laut Folie oft vererbt: Aus armen Kindern werden arme Erwachsene.",True,"Stimmt. Darum soll die Sozialhilfe Armutskarrieren von Kindern verhindern. Armut in der Kindheit wirkt über Bildung, Gesundheit und Chancen bis ins Erwachsenenalter.",[("w9",12)])
MC("e-sh",[14],"Wie ist die Sozialhilfe als Pauschalleistung aufgeteilt?","60 % für den Lebensunterhalt, 40 % für Wohnen",["50 % und 50 %","80 % Lebensunterhalt, 20 % Wohnen","Nur Wohnen"],"Der Wohnkostenanteil von 40 % ist auch in der Reform 2026 Thema: Er bleibt hoch und muss nachgewiesen werden.",[("w9",13),("w9",17)])
MULTI("e-sh",[14],"Was gilt für die Sozialhilfe?",["Subsidiär, nur ohne ausreichende andere Ansprüche","Als bundesweite Maximalleistung konzipiert","Höchstens 12-mal im Jahr","Nachfolge der Bedarfsorientierten Mindestsicherung"],["14-mal im Jahr wie die Ausgleichszulage","Ohne Prüfung anderer Ansprüche"],"Die Sozialhilfe ist das letzte soziale Netz. Ihre Höhe ist an die Ausgleichszulage angelehnt, wird aber nur 12-mal statt 14-mal im Jahr ausgezahlt.",[("w9",13)])
MC("e-shfakten",[14],"Wie groß ist der Anteil der Sozialhilfe an den gesamten Sozialausgaben?","0,82 %",["8,2 %","Rund ein Viertel","Rund die Hälfte"],"Die Folie fragt: Ist die Sozialhilfe zu teuer? Mit 0,82 % ist sie ein sehr kleiner Posten: 1,3 von 161,5 Milliarden Euro im Jahr 2024.",[("w9",24)])
TF("e-shfakten",[14],"Die meisten Sozialhilfe-Bezieher*innen sind arbeitslos und arbeitsfähig.",False,"Falsch. Nur rund ein Drittel (36 %) ist arbeitslos und könnte arbeiten, 8 % arbeiten bereits. Die übrigen sind zu jung, zu alt, krank oder betreuen Kleinkinder.",[("w9",23)])
MC("e-shfakten",[14],"Was trifft auf die Sozialhilfe in Wien laut Folie zu?","82 % sind Aufstocker*innen, die zusätzlich zu Einkommen oder AMS-Leistung beziehen",["Asylwerber*innen haben Anspruch","Die Zahl der Beziehenden steigt stark","Sie wird 14-mal im Jahr ausgezahlt"],"Die meisten Beziehenden in Wien haben also ein Einkommen oder eine AMS-Leistung, die nicht reicht. Österreichweit ging die Zahl seit 2017 um 14 % zurück; Asylwerber*innen haben keinen Anspruch.",[("w9",15)])

# Sozialhilfe NEU
MULTI("e-shneu",[15],"Was bleibt oder kommt mit der Sozialhilfe NEU bei Wohnen und Kindern?",["Der Wohnkostenanteil von 40 % muss nachgewiesen werden","Ein Korridor bei den Kinderrichtsätzen","Vereinheitlichung nach unten bei Familien mit 5 oder mehr Kindern"],["Eine Kindergrundsicherung","Eine bundesweite Wohnbeihilfe"],"Die im Regierungsprogramm vorgesehene Kindergrundsicherung wird nicht umgesetzt. Über den Wohnkostenanteil hinaus gibt es keine bundesweite Regelung, das bleibt den Ländern überlassen.",[("w9",17)])
TF("e-shneu",[15],"Die Sozialhilfe NEU baut auf dem Sozialhilfegrundsatzgesetz von 2019 auf.",True,"Stimmt. Dieses Gesetz enthielt schon viele von Hilfsorganisationen kritisierte Verschlechterungen, vor allem für Paare und WGs. Die Reform ändert diese Basis nicht grundsätzlich.",[("w9",17)])
MC("e-shneu",[15],"Wie wirkt der neue Korridor bei den Kinderrichtsätzen?","Die Untergrenze pro Kind fällt mit der Kinderzahl scharf ab, nach dem Modell Niederösterreich und Oberösterreich",["Alle Kinder bekommen gleich viel mehr","Ab dem zweiten Kind gibt es nichts mehr","Die Länder dürfen nichts mehr festlegen"],"Der Entwurf legt Mindest- und Höchstsätze pro Kind fest; die Mindestsätze sinken mit jedem weiteren Kind. Laut Folie ist die Untergrenze kaum wirksam, die Obergrenze wirkt stärker, etwa in Wien und Vorarlberg.",[("w9",18),("w9",19)])
MULTI("e-shbeh",[15],"Welche Verbesserungen bringt die Sozialhilfe NEU für Menschen mit Behinderung?",["Kein Unterhalt von den Eltern ab 25 Jahren","Doppelter Vermögensfreibetrag","Keine Anrechnung von Pflegegeld"],["Unbegrenzter Bezug ohne Prüfung","Automatische Pension"],"Pflegegeld wird weder bei der Person mit Behinderung noch bei der pflegenden Person angerechnet. Das sind laut Folie wichtige Verbesserungen.",[("w9",20)])
MC("e-shbeh",[15],"Ab wann gilt nach der Reform die Arbeitspflicht für Eltern?","Ab dem 2. Geburtstag des Kindes, wenn Kinderbetreuung verfügbar ist",["Ab dem 3. Geburtstag wie bisher","Ab der Geburt","Ab Schuleintritt"],"Bisher galt die Arbeitspflicht ab dem 3. Geburtstag. Die Folie sieht in der Vorverlegung Probleme für die Praxis, weil passende Betreuungsplätze oft fehlen.",[("w9",20)])
TF("e-shbeh",[15],"Ein Zuschlag für Alleinerziehende wird mit der Reform verpflichtend.",True,"Stimmt. Bisher gab es ihn in allen Bundesländern außer Burgenland, Tirol und Wien. Er sinkt mit jedem weiteren Kind.",[("w9",20)])
MC("e-sharbeit",[15],"Wie ist die Sozialhilfe NEU für Arbeitsfähige aufgebaut?","Als strenges 3-stufiges Regime mit Fixsätzen, höhere Stufen nur mit dauerhafter Teilnahme an Maßnahmen",["Als einheitlicher Höchstsatz für alle","Ohne Bedingungen in voller Höhe","Nur als Sachleistung"],"Die Stufen setzen voraus, dass Betroffene dauerhaft an Integrations- und Arbeitsmarktmaßnahmen von ÖIF oder AMS teilnehmen. Der Zuschlag zur ersten Stufe kommt erst nach 4 Monaten Teilnahme.",[("w9",21),("w9",22)])
MC("e-sharbeit",[15],"Was ist für die volle Höhe der Sozialhilfe für Arbeitsfähige nötig?","Vollversicherte Erwerbstätigkeit wie für einen Anspruch auf Arbeitslosengeld: 13 Wochen unter 25, 26 Wochen ab 25",["Ein Deutschzertifikat allein","Ein Jahr Wartezeit","Ein Antrag beim Gemeindeamt"],"Erst wer so lange vollversichert gearbeitet hat, bekommt die volle Höhe. Nach Ablauf der 3-jährigen Integrationsphase gibt es nur Härtefallregelungen, die den Ländern überlassen sind.",[("w9",22)])
MULTI("e-sharbeit",[15],"Welche Sanktionen drohen Arbeitsfähigen in der Sozialhilfe NEU?",["Entfall der Leistung","Rückzahlung","Verwaltungsstrafen"],["Gefängnisstrafe","Ausweisung"],"Schon bisher gab es Arbeitspflicht mit Leistungskürzungen. Neu sind Entfall, Rückzahlung und Verwaltungsstrafen.",[("w9",21)])
TF("e-sharbeit",[15],"Die Reform sieht Angebote vor, mitgebrachte Qualifikationen anerkennen zu lassen.",False,"Falsch. Die Maßnahmen umfassen Deutschlernangebote und Trainings. Angebote zur Anerkennung mitgebrachter Qualifikationen oder zum Erwerb neuer für einen nachhaltigen Arbeitsmarkteinstieg sind laut Folie nicht vorgesehen.",[("w9",21)])

# Armutsbekämpfung
BUCKET("e-bekaempf",[16],"Primärverteilung oder Sekundärverteilung?",["Primärverteilung","Sekundärverteilung"],[("Existenzsicherndes Lohnniveau",0),("Regeln für den Wettbewerb",0),("Kostenlose Kinderbetreuung",1),("Arbeitslosenversicherung",1),("Durchlässiges Bildungssystem",0)],"Die Primärverteilung betrifft die Arbeitseinkommen, also was am Markt verdient wird, und die Infrastruktur. Die Sekundärverteilung gleicht danach über Sach- und Transferleistungen aus.",[("w9",25)])
TF("e-bekaempf",[16],"Politik, die erst eingreift, wenn Armut bereits besteht, greift laut Folie zu kurz.",True,"Stimmt. Wirksame Armutsbekämpfung setzt schon bei Löhnen, Wettbewerbsregeln und Bildung an, nicht erst bei der Sozialhilfe.",[("w9",25)])
MC("e-bekaempf",[16],"Welches Bewusstsein ist laut Folie für die Armutsbekämpfung notwendig?","Dass Armut ein gesellschaftliches Problem ist und kein individuelles",["Dass Armut selbst verschuldet ist","Dass Armut in Österreich nicht vorkommt","Dass Spenden reichen"],"Wird Armut als individuelles Versagen gesehen, folgen Druck und Kontrolle. Wird sie als gesellschaftliches Problem verstanden, folgen strukturelle Maßnahmen.",[("w9",26)])

# Mitleidsökonomie
MC("e-txt-mitleid",[17],"Welchen Wandel markiert die Mitleidsökonomie?","Von staatlicher Armutsbekämpfung zu zivilgesellschaftlicher Armutslinderung",["Von Spenden zu Rechtsansprüchen","Von Märkten zu Planwirtschaft","Von Pensionen zu Sozialhilfe"],"Tafeln, Kleiderkammern und Sozialkaufhäuser verteilen überschüssige Güter. Sie lindern akute Not, ersetzen aber keine staatliche Existenzsicherung.",[("wp",2)])
MC("e-txt-mitleid",[17],"Was ist asymmetrische Reziprozität?","Die milde Gabe verpflichtet Hilfesuchende zur Dankbarkeit, statt einen Rechtsanspruch zu geben",["Gleicher Tausch von Waren","Gegenseitige Hilfe unter Nachbar*innen","Steuerliche Förderung von Spenden"],"Wer etwas geschenkt bekommt, steht in einem Machtgefälle: Er oder sie ist zur Dankbarkeit verpflichtet und kann nichts einfordern. Darin liegt die Kernkritik: Gabe statt Rechtsanspruch.",[("wp",2),("wp",4)])
BUCKET("e-txt-mitleid",[17],"Welche Sphäre des Wohlfahrtsmix trägt so zur Mitleidsökonomie bei?",["Zivilgesellschaft","Markt","Staat"],[("Ehrenamt und Philanthropie",0),("Unternehmen sparen Entsorgungskosten",1),("Steuervorteile und Image für Firmen",1),("Jobcenter verweisen faktisch auf Tafeln",2),("Förderung über Beschäftigungsmaßnahmen",2)],"Die drei Sphären greifen ineinander: Ehrenamtliche verteilen, Unternehmen liefern Überproduktion und profitieren, der Staat fördert und verweist auf die Angebote. So wird das Subsidiaritätsprinzip auf ungesicherte Hilfen ausgeweitet.",[("wp",2)])
TF("e-txt-mitleid",[17],"Laut Text bekämpft die Mitleidsökonomie die strukturellen Ursachen von Armut.",False,"Falsch. Sie mildert akute Not, bekämpft aber keine strukturellen Ursachen und entbindet den Wohlfahrtsstaat schrittweise von seiner Verantwortung zur Existenzsicherung.",[("wp",3)])

# Missbrauchsdiskurse
MC("e-txt-miss",[18],"Was meint Non-Take-Up?","Zustehende Sozialleistungen werden nicht in Anspruch genommen",["Leistungen werden missbräuchlich bezogen","Leistungen werden doppelt ausgezahlt","Anträge werden abgelehnt"],"Gründe sind Scham, Unkenntnis, Komplexität oder Angst vor Stigmatisierung. Laut Text betrifft das oft 30 bis 50 %, viel mehr als tatsächlicher Missbrauch.",[("wp",3),("wp",4)])
TF("e-txt-miss",[18],"Tatsächlicher Leistungsmissbrauch ist laut Text empirisch verschwindend gering.",True,"Stimmt. In der Praxis dominiert das Gegenteil: Menschen beziehen Leistungen nicht, die ihnen zustehen. Missbrauchsdebatten erfüllen trotzdem politische Funktionen.",[("wp",3)])
MULTI("e-txt-miss",[18],"Welche Funktionen erfüllt die Abwertung Armutsbetroffener als unwürdige Arme laut Text?",["Reservearmee zur Lohnsenkung","Stabilisierung von Normen durch Abschreckung","Legitimierung der sozialen Hierarchie"],["Mehr Rechtsansprüche für Arme","Bessere Daten über Armut"],"Wird Armut auf individuelles Versagen zurückgeführt, erscheint die bestehende Hierarchie als gerecht. Gleichzeitig wirkt die Abschreckung auf alle, die arbeiten.",[("wp",3)])
MC("e-txt-miss",[18],"Worauf verweist laut Text die Skandalisierung von Sozialhilfebezieher*innen bei gleichzeitiger Verharmlosung von Steuerbetrug?","Auf strukturellen Klassismus",["Auf Sparsamkeit des Staates","Auf hohe Missbrauchsquoten","Auf Datenschutz"],"Klassismus ist Diskriminierung aufgrund der sozialen oder ökonomischen Position. Steuerbetrug ist volkswirtschaftlich gravierender, wird aber weniger skandalisiert.",[("wp",3),("wp",4)])
MULTI("e-txt-miss",[18],"Welche Lösungsansätze nennt der Text zu Missbrauchsdiskursen?",["Aufklärung über reale Daten","Abbau von Zugangsbarrieren","Entstigmatisierung"],["Mehr Kontrollen","Kürzung aller Leistungen"],"Weil Non-Take-Up das größere Problem ist, sollen Zugänge erleichtert und Stigma abgebaut werden. Reale Daten sollen den Mythos vom verbreiteten Missbrauch entkräften.",[("wp",3)])

# Fallketten
CHAIN("e-sharbeit",[14,15],"Frau D. und die Sozialhilfe NEU","Frau D. ist 31, alleinerziehend mit einem zweijährigen Kind, und bezieht Sozialhilfe zusätzlich zu einem kleinen Teilzeiteinkommen. Ein Kindergartenplatz wäre verfügbar.",[
 ("Wie nennt die Folie Menschen wie Frau D., die zusätzlich zu einem Einkommen Sozialhilfe beziehen?","Aufstocker*innen",["Langzeitbeschäftigungslose","Frontline-Worker"],"In Wien sind 82 % der Beziehenden Aufstocker*innen. Frau D. arbeitet also, ihr Einkommen reicht aber nicht.",[("w9",15)]),
 ("Muss Frau D. nach der Reform Arbeit suchen?","Ja, die Arbeitspflicht gilt schon ab dem 2. Geburtstag des Kindes, wenn Betreuung verfügbar ist",["Nein, erst ab dem 3. Geburtstag","Nein, Alleinerziehende sind immer befreit"],"Bisher galt die Pflicht erst ab dem 3. Geburtstag. Die Folie sieht in der Vorverlegung Probleme für die Praxis.",[("w9",20)]),
 ("Welche Verbesserung bringt die Reform für sie?","Einen verpflichtenden Zuschlag für Alleinerziehende",["Eine Kindergrundsicherung","Einen Wegfall der Arbeitspflicht"],"Der Zuschlag wird bundesweit verpflichtend; bisher fehlte er im Burgenland, in Tirol und in Wien. Die Kindergrundsicherung kommt dagegen nicht.",[("w9",20),("w9",17)]),
 ("Was davon ist laut Folie ein Grund, warum Sozialhilfe für Kinder wie ihres wichtig ist?","Sie soll Armutskarrieren verhindern, weil Armut vererbt wird",["Sie ersetzt den Kindergarten","Sie ist an gute Noten gebunden"],"Aus armen Kindern werden oft arme Erwachsene. Die Sozialhilfe als letztes Netz soll das unterbrechen.",[("w9",12)]),
],"Der Fall verbindet die Gründe für die Sozialhilfe mit den konkreten Änderungen der Reform 2026. Für Alleinerziehende bringt sie einen Zuschlag, aber auch eine frühere Arbeitspflicht.")
CHAIN("e-prekaer",[8,9,11],"Herr T. verliert seinen Job","Herr T., 45, war 20 Jahre Facharbeiter in Vollzeit. Nach einer Betriebsschließung ist er arbeitslos, seine Frau arbeitet 20 Stunden im Handel, sie haben zwei Kinder.",[
 ("War Herr T. vorher atypisch beschäftigt?","Nein, er hatte ein Normalarbeitsverhältnis",["Ja, weil er Facharbeiter war","Ja, weil seine Frau Teilzeit arbeitet"],"Vollzeit, unbefristet, kollektivvertraglich bezahlt: Das ist das Normalarbeitsverhältnis. Die Teilzeit seiner Frau ist ihre eigene, atypische Beschäftigung.",[("w4",11)]),
 ("Wie viel Arbeitslosengeld bekommt er ungefähr?","55 % seines bisherigen Nettoeinkommens",["92 bis 95 % seines Gehalts","Den Sozialhilfe-Richtsatz"],"Das Arbeitslosengeld ist eine Versicherungsleistung und hängt vom bisherigen Einkommen ab.",[("w6",1)]),
 ("Muss er in den ersten Wochen jede Stelle annehmen?","Nein, in den ersten 100 Tagen gilt Berufsschutz, beim Entgelt 120 Tage mindestens 80 %",["Ja, ab dem ersten Tag","Nein, er muss nie eine Stelle annehmen"],"Berufs- und Entgeltschutz sollen verhindern, dass Arbeitslose sofort in schlechtere Jobs gedrängt werden. Danach werden die Regeln strenger.",[("w6",1)]),
 ("Ist der Haushalt jetzt eher prekär?","Möglich, denn Prekarität hängt vom Haushaltseinkommen und der Arbeitsplatzsicherheit ab",["Nein, weil er vorher ein Normalarbeitsverhältnis hatte","Nein, prekär sind nur Selbständige"],"Prekarisierung ist unabhängig vom Normalarbeitsverhältnis und eine Frage der Lebensumstände. Mit Arbeitslosengeld und einem Teilzeiteinkommen für vier Personen kann der Haushalt in Armutsgefährdung geraten.",[("w5",7),("w5",8)]),
],"Der Fall zeigt den Unterschied zwischen der Form der Beschäftigung und der Lebenslage. Auch nach einem Normalarbeitsverhältnis kann ein Haushalt prekär werden.")

# Begriffe
for t,x,s in [
 ("Sekundäre Einkommensverteilung","Korrektur der Marktergebnisse durch Sozialpolitik.",[("w2",7)]),
 ("Aktivierender Sozialstaat","Verlangt Flexibilität, Aktivität und Eigenverantwortung im Sinn gesellschaftlicher Produktivität.",[("w2",2)]),
 ("Gouvernementalität","Regieren über die freiwillige Selbstführung der Menschen.",[("wp",4)]),
 ("Aktivierungspädagogik","Kritikbegriff: Soziale Arbeit richtet sich auf die Verwertbarkeit der Adressat*innen am Markt aus.",[("wp",4)]),
 ("Mehrfachmandat","Spannungsfeld zwischen Staat/Träger, Adressat*innen und Berufsethik.",[("wp",4)]),
 ("Leistungsfähigkeitsprinzip","Beitrag nach der ökonomischen Leistungsfähigkeit.",[("w3",11)]),
 ("Äquivalenzprinzip","Beitrag nach dem Vorteil aus der Leistung.",[("w3",11)]),
 ("Antizyklisch","Konjunkturpolitik, die einer Entwicklung entgegenwirkt.",[("w3",5)]),
 ("Normalarbeitsverhältnis","Vollzeit, unbefristet, abgesichert, stabil.",[("w4",11)]),
 ("Atypisierung","Abweichung vom Normalarbeitsverhältnis, ohne Blick auf die Lebensumstände.",[("w4",12)]),
 ("Prekarisierung","Unsichere Lebenslage nach Haushaltseinkommen, Arbeitsplatzsicherheit und privaten Faktoren.",[("w5",7)]),
 ("Zweiter Arbeitsmarkt","Befristete, geförderte Plätze zur Vorbereitung auf den ersten Arbeitsmarkt.",[("w6",10)]),
 ("Dritter Arbeitsmarkt","Dauerhaft geförderte, geschützte Arbeitsplätze.",[("w6",11)]),
 ("Sozialpartnerschaft","Freiwillige Zusammenarbeit von WKÖ, LKÖ, BAK und ÖGB untereinander und mit der Regierung.",[("w7",1),("w7",2)]),
 ("Relative Armut","Mindestmaß an gesellschaftlicher Teilhabe nicht erreicht.",[("w9",3)]),
 ("Working poor","Trotz Erwerbstätigkeit armutsgefährdet.",[("w9",4)]),
 ("Referenzbudget","Liste der notwendigen Ausgaben eines Haushalts.",[("w9",6)]),
 ("Aufstocker*in","Bezieht Sozialhilfe zusätzlich zu Einkommen oder AMS-Leistung.",[("w9",15)]),
 ("Asymmetrische Reziprozität","Gabe verpflichtet zur Dankbarkeit statt Rechtsanspruch.",[("wp",4)]),
 ("Non-Take-Up","Nichtinanspruchnahme zustehender Leistungen.",[("wp",4)]),
 ("Klassismus","Diskriminierung aufgrund der sozialen oder ökonomischen Position.",[("wp",4)]),
]: TERM(t,x,s)

TRAP("Gruppe A, B und Gruppe E, F: andere Schwerpunkte","Gruppe E, F hat andere Folien als Gruppe A, B. Arbeitslosengeld und Notstandshilfe stimmen inhaltlich überein (55 %, 92 bis 95 %). Die Gerechtigkeitsprinzipien sind anders gefasst: Gruppe E, F nennt Leistungs-, Bedarfs-, Gleichheits- und Statusprinzip, Gruppe A, B (wie auch C, D) Bedarfs-, Leistungs- und Besitzstandsgerechtigkeit. Lerne für deine Prüfung die Begriffe deiner Gruppe.",[("w2",10),("s2",4),("m2",5)])
TRAP("Armutsgefährdung: 15,9 % oder 14,3 %?","Die Folie zur Messung nennt 1.441.000 Armutsgefährdete, 15,9 %. Die Grafik „Wer ist armutsgefährdet?“ beruht auf EU-SILC 2024 und nennt als österreichischen Durchschnitt 14,3 %. Die Werte stammen aus verschiedenen Erhebungsjahren.",[("w9",4),("w9",5)])
TRAP("Langzeitarbeitslos ist nicht langzeitbeschäftigungslos","Langzeitbeschäftigungslos ist man ab 1 Jahr, auch wenn zwischendurch Kurse lagen. Bei der Langzeitarbeitslosigkeit unterbricht schon eine Kursmaßnahme die Dauer. Nicht verwechseln.",[("w5",13)])
