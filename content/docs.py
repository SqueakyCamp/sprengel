"""Alle Dokumente der Grundsicherungs-LVs. id -> (Datei unter source/gs/, Anzeigename, Zusatz?)"""
DOCS = {
  # Materielle Sicherung
  "msp": ("SA29VZPräsentation_MatSi__202610.pdf", "MATS Präsentation", False),
  "msk": ("Edits - Materielle Sicherung_Skriptum_WiSe2026_27.pdf", "MATS Skriptum", False),
  # Recht
  "rv": ("Verfassung 2026_neu.pdf", "Recht: Folien Verfassung", False),
  "r2": ("Skript Grundsicherung Teil 2 _2026_2027.pdf", "Recht: Skript Teil 2", False),
  "r3": ("Skript Grundsicherung Teil 3 _2026_2027.pdf", "Recht: Skript Teil 3", False),
  "f2": ("Antworten 2. fl-einheit.pdf", "Fernlehre 2", False),
  "f3": ("Antworten 3 fl-einheitl.pdf", "Fernlehre 3", False),
  "f4": ("Antworten 4. fl-einheit.pdf", "Fernlehre 4", False),
  "f5": ("Antworten 5. fl-einheit.pdf", "Fernlehre 5", False),
  "f6": ("Antworten 6. fl-einheit.pdf", "Fernlehre 6", False),
  "f7": ("Antworten 7 fl-einheitl.pdf", "Fernlehre 7", False),
  "fs": ("Pruefungsfragestunde_Recht_der_sozialen_Arbeit.pdf", "Recht: Prüfungsfragestunde (Mitschrift)", False),
  "fz": ("Pruefungsfragestunde_Recht_der_sozialen_Arbeit_2.pdf", "Recht: Prüfungsfragestunde 2 (Mitschrift)", False),
  "fa": ("Recht Fragen voriges Jahr.pdf", "Recht: Altfragen und Inhalte voriges Jahr (Mitschrift)", False),
  # Sozialpolitik
  "s1": ("WS26 SOPOL Einheit 1.pdf", "SoPol Einheit 1", False),
  "s2": ("WS26 SOPOL Einheit 2.pdf", "SoPol Einheit 2", False),
  "s3": ("WS26 SOPOL Einheit 3.pdf", "SoPol Einheit 3", False),
  "s4": ("WS26 SOPOL Einheit 4.pdf", "SoPol Einheit 4", False),
  "s5": ("WS26 SOPOL Einheit 5 Arbeitsmarktpolitik.pdf", "SoPol Einheit 5", False),
  "s6": ("WS26 SOPOL Einheit 6.pdf", "SoPol Einheit 6", False),
  "s7": ("WS26 SOPOL Einheit 7_aktualisiert.pdf", "SoPol Einheit 7: Klima", False),
  "s8": ("WS26 SOPOL Einheit 8.pdf", "SoPol Einheit 8: Gesundheit", False),
  "s9": ("WS26 SOPOL letzte einheit.pdf", "SoPol Wiederholung (letzte Einheit)", False),
  # Sozialpolitik Gruppe E (Norman Wagner), über other/Jakob am 29.11.2026. Einheit VIII fehlt in der Lieferung.
  "w1": ("SOPOL_I - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit I", False),
  "w2": ("SOPOL_II - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit II", False),
  "w3": ("SOPOL_III - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit III", False),
  "w4": ("SOPOL_IV - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit IV", False),
  "w5": ("SOPOL_V - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit V", False),
  "w6": ("SOPOL_VI - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit VI", False),
  "w7": ("SOPOL_VII - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit VII", False),
  "w9": ("SOPOL_IX_X - FINAL - Wagner Norman - WS 2026.pdf", "SoPol E: Einheit IX und X", False),
  "wp": ("pruefungstexte_zusammenfassung.pdf", "SoPol E: Prüfungstexte (Zusammenfassung)", False),
  # Sozialpolitik Gruppe C, D (Clara Moder), über other/Jakob am 01.12.2026 als ein PDF, hier je Einheit getrennt (Seite = Folie).
  "m1": ("SOPOL_CD_Moder_1.pdf", "SoPol C, D: Einheit 1", False),
  "m2": ("SOPOL_CD_Moder_2.pdf", "SoPol C, D: Einheit 2", False),
  "m3": ("SOPOL_CD_Moder_3.pdf", "SoPol C, D: Einheit 3", False),
  "m4": ("SOPOL_CD_Moder_4.pdf", "SoPol C, D: Einheit 4", False),
  "m5": ("SOPOL_CD_Moder_5.pdf", "SoPol C, D: Einheit 5", False),
  "m6": ("SOPOL_CD_Moder_6.pdf", "SoPol C, D: Einheit 6", False),
  "m7": ("SOPOL_CD_Moder_7.pdf", "SoPol C, D: Einheit 7", False),
  "zb": ("Bettinger 2010.pdf", "Zusatztext: Bettinger 2010", True),
  "zf": ("FALTER_20240612_SEITE_18.pdf", "Zusatztext: Falter 24/24", True),
  "zn": ("Nullmeier 2019 - Begründungen des Wohlfahrtsstaats.pdf", "Zusatztext: Nullmeier 2019", True),
  "zt": ("Tálos Obinger 2020, S. 9-23.pdf", "Zusatztext: Tálos/Obinger 2020", True),
  "zw": ("WuG_2023_3_02+WEB.pdf", "Zusatztext: Wirtschaft & Gesellschaft 2023", True),
  # Orientierung und Berufsfelder
  "ob": ("VO_OR_Berufsfelder_Skriptum_2026_27.pdf", "ORBE Skriptum", False),
  # Fälle
  "cr": ("Fallanalyseraster-1.pdf", "Fallanalyseraster", False),
  "c1": ("2026 Teamteaching_Fall 1 Herr Z..pdf", "Fall 1: Herr Z.", False),
  "c2": ("2026 Teamteaching_Fall 2 Herr K..pdf", "Fall 2: Herr K.", False),
  "c3": ("2026 Teamteaching_Fall 3 Herr M..pdf", "Fall 3: Herr M.", False),
  "c4": ("2026 Teamteaching_Fall 4 Herr B..pdf", "Fall 4: Herr B.", False),
  "c5": ("2026 Teamteaching_Fall 5 Frau M..pdf", "Fall 5: Frau M.", False),
  "c6": ("2026 Teamteaching_Fall 6 Herr F..pdf", "Fall 6: Herr F.", False),
  "c7": ("2026 Teamteaching_Fall 7 Herr C..pdf", "Fall 7: Herr C.", False),
  "c8": ("2026 Teamteaching_Fall 8 Frau E..pdf", "Fall 8: Frau E.", False),
  "c9": ("2026 Teamteaching_Fall 9 Frau K..pdf", "Fall 9: Frau K.", False),
  "cu": ("2026_Übungsfall.pdf", "Übungsfall: Frau S.", False),
  "cb": ("BA_Fall_Sozialzentrum.pdf", "Fall Sozialzentrum: Frau A.", False),
  # Individualhilfe (Magdalena Habringer), über other/Jakob am 01.12.2026. Folien LV1 bis LV7, dazu die Texte der LV.
  "h1": ("IH_LV1.pdf", "Individualhilfe: Folien LV1", False),
  "h2": ("IH_LV2.pdf", "Individualhilfe: Folien LV2", False),
  "h34": ("IH_LV34.pdf", "Individualhilfe: Folien LV3 und 4", False),
  "h5": ("IH_LV5.pdf", "Individualhilfe: Folien LV5", False),
  "h6": ("IH_LV6.pdf", "Individualhilfe: Folien LV6", False),
  "h7": ("IH_LV7.pdf", "Individualhilfe: Folien LV7", False),
  "h8": ("IH_LV8.pdf", "Individualhilfe: Folien LV8 (Hausbesuch)", False),
  "h9": ("IH_LV9.pdf", "Individualhilfe: Folien LV9 (Soziale Diagnostik, Ressourcen)", False),
  "hpe": ("IH_Pantucek2022.pdf", "Zusatztext (nicht Pflicht): Pantuček-Eisenbacher 2022, Grundlagen der Einzelfallhilfe", True),
  "hgt": ("IH_GrunwaldThiersch_Kap20.pdf", "Text: Grunwald/Thiersch 2018, Lebensweltorientierung", False),
  "hsc": ("IH_vSpiegelCharakteristika.pdf", "Text: von Spiegel, Charakteristika der Handlungsstruktur", False),
  "hsp": ("IH_vSpiegel422.pdf", "Text: von Spiegel, Situations- oder Problemanalyse", False),
  "hat": ("IH_Attia2016.pdf", "Zusatztext (nicht Pflicht): Attia 2016, Rassismustheoretische Perspektiven", True),
  "hfx": ("IH_FalldarstellungX.pdf", "Text: Falldarstellung Familie X (zu Attia)", False),
  "hmu": ("IH_Mueller.pdf", "Text: Müller, Sozialpädagogisches Können", False),
  "hga": ("IH_Galuske.pdf", "Text: Galuske, Multiperspektivische Fallarbeit", False),
  "hwa": ("IH_Watzlawick.pdf", "Text: Watzlawick u. a., Axiome der Kommunikation", False),
  "hsv": ("IH_SchulzvThun.pdf", "Text: Schulz von Thun, Vier Seiten einer Nachricht", False),
  "hhe": ("IH_Heimgartner.pdf", "Zusatztext (nicht Pflicht): Heimgartner, Lebensweltorientierung", True),
  "hku": ("IH_Kupfer2016.pdf", "Text: Kupfer 2016, Ressourcenarbeit", False),
  "hne": ("IH_Nestmann2008.pdf", "Text: Nestmann 2008, Ressourcenarbeit", False),
  "hgh": ("IH_Gerull2013.pdf", "Text: Gerull 2013, Hausbesuch", False),
  "hgd": ("IH_Gerull2014.pdf", "Zusatztext (nicht Pflicht): Gerull 2014, Dilemmata und Paradoxien bei Hausbesuchen", True),
  # WSRE (Irene Messinger) und Beratung, über other/Jakob am 24.12.2026.
  "y1": ("WSRE_Einheit1.pdf", "WSRE: Folien Einheit 1", False),
  "y2": ("WSRE_Einheit2.pdf", "WSRE: Folien Einheit 2 (Recherche)", False),
  "y3": ("WSRE_Einheit3.pdf", "WSRE: Folien Einheit 3 (KI)", False),
  "v1": ("WSRE_Video1.pdf", "WSRE: Transkript Video 1 (Wissenschaftlicher Schreibprozess)", False),
  "v2": ("WSRE_Video2.pdf", "WSRE: Transkript Video 2 (Themenfindung)", False),
  "v3": ("WSRE_Video3.pdf", "WSRE: Transkript Video 3 (Fragestellung und Forschungsfrage)", False),
  "v4": ("WSRE_Video4.pdf", "WSRE: Transkript Video 4 (Literaturrecherche)", False),
  "v5": ("WSRE_Video5.pdf", "WSRE: Transkript Video 5 (Recherche Sozialwissenschaften)", False),
  "v6": ("WSRE_Video6.pdf", "WSRE: Transkript Video 6 (Lesen)", False),
  "v7": ("WSRE_Video7.pdf", "WSRE: Transkript Video 7 (Exposé)", False),
  "v8": ("WSRE_Video8.pdf", "WSRE: Transkript Video 8 (Schreiben und Zitieren)", False),
  "v9": ("WSRE_Video9.pdf", "WSRE: Transkript Video 9 (Strukturierung)", False),
  "v10": ("WSRE_Video10.pdf", "WSRE: Transkript Video 10 (Überarbeitung)", False),
  "vz": ("WSRE_Zitierregeln.pdf", "WSRE: Zitierregeln des Departments (Version 04/2024)", False),
  "vx": ("WSRE_Expose.pdf", "WSRE: Dokument Exposé", False),
  "bg": ("BER_Grundlagen.pdf", "Beratung: Folien Grundlagen, Setting und Haltung", False),
  "be": ("BER_Emotionen.pdf", "Beratung: Folien Emotionen adressieren", False),
  "bi": ("BER_Informationen.pdf", "Beratung: Folien Informationen vermitteln", False),
  "bf": ("BER_Feedback.pdf", "Beratung: Folien Feedback", False),
  "bm": ("BER_Motivieren.pdf", "Beratung: Folien Motivieren", False),
  "bp": ("BER_WidullePhasen.pdf", "Text: Widulle 2012, Gesprächsphasen im Beratungsgespräch", False),
  "bc": ("BER_Culley.pdf", "Text: Culley 2015, Reflektierende Fertigkeiten (Abschrift)", False),
  "bs": ("BER_SystemischesFragen.pdf", "Text: Systemisches Fragen (Lehrbuchkapitel 15)", False),
  "br": ("BER_GoldWeinbergRohr.pdf", "Text: Gold/Weinberg/Rohr, Macht- und Rassismuskritik", False),
  "ke": ("BER_Erstgespraech.pdf", "Text: Widulle 2022, Erstgespräch", False),
  "kz": ("BER_Zielklaerung.pdf", "Text: Widulle 2022, Zielklärungsgespräch", False),
  "kk": ("BER_Kritik.pdf", "Text: Widulle 2022, Kritikgespräch", False),
  "ks": ("BER_SchlechteNachrichten.pdf", "Text: Widulle 2022, Schlechte-Nachrichten-Gespräch", False),
  "ka": ("BER_Angehoerige.pdf", "Text: Widulle 2022, Gespräch mit Angehörigen", False),
}
OCR = {"zb": "bettinger.ocr.json", "zt": "talos.ocr.json",
       "hmu": "IH_Mueller.ocr.json", "hga": "IH_Galuske.ocr.json", "hwa": "IH_Watzlawick.ocr.json", "hsv": "IH_SchulzvThun.ocr.json",
       "hhe": "IH_Heimgartner.ocr.json", "hku": "IH_Kupfer2016.ocr.json", "hne": "IH_Nestmann2008.ocr.json", "hgd": "IH_Gerull2014.ocr.json",
       "bs": "BER_SystemischesFragen.ocr.json", "br": "BER_GoldWeinbergRohr.ocr.json", "ke": "BER_Erstgespraech.ocr.json", "kz": "BER_Zielklaerung.ocr.json",
       "kk": "BER_Kritik.ocr.json", "ks": "BER_SchlechteNachrichten.ocr.json", "ka": "BER_Angehoerige.ocr.json"}
