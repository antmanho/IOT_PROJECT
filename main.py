from module.grovepi import *
from module.grove_rgb_lcd import *
import time
import module.module_button as button
import module_trie as renvoie
import smbus
import time
from module.jeu import *




# Adresse I2C du capteur 9DOF
imu_address = 0x69

# Initialise le bus I2C (le numéro peut varier selon le modèle de Raspberry Pi)
bus = smbus.SMBus(1)

# Active l'accéléromètre en configurant le registre PWR_MGMT_1
bus.write_byte_data(imu_address, 0x6B, 0)
setRGB(0, 128, 64)  # Couleur de l'écran LCD (0, 128, 64) correspond à une teinte de bleu
x = ""
c = 0
alphabet = { tuple([1, 1, 1, 1, 0, 0, 1]): "A", tuple([0, 0, 0, 0, 1, 0, 1]): "B", tuple([0, 0, 0, 0, 0, 0, 1]): "C",tuple([0, 0, 1, 0, 1, 0, 0]): "D",tuple([1, 1, 1, 1, 1, 0, 1]): "E",tuple([0, 0, 0, 0, 1, 1, 0]): "F",tuple([1, 1, 1, 0, 0, 1, 0]): "G", tuple([0, 1, 1, 0, 1, 0, 0]): "H",tuple([0, 1, 1, 1, 1, 0, 1]): "I",tuple([1, 1, 1, 0, 0, 0, 0]): "L",tuple([0, 0, 0, 1, 1, 0, 1]): "O", tuple([1, 1, 1, 0, 1, 0, 0]): "R", tuple([1, 1, 1, 1, 1, 1, 1]): "S", tuple([0, 0, 0, 1, 0, 0, 1]): "T",tuple([1, 1, 0, 0, 1, 0, 1]): "U", tuple([1, 1, 0, 0, 1, 0, 0]): "V", tuple([1, 0, 0, 0, 1, 0, 0]): "W", tuple([1, 1, 0, 0, 0, 0, 0]): "X",tuple([0, 1, 1, 1, 0, 0, 1]): "Y"}
def ecriremessage() :
    while True:
                    tour = 1
                    lettre = None
        
                    # laisse le temps de rentrer la lettre
                    for k in range (0,4):
                        setText_norefresh("lettre numero {} :\nTimer : {}".format(tour, 5-k))
                        time.sleep(1)

        

                    # Lire l'état des boutons des ports digitals D2 à D8 
                    L = []
                    for k in range(2, 9):
                        time.sleep(0.2)
                        L.append(button.button_return(k))
                    key = tuple(L)
                    print(L)
        
                    # c permet de compter le nombre de fois ou la liste L apparait dans le dico 
                    c = 0
                    for clef in alphabet.keys():
                        if clef == key:
                            c = c + 1
                    # Si le bouton est enfoncé,et que la lettre existe,  afficher "x" sur l'écran LCD
                    if c == 1 :     #assure que la lettre existe
                        lettre = alphabet[key]       
                    
                    elif c > 1  :
                        lettre = renvoie.LaBonneLettre(c,tuple(L),)
                    else :
                        lettre = " "
                
                
                    x = x + lettre
                    setText_norefresh("mot actuel:\n"+x)
                
                    if x[len(x)-1]==" " and x[len(x)-2]==" ":
                        del(x[len(x)-2 : len(x)]) # On supprime les éléments d’indices 1 à 3 exclu.
                        return x
while True :
    setText_norefresh("A) TRADUIRE\nB)JOUER")

    key = tuple([0, 0, 0, 0, 0, 0, 0])
    reponse = "aucune"

# detecte choix
    while key != tuple([1, 1, 1, 1, 0, 0, 1]) or key != tuple([0, 0, 0, 0, 1, 0, 1]):
        reponse = "aucune"  
        L=[]
        for k in range(2, 9):   
            time.sleep(0.2)
            L.append(button.button_return(k))
            key = tuple(L)
        if key == tuple([1, 1, 1, 1, 0, 0, 1]) :
            reponse = "A"
        elif key ==tuple([0, 0, 0, 0, 1, 0, 1]):
            reponse = "B"
            
        if reponse == "A" :
            setText_norefresh("TU AS 5s/lettre:")
            time.sleep(1)
            setText_norefresh("GOO")
            time.sleep(1)
            ecriremessage()
            
       
        if reponse == "B": 
            setText_norefresh("")
            setText_norefresh("Entrer nom joueur :\n")
            playername1 = ecriremessage()
            game(playername1,0)
