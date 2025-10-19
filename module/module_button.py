from grovepi import *
from grove_rgb_lcd import *
import time
def button_return(port_button):
    # Configurer le port du bouton et l'écran LCD
    pinMode(port_button, "INPUT")
    setRGB(0, 128, 64)  # Couleur de l'écran LCD (0, 128, 64) correspond à une teinte
    print("on va lire le bouton D ",port_button)
    # Lire l'état du bouton
    if digitalRead(port_button) == 1:
        return 1
    else:
        return 0
