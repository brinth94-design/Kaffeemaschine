import random
import json
#import numpy as np
import random
import time

class TemperaturSensor:
    def __init__(self,min_temp,max_temp):
        self.min_temp = min_temp
        self.max_temp = max_temp
        self.aktuelle_temp = None
    def temperatur_messen(self):
            #Zeit für das Messen der Wassertemperatur im Wassertank
            time.sleep(20)
            return random.randint(0, 100)