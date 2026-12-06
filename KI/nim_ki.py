from random import *
import time

AUSGABE = True       # False = nix ausgebne, sonst dauert das Training ewig
MIT_MENSCH = True    # am Ende noch selbts gegen die KI spielen?

# ======================================================
def myprint(*args, **kwargs):
    # Eigenes Print für die Ausgabe auf der inf-schule-Website
    if AUSGABE:
        print(*args, **kwargs)
        time.sleep(0.01)


# ======================================================
class Spieler(object):
    def __init__(self, name):
        # Konstruktor der Klasse Spieler
        # Der Spieler erhält einen Namen und seine Geschichte wird zurückgesetzt.
        self.name = name
        self.geschichte=[]

    def neue_runde(self):
        # Eine neue Runde wird eröffnet.
        # Die bisherige Geschichte des Spielers wird gelöscht
        self.geschichte=[]

    def bestimme_spielzug(self, anzahl_hoelzer):
        # Der nächste Spielzug wird bestimmt, aber noch nicht durchgeführt
        # In der abstrakten Klasse Spieler ist hier nichts eingetragen,
        # das passiert erst in den abgeleiteten Klassen.
        return 0

    def mache_spielzug(self, anzahl_hoelzer):
        # Der nächste Spielzug wird bestimmt und dann durchgeführt
        # und in der Geschichte des Spielers protokolliert
        genommen=self.bestimme_spielzug(anzahl_hoelzer)
        self.geschichte=[(anzahl_hoelzer,genommen)]+self.geschichte
        return genommen

    def rueckmeldung(self,gewonnen, lernen):
        # Der Spieler erhält vom eine Rückmeldung vom Spielgeschehen.
        # Was er damit macht, wird erst in den abgeleiteten Klassen
        # festgelegt.
        pass

# ======================================================

class Zufallsspieler(Spieler):
    def __init__(self, name):
        # Der Konstruktor ruft einfach den Konstruktor der Klasse Spieler auf.
        Spieler.__init__(self, name)

    def bestimme_spielzug(self, anzahl_hoelzer):
        # Ein zufälliger Spielzug wird bestimmt.
        if anzahl_hoelzer>3:
            return randint(1,3)
        else:
            return randint(1,anzahl_hoelzer)

# ======================================================

class Mensch(Spieler):
    def __init__(self, name):
        # Der Konstruktor ruft einfach den Konstruktor der Klasse Spieler auf.
        Spieler.__init__(self, name)

    def bestimme_spielzug(self, anzahl_hoelzer):
        # Der Spielzug wird durch Eingabe des menschlichen Spielers bestimmt.
        genommen=int(input("Wieviel der "+str(anzahl_hoelzer)+" Hölzer willst Du nehmen? "))
        while not ((genommen>=1) and (genommen<=anzahl_hoelzer) and (genommen<=3)):
            genommen=int(input("Ungültige Zahl. Wieviel der "+str(anzahl_hoelzer)+" Hölzer willst Du nehmen? "))
        return genommen

    def rueckmeldung(self,gewonnen, lernen):
        # Wenn der Spieler die Rückmeldung erhält, zeigt er ihm nochmal seine Züge.
        # Der Parameter 'lernen' legt fest, ob ggf. ein Lernvorgang stattfinden soll.
        myprint("Deine Züge [rückwärts vom letzten zum ersten]: ")
        for i in range(len(self.geschichte)):
            (holzzahl, zug) = self.geschichte[i]
            myprint(i,":", holzzahl,"-->",zug)
        if AUSGABE:
            time.sleep(3)

# ======================================================

class KISpieler(Spieler):
    def __init__(self, name, anzahl_hoelzer_anfang):
        Spieler.__init__(self, name)
        # pro Holzzahl eine Liste mit Gewichten für Zug 1, 2, 3
        # am Anfang überal 1 -> alles gleich wahrscheinlich
        self.gewichte = {}
        for n in range(1, anzahl_hoelzer_anfang+1):
            self.gewichte[n] = [1] * min(3, n)
        self.siege = 0   # fürs Auswerten

    def bestimme_spielzug(self, anzahl_hoelzer):
        # zufällig, aber großes Gewihct = wahrscheinlicher
        w = self.gewichte[anzahl_hoelzer]
        return choices(range(1, len(w)+1), weights=w)[0]

    def rueckmeldung(self, gewonnen, lernen):
        if gewonnen:
            self.siege += 1
        if lernen:
            # Sieg: alle Züge +1, Niderlage: -1 (aber nie unter 1)
            for (holzzahl, zug) in self.geschichte:
                if gewonnen:
                    self.gewichte[holzzahl][zug-1] += 1
                else:
                    self.gewichte[holzzahl][zug-1] = max(1, self.gewichte[holzzahl][zug-1] - 1)

# ======================================================