# Gedruckte Seitenzahl = PDF-Seite + Versatz (nur fuer die Anzeige; Verweise nutzen die PDF-Seite).
PAGEOFF = {"hpe": 3, "hgt": 302, "hsc": 23, "hsp": 113, "hat": 228, "hfx": 14, "ke": 153, "kz": 163, "ka": 179, "ks": 248, "kk": 256}
EXTRA = {k for k, v in DOCS.items() if v[2]}
# Web-Zusatzquellen: key -> (Titel, URL)
WEB = {
  "armut": ("Armutskonferenz: aktuelle Armuts- und Verteilungszahlen", "https://www.armutskonferenz.at/armut-in-oesterreich/aktuelle-armuts-und-verteilungszahlen.html"),
  # Gesetzestexte im RIS, fuer die Fernlehren 8 bis 11
  "kschg": ("RIS: Konsumentenschutzgesetz (§§ 1, 6, 25a bis 25d)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10002462"),
  "abgb": ("RIS: ABGB (§§ 234, 864a, 879, 922, 1118, 1295, 1355, 1356)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001622"),
  "mrg": ("RIS: Mietrechtsgesetz (§§ 1, 11, 29, 30, 33)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10002531"),
  "fagg": ("RIS: Fern- und Auswärtsgeschäfte-Gesetz (§§ 1, 3, 11)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20008847"),
  "io": ("RIS: Insolvenzordnung (§§ 28, 29, 43, 199)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001736"),
  "eheg": ("RIS: Ehegesetz (§ 98 Ausfallsbürgschaft)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001871"),
  "mschg": ("RIS: Mutterschutzgesetz (§§ 15, 15a Karenz)", "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008464"),
  "kja": ("Stadt Wien, MA 13: Folder Wiener Kinder- und Jugendarbeit (im Skriptum S. 86 zitiert)", "https://www.wien.gv.at/freizeit/bildungjugend/pdf/leporello-folder.pdf"),
  "shneu": ("Bundeskanzleramt: Ministerratsvortrag zur Sozialhilfe NEU", "https://www.bundeskanzleramt.gv.at/dam/jcr:4aedd2b4-539a-4e30-81e4-53fae18b6699/21a_1_mrv.pdf"),
}
# Nur zum Weiterlesen, daraus stammt keine Aussage in der App.
MORE = {
  "matsi": [("Fonds Soziales Wien", "https://www.fsw.at/"), ("Schuldenberatung Wien", "https://www.schuldenberatung.wien/"), ("Stadt Wien", "https://www.wien.gv.at/")],
  "recht": [("oesterreich.gv.at: Themen", "https://www.oesterreich.gv.at/de/themen"), ("Jusline", "https://www.jusline.at/"), ("RIS", "https://www.ris.bka.gv.at/")],
  "orbe": [("Fonds Soziales Wien", "https://www.fsw.at/"), ("Sozialinfo Wien", "https://sozialinfo.wien.at/"), ("Neustart", "https://www.neustart.at/")],
  "sopolc": [("Armutskonferenz", "https://www.armutskonferenz.at/armut-in-oesterreich/aktuelle-armuts-und-verteilungszahlen.html"), ("Referenzbudgets", "https://referenzbudgets.at/aktuelle-referenzbudgets/"), ("Bin ich reich?", "https://binichreich.at")],
  "sopol": [("Armutskonferenz", "https://www.armutskonferenz.at/armut-in-oesterreich/aktuelle-armuts-und-verteilungszahlen.html"), ("verteilung.at", "https://www.verteilung.at")],
}
# Zahlen, die nur in Grafiken stehen (von Hand abgelesen), damit die Zahlenpruefung sie kennt.
FIG = {
  ("s3", 13): "99,6 0,4 64,9 35,1 93,8 6,2 86,6 13,4 81,3 18,7 13,0 87,0 90,7 9,3",
  ("s3", 16): "75 20 5", ("s3", 18): "51 30 19", ("s3", 20): "40 34 26",
  ("s6", 11): "1.969.000 50,1 1.591.000 40,5 305.000 7,8 52.000 1,3 16.000 0,4",
  ("s6", 12): "3,1 5,8 20,7 1,5 35,6 0,7 5,7 9,1 17,7 2019",
  ("s6", 13): "49,3 44,0 28,0 31,1 34,3 45,9 1,6 1,4 2,2",
}
FIG[("s4", 19)] = "59 20 8 16 48 60 84 57 51 25 23 5 37 40 68 41 31"
# Gerechnete Werte aus den Fallbeispielen; stehen auf keiner Seite, sind aber geprueft: 1229,89-1050 und 1229,89+2*332,07; 40*30.
DERIVED = {"2,8", "179,89", "1.894,03", "1.200", "132,07", "1.494,03", "200"}  # dazu Fernlehre 9 D: 332,07-200 und 1229,89+2*132,07
# ETHOS-Tabelle im Skriptum ist ein Bild (Seite 83): Woerter fuer die Pruefung abgeschrieben.
FIG[("msk", 83)] = "Obdachlose Menschen öffentlichen Raum Verschlägen Brücken Notunterkünften Notschlafstellen Wärmestuben Wohnungsloseneinrichtungen Übergangswohnheime Asyle Herbergen Übergangswohnungen Frauenhäusern Frauenhäuser Einrichtungen MigrantInnen AsylwerberInnen Auffangstellen Quartiere ArbeitsmigrantInnen Institutionen entlassen Gefängnisse Strafanstalten Spitäler Heilanstalten Jugendheime Dauereinrichtungen Langzeitwohnheime ältere ambulante Wohnbetreuung Einzelwohnungen ungesicherten Wohnverhältnissen temporäre Unterkunft Freunden Bekannten Verwandten bestandsrechtliche Absicherung illegale Hausbesetzung Delogierung bedroht Gerichtliches Verfahren Auflösung Delogierungsbeschluss Enteignungsbeschluss Gewalt Strafanzeige Wegweisungsbeschluss Wohnprovisorien Wohnwägen Garagen Keller Dachböden Abbruchhäuser Zelte ungeeigneten Räumen Abbruchgebäuden überfüllten Räumen Mindestquadratmeter 1.1 2.1 3.1 3.2 3.3 4.1 5.1 5.2 6.1 6.2 6.3 7.1 7.2 8.1 8.2 8.3 9.1 9.2 9.3 10.1 11.1 11.2 11.3 12.1 13.1"
# SoPol Einheiten 7 und 8: Grafiken und Tabellen, die nur als Bild auf den Folien stehen (abgeschrieben).
FIG[("s7", 7)] = "Ökologische Belastungsgrenzen Klimakrise Unversehrtheit der Biosphäre Einbringung neuartiger Substanzen Ozonloch Partikelverschmutzung Ozeanversauerung Biogeochemische Kreisläufe Süßwasserverbrauch Landnutzungsänderungen"
FIG[("s7", 8)] = "Country Overshoot Days 2025 Earth Overshoot Day"
FIG[("s7", 9)] = "Folgen der Erderhitzung Stand 2021 1,1 Grad derzeitiger Pfad 3,2 Grad bis 2100 Extremwetterereignisse häufiger heftiger Ernteerträge Hitzewellen Überschwemmungen Dürreperioden Nahrungsmittelknappheit"
FIG[("s7", 11)] = "Konsumemissionen Einkommen Oxfam reichste 5 % verantwortlich für 37 % reichste 10 % für 46 % des Emissionswachstums mittlere 40 % für 49 % ärmste 50 % für 6 % 1990 2015"
FIG[("s7", 12)] = "CO2-Fußabdruck Haushalte EU Top 1 % Top 10 % Middle 40 % Bottom 50 % Bottom 5 % Land travel Air travel Flugreisen"
FIG[("s7", 17)] = "Sustainable Development Goals Economy Society Biosphere Wirtschaft Gesellschaft Biosphäre"
FIG[("s7", 18)] = "Doughnut Economics ecological ceiling ökologische Decke social foundation soziales Fundament ecological overshoot social shortfall"
FIG[("s7", 19)] = "Overconsumption Underconsumption Corridors balanced consumption Environmental and just ceiling Social floor Überkonsum Unterkonsum Obergrenze Untergrenze"
FIG[("s7", 25)] = "Klimasozialpolitik Soziale Klimapolitik Berücksichtigung sozialer Aspekte in Klimapolitik Energiepolitik Mobilität Wohnen Finanzpolitik Ernährung Landwirtschaft Klimaresiliente Sozialpolitik Klimaschutz Klimaanpassung in Diensten Einrichtungen Sozial- Gesundheitswesens Sozialversicherungssystemen Sozialleistungen Arbeitsmarktpolitik Gesundheitspolitik Versicherungswesen"
FIG[("s7", 27)] = "Finanzielle Ressourcen Ökologisch-ökonomische Umverteilung Klimageld sozial gerechte Lastenverteilung Klimaschutzmaßnahmen Grundsicherung Transformationsteilhabe Ermöglichung klimafreundlichen Lebensstils Finanzierung klimafreundlichen Maßnahmen Nachhaltige Beschaffungsrichtlinien Wohlfahrtspflege Bundesförderprogramm Klima-Manager Finanzielle Anreize Abschaffung klimaschädlicher Strukturen Divestment Renten Pensionsfonds fossilen Ressourcen"
FIG[("s7", 28)] = "Infrastruktur Ökologische Daseinsvorsorge Kostenloser kostengünstiger Zugang sozialer Infrastruktur Pflegebereich Soziale Mobilitätswende Versorgungswege Barrierefreiheit Ober- Untergrenzen Energie Wohnen Suffizienz-Orientierung Energiesparanreize Personen hohem Einkommen Schutzprogramme Klimaauswirkungen Hitzeaktionspläne älterer pflegebedürftiger Menschen Institutionalisierung Ökologische Zeitpolitik Telearbeit familienfreundliche Arbeitsorganisation Klimasozialer Rechtsrahmen Ökosozialversicherung zusätzlich Sozialversicherung Integration Klimaaspekten Versicherungen Verankerung ökologischen Nachhaltigkeitsziels Sozialrecht"
FIG[("s8", 3)] = FIG[("s7", 25)]
FIG[("s8", 5)] = "Gesundheit Wohlbefinden Physisch Mental Sozial Sexuell Sozioökonomische Resilienz Kognitiv Funktional Generelle Anliegen"
FIG[("s8", 7)] = "Sozialausgaben Bruttoinlandsprodukt 2024 161,5 Mrd 32,7 % Krankenversicherung 5,6 % Pensionsversicherung 12,9 % Unfallversicherung 0,4 % Sonstige Sozialausgaben 13,8 %"
FIG[("s8", 9)] = "Steuern Sozialversicherungsbeiträge Mobile Dienste Pflegeheime Spitäler Rehabilitation extramurale ärztliche Versorgung Medikamente Medizinprodukte therapeutische Patienten Privatversicherung"
FIG[("s8", 10)] = "57,8 Mrd 2024 44,1 % Sozialversicherung Krankenversicherung 31,6 % Staat Bund Länder Gemeinden 16,7 % Selbstzahlungen privaten Haushalte 5,5 % Private Krankenversicherung 2,0 % Sonstige"
FIG[("s8", 11)] = "57,8 Mrd 2024 31,8 % Stationär tagesklinisch 28,7 % Ambulante Gesundheitsversorgung 15,2 % Medizinische Güter Medikamente 14,3 % Langzeitpflege 4,4 % Verwaltung 3,2 % Hilfsleistungen 2,5 % Prävention 0,1 % Häusliche"
FIG[("s8", 12)] = "Ungedeckter medizinischer Bedarf Einkommen 2024 People at risk of poverty"
FIG[("s8", 18)] = "Schulbildung Männer Pflichtschule 58,8 26,2 15,0 Höhere Schule Akademie Hochschule 83,8 12,9 3,3 Frauen Pflichtschule 58,8 29,5 11,7 Höhere 82,4 13,3 4,3 sehr guter sehr schlechter Gesundheitszustand Gesundheitsbefragung 2019"
FIG[("s8", 19)] = "Einkommensklassen medianen Haushaltsäquivalenzeinkommens Männer unter 60 % 60,7 25,3 14,1 150 % 86,0 11,6 2,4 Frauen unter 60 % 64,8 26,6 8,6 150 % 86,7 10,9 2,4 sehr guter sehr schlechter Gesundheitszustand"
FIG[("s8", 20)] = "Migrationshintergrund Männer Österreich 76,1 18,1 5,8 Ehemaliges Jugoslawien Türkei 61,9 19,9 18,2 Frauen Österreich 76,0 18,6 5,4 Ehemaliges Jugoslawien Türkei 55,9 30,4 13,7 sehr schlechter Gesundheitszustand"
# SoPol Gruppe E: Bildfolien abgeschrieben.
FIG[("w2", 12)] = "Das Einkommen der reichsten 10 Prozent ist 30 mal so hoch wie jenes der ärmsten 10 Prozent. Durch sozialstaatliche Umverteilung verringert sich dieses Verhältnis auf das 6-fache. Die Umverteilung durch den Staat schafft mehr Gleichheit."
FIG[("w2", 14)] = "Wenn Österreich so verteilt wäre wie Vermögen Top 1 % Reichste 2-10 % Nächste 40 % Untere 50 % Dem Top 1 % würden fast 40 % der Fläche gehören die reichsten 2-10 % rund ein Viertel der Fläche die nächsten 40 % etwa ein Drittel die ärmere Hälfte der Bevölkerung teilt sich 2,8 % der Fläche"
FIG[("w3", 8)] = "Relativer Umverteilungsbeitrag öffentlicher Leistungen direkter Abgaben indirekter Steuern 2019 Öffentliche Bruttopensionen monetäre Leistungen Wohlfahrtsstaatliche Sachleistungen Gesundheit Bildung Indirekte Steuern Einkommensabhängige Abgaben Fürsorge Versorgung Versicherung"
FIG[("w3", 9)] = "Umverteilungsstudie WIFO Gesundheit Pflege 44 % Bildung 29 % Familie 18 % Arbeitslosigkeit Sozialhilfe 5 % Wohnen 3 % Rund 44 % aller Geld- und Sachleistungen gehen in den Bereich Gesundheit und Pflege. Niedrige Einkommen erhalten 38 % dieser Leistungen, mittlere Einkommen 33 % und hohe Einkommen 29 %. Arbeitslosigkeit Sozialhilfe niedrige Einkommen 83 % Familie 42 % Wohnen 51 % Bildung 37 %"
FIG[("w4", 10)] = "Gründe für Teilzeitarbeit Betreuung von Kindern oder pflegebedürftigen Erwachsenen keine Vollzeittätigkeit gewünscht andere persönliche oder familiäre Gründe keine Vollzeittätigkeit gefunden schulische oder berufliche Aus- oder Fortbildung sonstige Frauen 38,4 27,3 7,0 8,0 8,7 10,6 Männer 6,8 28,5 8,3 12,4 20,4 23,6 2021"
FIG[("w6", 6)] = "Arbeitslosenquote nach Ausbildung 2023 Pflichtschule 19,6 % Lehre 5,6 % BMS 3,0 % AHS 5,1 % BHS 3,2 % Uni FH PH Akademie 2,6 % gesamt 6,4 %"
FIG[("w7", 7)] = "Beratung Pflegegeldberatung Arbeitsrecht Ratgeber Musterbriefe Konsumentenschutz Handytarif-Rechner Brutto-Netto-Rechner Digibonus Bildungsgutschein Wohnen Steuer Pension Mutterschutz Karenz"
FIG[("w9", 7)] = "Referenzbudgets Fixe Ausgaben Miete Betriebskosten Strom Heizung Öffentlicher Verkehr Telefon Internet Unregelmäßige Ausgaben Kleidung Möbel Gesundheit Soziale und kulturelle Teilhabe Haushaltsausgaben Nahrungsmittel Gesamtausgaben 1.878 Armutsgefährdungsschwelle 1.827"
FIG[("w9", 18)] = "Neue Richtsätze für Familien minderjährige Personen Mindestsätze bei einem Kind 25 % bei zwei Kindern pro Kind 20 % bei drei Kindern 15 % bei vier Kindern 12,5 % bei fünf oder mehr Kindern 12 % Höchstsätze für das erste bis vierte Kind jeweils 25 % für das fünfte und jedes weitere Kind 12 %"
# SoPol Gruppe C, D: Bildfolien und Diagramme abgeschrieben (Werte aus Balken abgelesen, daher „rund“).
FIG[("m3", 13)] = "Sozialausgaben steigen von 1990 bis 2025 stetig, 2025 rund 171 762 Mio. Euro. Sozialquote in % 1990 rund 26 %, 2009 Sprung, 2020 Spitze rund 34 % (Pandemie), 2025 33,3 %"
FIG[("m3", 15)] = "Alter steigt am stärksten, 2025 rund 77 000 Mio. Euro, Gesundheit zweitgrößter Bereich rund 47 000 Mio. Euro, Arbeitslosigkeit Spitze 2020"
FIG[("m3", 16)] = "Anteil Alter steigt von rund 38 % 1995 auf rund 46 % 2025, Gesundheit rund 25 bis 28 %, Familie sinkt von rund 12 % auf rund 9 %, Arbeitslosigkeit Spitze 2020 rund 11 %, Wohnen und Soziale Ausgrenzung rund 2 %"
FIG[("m3", 18)] = "Arbeitgeber-Sozialbeiträge 53 127 Sozialbeiträge der geschützten Personen 40 128 Allgemeine Steuermittel 64 777 größter Block Sonstige Einnahmen 2 259 Transfers 23 296"
FIG[("m4", 14)] = "Langzeitbeschäftigungslose Arbeitslose in Österreich 2007 Jän. 07 bis Mai 25 Anstieg ab 2013 Höchststand 2021 nach der Pandemie danach Rückgang seit 2023 wieder Anstieg"
FIG[("m4", 12)] = "Arbeitslose und Schulungsteilnehmende 2023–2026 Spitzen jeweils im Winter"
FIG[("m4", 17)] = "Ausgaben für Arbeitsmarktpolitik 1990 bis 2024 Passiv Aktiv Gesamt passive Ausgaben meist höher als aktive aktive Ausgaben steigen langfristig Gesamt springt 2020 auf rund 14 000 Mio. Euro (Pandemie) 2022 bis 2024 aktive und passive Ausgaben etwa gleich hoch"
FIG[("m5", 18)] = "EU-Indikator Armuts- oder Ausgrenzungsgefährdung 2025 Armutsgefährdung 1 441 000 Personen (15,9 %) Erheblich materiell und sozial benachteiligt 261 000 Personen (2,9 %) Keine/sehr niedrige Erwerbsintensität (0 bis 64 Jahre) 444 000 Personen (6,9 %) Insgesamt Armuts- oder Ausgrenzungsgefährdet 1 686 000 Personen (18,6 %) Mehrfach-Ausgrenzungsgefährdet 392 000 Personen (4,3 %) Einfach-Ausgrenzungsgefährdet 1 294 000 Personen (14,3 %)"
FIG[("m5", 19)] = "Erhebliche materielle und soziale Benachteiligung Nicht-Leistbarkeit von Grundbedürfnissen in Prozent Unerwartete Ausgaben tätigen 20,9 Einmal im Jahr auf Urlaub fahren 17,8 Abgenutzte Möbel ersetzen 10,1 Freizeitaktivitäten ausüben 8,1 Laufende Kosten pünktlich bezahlen 7,1 Besitz eines Autos 5,4 Kleinen Geldbetrag für sich selbst ausgeben 4,6 Wohnung warmhalten 4,0 Abgenutzte Kleidung ersetzen 3,5 Regelmäßig Fleisch Fisch vegetarisch essen 3,3 Freund:innen zum Essen treffen 2,5 Zufriedenstellende Internetverbindung 1,1 Besitz von mind. 2 Paar Schuhen 1,0 Erheblich materiell und sozial benachteiligt 2,9"
FIG[("m5", 20)] = "Gesamt nach Sozialleistungen rund 16 vor Sozialleistungen rund 24 Alter unter 17 nach rund 22 vor rund 37 nicht-österreichische Staatsbürgerschaft nach rund 37 vor rund 50 Frauen 65+ nach rund 19 vor rund 21"
FIG[("m5", 21)] = "Arbeitslos nach Sozialleistungen rund 47 vor rund 67 Vollzeit erwerbstätig nach rund 8 vor rund 14 Teilzeit erwerbstätig nach rund 12 vor rund 19 Teilzeit unter 12 Stunden nach rund 22 vor rund 37"
FIG[("m5", 22)] = "Ganzjährig arbeitslos nach Sozialleistungen rund 48 vor rund 78 6 bis 11 Monate nach rund 33 vor rund 59 1 bis 5 Monate nach rund 19 vor rund 38"
FIG[("m5", 23)] = "Einelternhaushalte nach Sozialleistungen rund 44 vor rund 59 Mehrpersonenhaushalt mit mindestens 3 Kindern nach rund 34 vor rund 49 Mehrpersonenhaushalt ohne Kinder nach rund 9 vor rund 13"
FIG[("m5", 24)] = "Erwerbsarmutsgefährdung in Paarhaushalten in Österreich gewichtete Anteile in Prozent laut Personeneinkommen laut Haushaltseinkommen Frauen ohne Kind 10 3 Frauen mit Kind 33 7 Männer ohne Kind 4 5 Männer mit Kind 5 10 20- bis 64-jährige unselbständig Beschäftigte in verschiedengeschlechtlichen Paarhaushalten"
FIG[("m6", 6)] = FIG[("m5", 20)]
FIG[("m6", 7)] = FIG[("m5", 21)]
FIG[("m6", 8)] = FIG[("m5", 22)]
FIG[("m6", 12)] = "Familienleistungen in der EU in % des BIP 2005 und 2015 Monetäre Transfers Realtransfers Steuererleichterungen Skandinavisch Liberal Konservativ Mediterran Neue Länder EU-Durchschnitt skandinavische Länder geben am meisten aus, mediterrane und neue Länder am wenigsten"
FIG[("m6", 14)] = "FLAF-Auszahlungen 2019 nach Detailbudgets Familienbeihilfe 50 % Kinderbetreuungsgeld 17 % Transfers an Sozialversicherungsträger (Pensionsbeiträge für Kindererziehungszeiten, Wochengeld) 22 % Fahrtenbeihilfe, Freifahrten, Schulbücher 8 % Unterhaltsvorschüsse 2 % Sonstige familienpolitische Maßnahmen (Mutter-Kind-Pass, Familienberatungsstellen, Härteausgleich) 1 %"
FIG[("m6", 18)] = FIG[("m5", 23)]
FIG[("m6", 19)] = "Von Armut oder sozialer Ausgrenzung bedrohte Bevölkerung nach Haushaltstyp 2008 bis 2018 Alleinstehende Person mit abhängigen Kindern am höchsten rund 40 bis 47 % Zwei Erwachsene mit drei oder mehr abhängigen Kindern rund 26 bis 35 % Österreich insgesamt rund 17 bis 20 %"
FIG[("m6", 20)] = "Bedeutung der Familienleistungen für Haushalte mit Kindern 2015 in Prozent des äquivalenten verfügbaren Einkommens 1. Dezil über 40 % 10. Dezil unter 5 % Direkte Geldleistungen größter Teil Steuerliche Begünstigung Sachleistungen Anteil sinkt mit steigendem Einkommen"
FIG[("m6", 21)] = "Aktive Erwerbstätigenquote 15-64 Jährige Männer mit Kindern bis 15 Jahre am höchsten rund 91 bis 93 % Männer insgesamt rund 77 % Frauen mit Kindern bis 15 Jahre rund 72 % Frauen insgesamt rund 69 % 2005 bis 2025"
FIG[("m6", 22)] = "Aktive Teilzeitquote 15-64 Jährige Frauen mit Kindern bis 15 Jahre am höchsten von rund 63 % 2005 auf rund 74 % 2025 Frauen insgesamt rund 49 % Frauen ohne Kinder rund 40 % Männer insgesamt rund 13 % Männer mit Kindern bis 15 Jahre unter 10 %"
FIG[("m6", 23)] = "Geschlechtsspezifische Verteilung des Kindergeldbezuges Männeranteil Frauenanteil Luxemburg Männeranteil über 50 % Schweden Island Dänemark Portugal Norwegen Estland Belgien Finnland Deutschland Litauen Italien Frankreich Österreich Männeranteil nur wenige Prozent Tschechien Polen Momentum OECD Family Database 2023"
FIG[("m6", 24)] = "Gender Pay Gap 2024 Bruttostundenlöhne rund 18 % Ganzjährig Vollzeit rund 12 % Bruttojahresgehälter rund 33 % Statistik Austria Momentum Institut"
FIG[("m6", 25)] = "Branchen Frauenanteil Anteil Vollzeit Jährliches Bruttomedianeinkommen Bundesrechnungshof 2022 Branchen mit hohem Frauenanteil wie Gesundheits- und Sozialwesen, Erziehung und Unterricht, Beherbergung und Gastronomie, DL für private Haushalte haben oft niedrigen Vollzeitanteil und niedrigeres Medianeinkommen Bergbau Energieversorgung Bau hoher Männeranteil hoher Vollzeitanteil"
FIG[("m7", 10)] = "Umverteilung durch Pensionen, Transfers und Abgaben im Jahr 2024 Gini-Koeffizient Markteinkommen 0,49 Reduktion durch Pensionen -27 % Markteinkommen inkl. Pensionen 0,36 Reduktion durch Transfers -12 % Bruttoeinkommen inkl. Transfers 0,32 Reduktion durch Abgaben -18 % verfügbares Einkommen 0,26 Gesamtreduktion -47 % S80/S20 Verhältniszahl 9,21 -24 % 6,99 -25 % 5,28 -26 % 3,93 Gesamtreduktion -57 %"
FIG[("m7", 11)] = "Gini-Index Nettovermögen und äquivalisiertes verfügbares Haushaltseinkommen Österreich AT Nettovermögen rund 73 unter den höchsten in Europa über dem Durchschnitt Einkommen rund 28 unter dem Durchschnitt Vermögen viel ungleicher verteilt als Einkommen"
FIG[("m7", 12)] = "Anteil vermögensbezogener Steuern am BIP OECD Länder 1998 bis 2018 Österreich am niedrigsten rund 0,5 % OECD-Durchschnitt rund 1,8 bis 1,9 % Frankreich Großbritannien rund 4 %"
FIG[("m7", 18)] = "Material Flows Domestic Extraction of World 1970-2017 by material group Metal ores Fossil fuels Non-metallic minerals Biomass von rund 27 Milliarden Tonnen 1970 auf über 90 Milliarden Tonnen 2017"
FIG[("m7", 20)] = "Konsumemissionen nach Einkommen Oxfam Richest 5 % alone responsible for 37 % and richest 10 % for 46 % of total emissions growth Middle 40 % responsible for 49 % 50 % poorest responsible for just 6 % of total emissions growth 1990-2015 reichste 5 % verantwortlich für 37 % reichste 10 % für 46 % mittlere 40 % für 49 % ärmste 50 % für 6 % des Emissionswachstums"
FIG[("m7", 21)] = "CO2-Fußabdruck von Haushalten in der EU Tonnen CO2 pro Kopf EU Top 1 % rund 55 davon Air travel Flugreisen 22,6 Land travel 11,6 EU Top 10 % rund 23 EU Middle 40 % rund 10 EU Bottom 50 % rund 5 EU Bottom 5 % rund 1"
# Individualhilfe: Bildfolien abgeschrieben.
FIG[("h2", 11)] = "Beispiele schüttelt den Kopf und verlässt kommentarlos das Zimmer Anna, das Bier ist aus Hast du das Rezept verändert Sachebene Das Zimmer ist unordentlich Das Bier ist aus Das Essen ist anders als sonst Selbstkundgabe Die Mutter ist genervt oder geschockt von der Unordnung Sie mag keine Unordnung enttäuscht dass die Tochter sich nicht an Anweisungen hält Die Senderin ist aufmerksam und hat bemerkt dass es kein Getränk mehr gibt Sie hat Durst müde Abend beenden Die Person ist aufmerksam geschmackliche Veränderung des Essens bemerkt Beziehungsseite Mutter hält Tochter für einen faulen und unordentlichen Menschen Autorität enges Verhältnis Missbilligung ehrlich zeigt Senderin möchte umsorgt und bedient werden findet dass sie sich nicht um Nachschub kümmern sollte Zwischen der Person und dem Vater besteht ein gutes Verhältnis das es erlaubt offen die Meinung zu äußern Appellseite Sie möchte dass ihre Tochter das Zimmer aufräumt und sich an Anweisungen der Mutter hält Bring mir ein neues Bier Umsorge mich Verwende in Zukunft wieder das alte neue Rezept"
FIG[("h5", 4)] = "Personalliste Fall Regner Organisation Krisenzentrum Sozialarbeiterin Presented Problem Konflikt von Paul mit seiner Mutter Name Alter Rolle Referenzsystem Kontakt Paul Regner Klient Mutter Hauptmieterin Schwester Vater Ex-Stiefvater Sozialarbeiterin Jugendamt Psychiater Kinder- und Jugendpsychiatrische Klinik Beratungslehrerin Klassenlehrerin Integrationslehrerin Schule Psychologin Hortlehrerin Hort Krisenreinrichtung"
FIG[("h5", 5)] = "Fallraum Onkel Bruder Kollegin Vater Freundin Nachbar PartnerIn Mutter AMS-Berater Betreuerin Psych SozArb 2 Sozialamt Arzt KlientIn SozArb KlientIn-SozialarbeiterIn-Interaktionssystem Interventionsraum Fallraum"
FIG[("h7", 5)] = "Anamnese bedeutet, eine Reihe von Fragen zu stellen Was weiß ich genau? (Und was nicht?) Woher und von wem weiß ich das? Wie kam es zu dem, was ich weiß? Welche Geschichte gibt es noch dazu? (Welche ist denkbar?)"
# WSRE: Bildfolien abgeschrieben.
FIG[("y2", 16)] = "Die Volltexte der Zeitschriften sind grün frei zugänglich gelb für Angehörige der Hochschule Campus Wien (HCW) freigeschaltet gelb rot nur für einen Teil der erschienenen Jahrgänge zugänglich rot nicht zugänglich"
FIG[("y3", 14)] = "Hilfsmittelverzeichnis Ausweisen des Einsatzes von KI Transparenzprinzip KI kann nicht den Status eines Autors einnehmen nicht zitierfähig KI basiertes Hilfsmittel Einsatzform Betroffene Teile der Arbeit Bemerkungen DeepL Translator Übersetzung des Abstracts DeepL Write Korrektur der Rechtschreibung Transkription der Interviews"
