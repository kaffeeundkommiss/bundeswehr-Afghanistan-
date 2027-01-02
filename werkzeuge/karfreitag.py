#!/usr/bin/env python3
"""Erzeugt die beiden Karten der Seite karfreitag.html (Karfreitagsgefecht 2010).

Beide Karten sind schematisch nachgezeichnet nach den Karten des ZMSBw
(Helmecke, Militärgeschichte 2/2018; ZMSBw-Dossier 2024): "Einsatzraum westlich
von Kunduz" (Grundlage OpenStreetMap) und "Gefecht bei Isa Khel am 2. April 2010".
Koordinaten sind Bildkoordinaten dieser Vorlagen, keine Geokoordinaten.

data-s = Schritte des Ablaufs (1-6), in denen ein Element sichtbar ist.
Aufruf: python3 werkzeuge/karfreitag.py  (schreibt zwischen die Marken in karfreitag.html)
"""
import re, pathlib

SEITE = pathlib.Path(__file__).resolve().parent.parent / "karfreitag.html"


def pfad(pkte):
    return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pkte)


def pfeil(pkte, klasse, s, titel=None, text=None, tpos=None):
    """Pfeil als Linie mit Spitze am letzten Punkt."""
    (x1, y1), (x2, y2) = pkte[-2], pkte[-1]
    import math
    w = math.atan2(y2 - y1, x2 - x1)
    l, b = 16, 8
    sp = [(x2, y2),
          (x2 - l * math.cos(w) + b * math.sin(w), y2 - l * math.sin(w) - b * math.cos(w)),
          (x2 - l * math.cos(w) - b * math.sin(w), y2 - l * math.sin(w) + b * math.cos(w))]
    t = f"<title>{titel}</title>" if titel else ""
    out = (f'<g class="pf {klasse}" data-s="{s}">{t}<path class="halo" d="{pfad(pkte)}"/>'
           f'<path class="linie" pathLength="1" d="{pfad(pkte)}"/>'
           f'<path class="spitze" d="{pfad(sp)}Z"/>')
    if text:
        tx, ty = tpos
        out += f'<text x="{tx}" y="{ty}">{text}</text>'
    return out + "</g>"


def einheit(x, y, kurz, titel, s, klasse="de", anker="middle", dy=-14):
    return (f'<g class="ein {klasse}" data-s="{s}" tabindex="0"><title>{titel}</title>'
            f'<rect x="{x-11}" y="{y-8}" width="22" height="16"/>'
            f'<path d="M{x-11},{y-8} L{x+11},{y+8} M{x+11},{y-8} L{x-11},{y+8}"/>'
            f'<text x="{x}" y="{y+dy}" text-anchor="{anker}">{kurz}</text></g>')


def kreuz(x, y, titel, s):
    return (f'<g class="kreuz" data-s="{s}" tabindex="0"><title>{titel}</title>'
            f'<path class="halo" d="M{x},{y-13} L{x},{y+13} M{x-8},{y-5} L{x+8},{y-5}"/>'
            f'<path d="M{x},{y-13} L{x},{y+13} M{x-8},{y-5} L{x+8},{y-5}"/></g>')


def verwundet(x, y, titel, s):
    return (f'<g class="verw" data-s="{s}" tabindex="0"><title>{titel}</title>'
            f'<circle cx="{x}" cy="{y}" r="9"/><path d="M{x-5},{y} L{x+5},{y} M{x},{y-5} L{x},{y+5}"/></g>')


def lz(x, y, s):
    return (f'<g class="lz" data-s="{s}" tabindex="0"><title>Landezone der US-Hubschrauber Black Hawk (nach ZMSBw-Skizze)</title>'
            f'<circle cx="{x}" cy="{y}" r="13"/><text x="{x}" y="{y+5}" text-anchor="middle">H</text>'
            f'<text class="lab" x="{x+18}" y="{y+5}">Landezone</text></g>')


