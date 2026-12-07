# Definiere Gewichte und Schwellenwert als globale Variablen
w1 = 1
w2 = 0.5
theta = 2

def perceptron_output(x1,x2):
    global w1
    global w2
    global theta

    u = (x1*w1) + (x2*w2)
    if u >= theta:
        return True
    elif u < theta and u >= 0:
        return False

#liste der zu testenden Tiere
animals = {
    'a' : (3,0),
    'b' : (0,3),
    'c' : (0.5,2),
    'd' : (2,0.5)
}


# Einordnung der Ergebnisse
import matplotlib.pyplot as plt
plt.figure(figsize=(3,3)) # Größe des Diagramms festlegen
plt.xlabel('x-Achse'); plt.ylabel('y-Achse') # Label für die Koordinatenachsen
plt.axis([0, 5, 0, 5]) # Achsen-Bereiche festlegen; Syntax: plt.axis([xmin, xmax, ymin, ymax])

for a in animals.values():
    threat = perceptron_output(a[0],a[1])
    if threat == True:
        colour = 'red'
    else: colour = 'blue'
    plt.scatter(a[0],a[1], s=300, color=colour) # Einen Punkt zeichnen

plt.grid(True)         # Diagramm-Gitter einblenden
plt.show()             # Diagramm anzeigen