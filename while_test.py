import random
import json
#import numpy as np
import random
import time

if __name__=="__main__":
    #Überschreitung des Schwellwerts überprüfen
    a=0
    schwellwert=20
    while a<schwellwert:
        print("Die Zahl a beträgt ",a,".")
        a=a+1
    if a==schwellwert:
        print("Die Zahl a hat den Schwellwert erreicht.")

    #Bestimmung des maximalen Wertes
    a_vektor=[2,7,15,4,13]
    max=a_vektor[0]
    for a_teil in a_vektor:
        if a_teil >max:
            max=a_teil
    print("Der maximale Wert ist:",max)