class Duell(object):
    def __init__(self, anzahl_hoelzer_anfang, spieler1, spieler2):
        # Konstruktor eines Duells, bei dem die Anzahl der Hölzer
        # und die beiden Spieler festgelegt werden.
        self.anzahl_hoelzer_anfang = anzahl_hoelzer_anfang
        self.anzahl_hoelzer = self.anzahl_hoelzer_anfang
        self.spieler1 = spieler1
        self.spieler2 = spieler2
        myprint("Eröffnet: Duell ",spieler1.name," gegen",spieler2.name)
        myprint("Anzahl Hölzer: ", self.anzahl_hoelzer)


    def zug(self,spieler):
        # Der Zug eines Spielers wird durchgeführt
        # und die Anzahl der Hölzer entsprechend geändert
        genommen = spieler.mache_spielzug(self.anzahl_hoelzer)
        self.anzahl_hoelzer = self.anzahl_hoelzer - genommen
        myprint(spieler.name,":",genommen," Rest",self.anzahl_hoelzer," ",end="")


    def spiele_runde(self,lernen=False):
        # Es wird eine Runde gespielt, wobei die Spieler abwechselnd ziehen,
        # bis das Spiel zu Ende ist.
        # Am Ende wird beiden Spielern zurückgemeldet, ob sie gewonnen oder verloren haben.
        self.spieler1.neue_runde()
        self.spieler2.neue_runde()
        self.anzahl_hoelzer=self.anzahl_hoelzer_anfang
        while self.anzahl_hoelzer > 0:
            self.zug(self.spieler1)
            if self.anzahl_hoelzer>0:
                self.zug(self.spieler2)
                if self.anzahl_hoelzer==0:
                    myprint(self.spieler1.name,"hat gewonnen.")
                    self.spieler1.rueckmeldung(gewonnen=True, lernen=lernen)
                    self.spieler2.rueckmeldung(gewonnen=False, lernen=lernen)
            else:
                myprint(self.spieler2.name,"hat gewonnen.")
                self.spieler1.rueckmeldung(gewonnen=False, lernen=lernen)
                self.spieler2.rueckmeldung(gewonnen=True, lernen=lernen)

# ======================================================
# Hilfsfunktionen für Training und Auswertung
# ======================================================

def trainiere(anzahl_hoelzer, spieler1, spieler2, runden):
    # spielt runden-mal und lenrt dabei, wer anfängt wechselt jede Runde
    global AUSGABE
    alt = AUSGABE
    AUSGABE = False
    d1 = Duell(anzahl_hoelzer, spieler1, spieler2)
    d2 = Duell(anzahl_hoelzer, spieler2, spieler1)
    for i in range(runden):
        (d1 if i % 2 == 0 else d2).spiele_runde(lernen=True)
    AUSGABE = alt

def siegquote(anzahl_hoelzer, ki, gegner, runden=1000):
    # Siegqoute der KI, ohne Lernen
    global AUSGABE
    alt = AUSGABE
    AUSGABE = False
    ki.siege = 0
    d1 = Duell(anzahl_hoelzer, ki, gegner)
    d2 = Duell(anzahl_hoelzer, gegner, ki)
    for i in range(runden):
        (d1 if i % 2 == 0 else d2).spiele_runde(lernen=False)
    AUSGABE = alt
    return ki.siege / runden

# ======================================================
# HAUPTPROGRAMM
# ======================================================

N = 10   # Anzahl Hölzer am Anfang

# Die Spieler werden erzeugt
Z = Zufallsspieler("ZU")
M = Mensch("Mensch")
KI = KISpieler("KI", N)

# Aufgabe 2: erst messen, dann trianieren, dann nochmal messen
print("Untrainierte KI gegen Zufall, Siegquote:", siegquote(N, KI, Z))

trainiere(N, KI, Z, 100)
print("Nach 100 Runden: ", siegquote(N, KI, Z))
trainiere(N, KI, Z, 1000)
print("Nach 1100 Runden:", siegquote(N, KI, Z))

# Aufgabe 3: zwei KIs, erst gegen Zuflal, dann gegeneinander
KI1 = KISpieler("KI1", N)
KI2 = KISpieler("KI2", N)
trainiere(N, KI1, Z, 1000)
trainiere(N, KI2, Z, 1000)
print("KI1 gegen Zufall:", siegquote(N, KI1, Z), " KI2 gegen Zufall:", siegquote(N, KI2, Z))
trainiere(N, KI1, KI2, 5000)
print("Nach KI-gegen-KI: KI1 gegen Zufall:", siegquote(N, KI1, Z), " KI2 gegen Zufall:", siegquote(N, KI2, Z))

# mal schauen was KI1 gelernt hat
print("Gelernte Gewichte von KI1 (Holzzahl: Gewichte für 1, 2, 3 Hölzer):")
for n in range(1, N+1):
    print("  ", n, ":", KI1.gewichte[n])

# zum schluss selber gegen die KI
if MIT_MENSCH:
    Test = Duell(N, KI, M)
    Test.spiele_runde(lernen=False)
