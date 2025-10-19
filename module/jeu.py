import random
import csv
import main
from grovepi import *
from grove_rgb_lcd import *

# si le fichier n'est pas présent justte le rename de la même manière pour reset

motsdonnees = open("module/mots.txt", "r")
lecture = motsdonnees.readlines()
N_lignes = len(lecture)



def epeler(): # récupère un mot au hasard dans une liste prédéfinie 
    mot = lecture[random.randint(0, N_lignes-1)]
    return mot.strip()

def game(playername, currentscore): # playername : str  nom du joueur pour le csv,  currentscore : à initialiser à 0 toujours quand on lance la fonction
    motaepeler = epeler()
    text = 'mot:'+motaepeler
    setText_norefresh(text)
    motjoueur = main.ecriremessage()
    if (motjoueur == motaepeler):
        currentscore = currentscore + 100
        setText_norefresh('Bravo, Allez un autre')
        game(playername, currentscore)
    else :
        text = 'Dommage score :\n'+str(currentscore)
        setText_norefresh(text)
        with open('DASHBOARD/highscore.csv', 'a', newline='') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow([[playername, currentscore]])