def fahrzeug(x, y, titel, s, klasse=""):
    return (f'<g class="fz {klasse}" data-s="{s}" tabindex="0"><title>{titel}</title>'
            f'<rect x="{x-13}" y="{y-7}" width="26" height="14" rx="3"/>'
            f'<circle cx="{x-7}" cy="{y+8}" r="3"/><circle cx="{x+7}" cy="{y+8}" r="3"/></g>')


def knall(x, y, s):
    pk = []
    import math
    for i in range(16):
        r = 20 if i % 2 == 0 else 9
        w = math.pi * 2 * i / 16
        pk.append((x + r * math.cos(w), y + r * math.sin(w)))
    return (f'<g class="knall" data-s="{s}"><title>Sprengfalle unter einem Dingo, gegen 14:50 Uhr</title>'
            f'<path d="{pfad(pk)}Z"/></g>')


ALLE = "1 2 3 4 5 6"

# ---------------------------------------------------------------- Übersicht
def uebersicht():
    o = ['<svg class="kfsvg ueb" viewBox="0 0 1000 760" role="group" aria-labelledby="t-ueb d-ueb">',
         '<title id="t-ueb">Einsatzraum westlich von Kundus am 2. April 2010</title>',
         '<desc id="d-ueb">Schematische Karte: die Stadt Kundus, das deutsche Feldlager (PRT Kundus) am Flugplatz, '
         'der Kundus-Fluss, das Polizeihauptquartier (PHQ) Chahar Darreh, die Höhen 431 und 432, '
         'die Straßen LOC Kamins, Pluto und Little Pluto sowie die Ortschaft Isa Khel.</desc>',
         '<rect class="grund" x="0" y="0" width="1000" height="760"/>']
    # Stadt Kundus und Siedlungen
    o.append(f'<path class="stadt" d="{pfad([(420,58),(760,58),(800,180),(790,300),(690,380),(560,330),(500,250),(430,230)])}Z"/>')
    for p in [[(320,570),(420,560),(440,620),(360,640)], [(585,480),(640,470),(650,520),(590,530)],
              [(60,600),(110,590),(120,680),(70,690)], [(20,120),(90,110),(95,170),(30,180)]]:
        o.append(f'<path class="dorf" d="{pfad(p)}Z"/>')
    # Fluss
    o.append('<path class="fluss" d="' + pfad([(285,58),(318,130),(300,200),(250,290),(225,375),(262,420),(350,432),
             (318,478),(395,525),(480,525),(505,590),(560,590),(610,625),(655,650),(640,700),(600,760)]) + '"/>')
    o.append('<text class="flussname" x="232" y="250" transform="rotate(-62 232 250)">Kundus-Fluss</text>')
    # Straßen
    o.append(f'<path class="str haupt" d="{pfad([(480,58),(499,255),(664,600),(690,760)])}"/>')
    o.append(f'<path class="str" d="{pfad([(0,416),(218,285),(345,244),(405,195),(488,176)])}"/>')
    o.append(f'<path class="str" d="{pfad([(90,375),(142,465),(225,544),(300,640),(330,760)])}"/>')
    o.append(f'<path class="str neben" d="{pfad([(664,582),(720,578),(760,565),(860,640)])}"/>')
    o.append('<text class="strname" x="255" y="262" transform="rotate(-27 255 262)">LOC Kamins</text>')
    o.append('<text class="strname" x="130" y="430" transform="rotate(58 130 430)">LOC Little Pluto</text>')
    o.append('<text class="strname" x="585" y="445" transform="rotate(64 585 445)">LOC Pluto</text>')
    # Feldlager, Flugplatz, PHQ
    o.append(f'<path class="lager" d="{pfad([(712,472),(818,540),(806,570),(750,555),(716,495)])}Z"/>')
    o.append(f'<path class="piste" d="{pfad([(772,589),(911,649)])}"/>')
    o.append('<g class="ort"><text x="985" y="455" text-anchor="end">Feldlager Kundus</text><text class="klein" x="985" y="485" text-anchor="end">(PRT Kundus)</text>'
             '<text class="klein" x="850" y="680">Flugplatz</text></g>')
    o.append('<g class="ort"><rect class="phq" x="44" y="356" width="24" height="18"/><text x="30" y="340">PHQ Chahar Darreh</text></g>')
    o.append('<text class="stadtname" x="610" y="200">Kundus</text>')
    o.append('<text class="ortname" x="430" y="612">Isa Khel</text>')
    o.append('<text class="gelaende" x="24" y="735">West-Plateau</text>')
    for x, y, n in [(188, 469, "431"), (234, 578, "432")]:
        o.append(f'<g class="hoehe"><path d="M{x},{y-9} L{x+9},{y+7} L{x-9},{y+7}Z"/><text x="{x-14}" y="{y+6}" text-anchor="end">{n}</text></g>')
    # Ausschnitt der Gefechtskarte
    o.append('<g class="ausschnitt"><rect x="205" y="520" width="300" height="190"/><text x="212" y="703">Ausschnitt Gefechtskarte</text></g>')
    # Schritt 1
    o.append(einheit(80, 395, "1. Kp", "1. Infanteriekompanie des Fallschirmjägerbataillons 373, seit 31.03.2010 im Außenlager PHQ Chahar Darreh", "1", dy=30))
    o.append(einheit(215, 455, "F", "Zug Foxtrott auf Höhe 431", "1 2 3 4 5", anker="start", dy=-14))
    o.append(einheit(265, 585, "F", "Zug Foxtrott auf Höhe 432", "1 2 3 4 5", dy=-14))
    o.append(pfeil([(95, 380), (150, 470), (230, 548), (275, 600)], "de", "1", "Zug Golf mit belgischen Kampfmittelräumern: Suche nach Sprengfallen entlang LOC Little Pluto"))
    # Schritt 5
    o.append(pfeil([(20, 280), (48, 340)], "feind", "5", "Rund 40 Aufständische greifen das PHQ Chahar Darreh an", "Angriff auf PHQ", (60, 290)))
    o.append(pfeil([(715, 470), (560, 380), (470, 300), (345, 244), (218, 285), (150, 330), (110, 380), (150, 470), (215, 530)], "de hilfe", "5",
                   "Eingreifzug (IRF, Zug Charlie der Schutzkompanie) aus dem Feldlager Kundus zur Unterstützung",
                   "Eingreifzug aus Kundus", (600, 425)))
    # Schritt 6
    o.append(pfeil([(560, 360), (470, 300), (345, 244), (218, 285), (120, 355)], "de abl", "6",
                   "2. Infanteriekompanie aus Kundus löst am Abend die 1. Kompanie ab", "2. Kp löst ab", (250, 330)))
    o.append(pfeil([(225, 548), (185, 490)], "de", "6", "Ab etwa 16:30 Uhr: Zug Golf weicht auf Höhe 431 aus, gedeckt von den Mardern des Zuges Hotel"))
    o.append(pfeil([(90, 360), (218, 285), (345, 244), (470, 300), (690, 455)], "de rueck", "6",
                   "Gegen Mitternacht ist die 1. Kompanie zurück im Feldlager Kundus", "1. Kp zurück (Mitternacht)", (430, 350)))
    # Maßstab (ca.) - Vorlage ohne Maßstab, daher keiner; Nordpfeil
    o.append('<g class="nord" aria-hidden="true"><path d="M965,40 L975,70 L965,63 L955,70Z"/><text x="965" y="30" text-anchor="middle">N</text></g>')
    o.append('</svg>')
    return "\n".join(o)


