# Lege fest, ob das Notebook in der lite-Version asugeführt wird
# (Bei lokaler Ausführung müssen einige Zeilen geringfügig angepasst werden)
run_in_lite_version = True

# nur für jupyter lite notwendig
if run_in_lite_version:
    from IPython.display import display, HTML

# Importiere benötigte Pakete
import pandas as pd
import plotly.express as px

# Importiere Daten
df_tiere = pd.read_csv('tiere_gefaehrlichkeit.csv', sep=';')
df_tiere.head()

# Visualisiere Daten
fig = px.scatter(df_tiere, x="Zahngröße", y="Augengröße",color="Gefahr",height=350, width=400)
if run_in_lite_version:
    display(HTML(fig.to_html())) # jupyter lite
else:
    fig.show() # jupyter notebook lokal

# Erzeuge numerische Daten
df_tiere_num = df_tiere.replace(['ungefährlich','gefährlich'],[0,1])
df_tiere_num.head()

# Definiere Gewichte und Schwellwert als globale Variablen
w1 = 1
w2 = 1
theta = 1

#Funktion für den Output des KNN 
def perceptron_output(x1, x2): 
    global w1, w2, theta
    if  w1*x1+w2*x2>= theta:
        return 1
    else:
        return 0

# Teste Perzeptron
perceptron_output(0,1)

def plot_heatmap(x_min=0, x_max=4, y_min=0, y_max=3,resolution = 50):
    delta_x = x_max-x_min
    delta_y = y_max-y_min

    heatmap = pd.DataFrame(index = [y_min+i*delta_y/resolution \
                                    for i in reversed(range(resolution+1))])

    for x in [x_min+i*delta_x/resolution for i in range(resolution+1)]:
        heatmap[x] = [perceptron_output(x,y_min+i*delta_y/resolution) \
                      for i in reversed(range(resolution+1))]
    
    #display(heatmap)
    fig = px.imshow(heatmap, text_auto=False, color_continuous_scale="RdBu_r", \
                    height=300, width=300,\
                    origin='lower',zmin=0,zmax=1,\
                        labels=dict(x="Zahngröße", y="Augengröße", color="Gefahr"))
    
    if run_in_lite_version:
        display(HTML(fig.to_html())) # jupyter lite
    else:
        fig.show() # jupyter notebook lokal

plot_heatmap()

# Funktion zur Berechnung der Genauigkeit des Perzeptrons
# Die Funktion gibt den Anteil der korrekt klassifizierten Tiere zurück
def accuracy():
    #Erstelle Spalte mit interpretierten Outputs des KNN
    Outputs=[]

    for i in range(len(df_tiere)):
        output = perceptron_output(df_tiere.iloc[i]['Zahngröße'],df_tiere.iloc[i]['Augengröße'])
        
        if output > 0:
            Outputs.append('gefährlich')
        elif output <= 0:
            Outputs.append('ungefährlich')
            
    df_tiere['Vorhersagen'] = Outputs

    #display(df_tiere.head() )
    return sum(df_tiere['Gefahr'] == df_tiere['Vorhersagen']) / len(df_tiere)

accuracy()

# Falsch Klassifizierte Tiere
df_tiere[df_tiere['Gefahr'] != df_tiere['Vorhersagen']]

# Berechne wie viele Beispiele korrekt klassifiziert werden 
sum(df_tiere['Gefahr'] == df_tiere['Vorhersagen'])

# Lernrate
lr=0.3

# Delta-Regel, alle Datenssätzen, Minibatch der Größe Eins
def delta_regel(w1, w2, theta):
    global lr
    for i in range(len(df_tiere_num)):
        Y = df_tiere_num.iloc[i]['Gefahr'] # Klassifikation des Tiers
        y = perceptron_output(df_tiere_num.iloc[i]['Zahngröße'],df_tiere_num.iloc[i]['Augengröße'])
        delta = Y-y # Outputfehler des Perzeptrons
        w1    += lr*delta*df_tiere_num.iloc[i]['Zahngröße'] # lr: Lernrate
        w2    += lr*delta*df_tiere_num.iloc[i]['Augengröße']
        theta -= lr*delta 
    return w1, w2, theta

# Parameter für das Perzeptron
w1 = 1 #-1
w2 = 0.5 #1
theta = 1

print("Anteil korrekte Vorhersagen vor dem Training:  ", accuracy())
w1, w2, theta = delta_regel(w1, w2, theta)
print("Anteil korrekte Vorhersagen nach dem Training: ", accuracy())
plot_heatmap()

# Berechne n Epochen, Abbbruch wenn 100% erreicht
def calc_epochs_delta(n):
    global w1, w2, theta
    for epoch in range(n):
        print(" Calc epoch no.", epoch, end=" ... ")
        w1, w2, theta = delta_regel(w1, w2, theta)
        #print(w1,w2,theta, end=" ")
        print("Accuarcy: ", accuracy())
        if accuracy() == 1:
            return epoch

# Lernrate
lr=0.5

#Festlegung der Parameter für das Perzeptron
w1    =  1
w2    = -1 
theta =  1 

# Anzahl der Epochen bis 100% Genauigkeit erreicht sind
print( "Number of epochs to 100% :", calc_epochs_delta(100) )

# Zeichne Heatmap und Vergleich mit den Daten
plot_heatmap(x_min=0, x_max=4, y_min=0, y_max=4,resolution = 100)
fig = px.scatter(df_tiere, x="Zahngröße", y="Augengröße",color="Gefahr",\
                 height=280, width=350)

if run_in_lite_version:
    display(HTML(fig.to_html())) # jupyter lite
else:
    fig.show() # jupyter notebook lokal

import random

lr = 1
w1 = random.normalvariate(-10,3)
w2 = random.normalvariate(10,5)
theta = random.normalvariate(3,3)

print( "Number of epochs to 100% :", calc_epochs_delta(300) )