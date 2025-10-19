from playsound import playsound
from gtts import gTTS

# si le fichier n'est pas présent justte le rename de la même manière pour reset

def spell(letter):#str en entrée
    playsound("module/Ressources/Audio/"+letter+".mp3")

def recordmot(record):#str en entrée
    tts = gTTS(record,lang='fr')
    tts.save("speech.mp3")

def diremot():
    playsound('speech.mp3')#doit être dans le même répertoire