# ---------------------------------------------------------------- Gefechtskarte
def gefecht():
    o = ['<svg class="kfsvg gef" viewBox="0 30 1000 680" role="group" aria-labelledby="t-gef d-gef">',
         '<title id="t-gef">Gefecht bei Isa Khel am 2. April 2010</title>',
         '<desc id="d-gef">Schematische Karte des Gefechtsfelds westlich von Isa Khel: LOC Little Pluto mit Höhe 432, '
         'Umgehungsweg, Vorort von Isa Khel, Bewegung des Zuges Golf, Spähtrupp, Feindfeuer aus Osten, Westen und Süden, '
         'Landezone der Black Hawks, Schützenpanzer Marder, angesprengter Dingo und Orte der Gefallenen.</desc>',
         '<rect class="grund" x="0" y="30" width="1000" height="680"/>']
    for p in [[(650,262),(770,236),(890,216),(1000,210),(1000,425),(895,415),(775,362),(650,322)],
              [(392,262),(585,220),(580,282),(410,316)],
              [(590,92),(730,42),(752,86),(600,152)],
              [(295,60),(335,60),(330,105),(305,110)],
              [(345,380),(365,378),(368,420),(350,425)],
              [(300,510),(345,512),(345,545),(305,545)],
              [(840,620),(1000,580),(1000,710),(830,710)]]:
        o.append(f'<path class="dorf" d="{pfad(p)}Z"/>')
    o.append('<text class="ortname gross" x="855" y="300">ISA KHEL</text>')
    # Wege
    wege = [[(160,332),(215,302),(280,300),(357,245)],
            [(357,245),(345,145),(300,60),(260,32)],
            [(357,245),(372,260),(410,317)],
            [(260,465),(270,430),(350,360),(410,317),(500,292),(535,285),(580,267)],
            [(580,267),(600,200),(588,95),(580,30)],
            [(580,267),(620,252),(685,262)],
            [(580,267),(595,287),(595,320),(625,430)],
            [(595,317),(645,322),(720,360),(715,400),(780,425)],
            [(685,262),(760,300)],
            [(850,30),(845,110),(870,230),(1000,300)]]
    for w in wege:
        o.append(f'<path class="weg" d="{pfad(w)}"/>')
    o.append('<text class="wegname" x="228" y="318" transform="rotate(-12 228 318)">Umgehungsweg</text>')
    # LOC Little Pluto
    o.append(f'<path class="str" d="{pfad([(2,132),(95,240),(260,467),(415,707)])}"/>')
    o.append('<text class="strname" x="60" y="178" transform="rotate(50 60 178)">LOC Little Pluto</text>')
    o.append('<g class="hoehe"><path d="M20,164 L32,184 L8,184Z"/><text x="20" y="204" text-anchor="middle">432</text></g>')
    # Schritt 1: IED-Suche, Marder
    o.append(pfeil([(140, 355), (230, 470)], "de", "1", "Suche nach Sprengfallen entlang LOC Little Pluto (Zug Golf, belgische Kampfmittelräumer)", "IED-Suche", (40, 430)))
    o.append(fahrzeug(282, 497, "Schützenpanzer Marder des Zuges Hotel", ALLE, "marder"))
    o.append(fahrzeug(310, 555, "Schützenpanzer Marder des Zuges Hotel", ALLE, "marder"))
    o.append('<text class="lab" data-s="1 6" x="330" y="535">Hotel (2 Marder)</text>')
    # Schritt 2: Golf über Umgehungsweg, Spähtrupp, Feindfeuer
    o.append(pfeil([(168, 322), (215, 302), (280, 300), (350, 252)], "de golf", "2", "Zug Golf fährt über einen erkundeten Umgehungsweg in einen Vorort von Isa Khel"))
    o.append(pfeil([(378, 252), (405, 300), (460, 290)], "de golf", "2", "Zug Golf im Vorort"))
    o.append(pfeil([(530, 290), (565, 262)], "de golf", "2", "Zug Golf"))
    o.append(pfeil([(588, 260), (630, 245), (695, 262)], "de golf", "2 3", "Bewegung Richtung Spähtrupp"))
    o.append('<g class="ein de" data-s="2 3" tabindex="0"><title>Abgesessener Spähtrupp (vier Soldaten) sucht eine abgestürzte Drohne</title>'
             '<rect x="680" y="305" width="20" height="20"/><text x="705" y="348">Spähtrupp</text></g>')
    o.append(verwundet(690, 290, "Oberfeldwebel Naef Adebahr, Spähtruppführer, an beiden Beinen schwer verwundet", "2 3"))
    for pk, t in [([(800, 318), (722, 316)], "Feindfeuer aus Osten auf den Spähtrupp"),
                  ([(775, 370), (728, 322)], "Feindfeuer aus Osten"),
                  ([(700, 120), (660, 175)], "Feindfeuer aus Norden"),
                  ([(625, 420), (622, 350)], "Feindfeuer aus Süden"),
                  ([(672, 400), (632, 352)], "Feindfeuer aus Süden"),
                  ([(262, 645), (292, 582)], "Feindfeuer aus Süden und Westen auf die Suchkräfte"),
                  ([(315, 650), (298, 582)], "Feindfeuer aus Süden")]:
        o.append(pfeil(pk, "feind", "2 3 4 5", t))
    # Schritt 3: Entsatz, Black Hawks
    o.append(pfeil([(560, 285), (610, 300), (675, 312)], "de entsatz", "3", "Entsatzgruppe (fünf Soldaten) unter dem Zugführer erreicht den Spähtrupp nach über einer Stunde"))
    o.append(lz(260, 388, "3 5"))
    o.append('<text class="lab hinweis" data-s="3" x="400" y="560">Stabsgefreiter Robert Hartert wird</text>')
    o.append('<text class="lab hinweis" data-s="3" x="400" y="588">tödlich verwundet. Black Hawks</text><text class="lab hinweis" data-s="3" x="400" y="616">fliegen ihn und Adebahr aus.</text>')
    # Schritt 4: Dingo, Gefallene
    o.append(pfeil([(560, 280), (500, 298), (430, 312)], "de rueck", "4", "Zug Golf setzt sich rückwärts über eine kleine Brücke ab"))
    o.append(knall(482, 312, "4"))
    o.append(fahrzeug(482, 312, "Angesprengter Dingo, gegen 14:50 Uhr: fünf Soldaten schwer, zwei leicht verwundet", "4 5 6", "dingo"))
    o.append('<text class="lab" data-s="4 5 6" x="470" y="345" text-anchor="end">Dingo</text>')
    for x, y in [(555, 290), (529, 320), (506, 332)]:
        o.append(kreuz(x, y, "Ort einer tödlichen Verwundung laut ZMSBw-Skizze (Hauptfeldwebel Nils Bruns, Stabsgefreiter Robert Hartert, Hauptgefreiter Martin Augustyniak; Zuordnung der drei Marken zu Personen in der Vorlage nicht angegeben)", "4 5 6"))
    # Schritt 6: Rückzug
    o.append(pfeil([(420, 318), (350, 360), (270, 430), (200, 330)], "de rueck", "6", "Ab etwa 16:30 Uhr: Zug Golf zieht sich Richtung Höhe 431 zurück"))
    # Maßstab
    o.append('<g class="massstab" aria-hidden="true"><rect x="720" y="672" width="122" height="6"/><rect class="b" x="842" y="672" width="123" height="6"/>'
             '<text x="720" y="664">0</text><text x="842" y="664" text-anchor="middle">250</text><text x="965" y="664" text-anchor="end">500 m</text></g>')
    o.append('<g class="nord" aria-hidden="true"><path d="M965,60 L975,90 L965,83 L955,90Z"/><text x="965" y="52" text-anchor="middle">N</text></g>')
    o.append('</svg>')
    return "\n".join(o)


def main():
    t = SEITE.read_text()
    for name, svg in [("ueb", uebersicht()), ("gef", gefecht())]:
        t = re.sub(rf"<!-- karte:{name} -->.*?<!-- /karte:{name} -->",
                   f"<!-- karte:{name} -->\n{svg}\n<!-- /karte:{name} -->", t, flags=re.S)
    SEITE.write_text(t)
    print("karfreitag.html: Karten geschrieben")


if __name__ == "__main__":
    main()
