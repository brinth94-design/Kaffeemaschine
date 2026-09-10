import random
import json
#import numpy as np
import random
import time
import os
import subprocess

class Spannungsquelle:
    def __init__(self):
        self.eingangsspannung =0
        self.zeitperiode=0.5
    def einschalten_spannungsversorgung(self,zeitdifferenz):
        """Schaltet die Spannungsversorgung ein."""
        self.eingangsspannung = 230*(zeitdifferenz/self.zeitperiode)
        return self.eingangsspannung
    def ausschalten_spannungsversorgung(self,zeitdifferenz):
            """Schaltet die Spannungsversorgung ein."""
            if self.eingangsspannung >0:
                self.eingangsspannung = self.eingangsspannung*(1-(zeitdifferenz-0.5)/self.zeitperiode)
            else:
                self.eingangsspannung=0
            return self.eingangsspannung
    def get_eingangsspannung(self):
        if self.eingangsspannung >0:
            return self.eingangsspannung
        else:
            return 0

def clear_console():
    # Prüft, ob das Skript auf Windows läuft
    if os.name == "nt":
        # Ruft 'cls' (Clear-Host) in der PowerShell/Eingabeaufforderung auf
        subprocess.run("cls", shell=True)
    else:
        # Für Linux und macOS
        subprocess.run("clear", shell=True)

if __name__=="__main__":
    # 1. Konsole leeren
    clear_console()

    #Spannungsquelle wird erstellt
    spannungsquelle1=Spannungsquelle()

    #Verzögerung wird eingestellt
    zeit1=time.time()
    print("Startzeit:",zeit1)

    while True:
        time.sleep(0.1)  # Wartet 100 Millisekunden
        zeit2=time.time()
        differenz=zeit2-zeit1
        print("Differenz: ",differenz)

        #Die Zeitdifferenz wird überprüft, und die Spannungsversorgung wird eingeschaltet, wenn die Differenz größer als 0.2 Sekunden ist.
        if(differenz>0.2 and differenz<0.5):
            spannungsquelle1.einschalten_spannungsversorgung(differenz)
        elif(differenz>0.5):
            spannungsquelle1.ausschalten_spannungsversorgung(differenz)

        print("Eingangsspannung beträgt:",spannungsquelle1.get_eingangsspannung())

        if(differenz>1):
            break
        