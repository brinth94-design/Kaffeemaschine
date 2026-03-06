import random
import json
import numpy as np
import random
import time

start=time.time()
class TemperaturSensor:
    def __init__(self,min_temp,max_temp):
        self.min_temp = min_temp
        self.max_temp = max_temp
        self.aktuelle_temp = None
    def temperatur_messen(self):
            #Zeit für das Messen der Wassertemperatur im Wassertank
            time.sleep(20)
            return random.randint(0, 100)
class Wassertank:
    def __init__(self, fassungsvermoegen):
        self.fassungsvermoegen = fassungsvermoegen  # maximale Kapazität in ml
        self.fuellstand = 0  # aktueller Füllstand in ml
        # Ensure there is a Netzteil and Kaffeemaschine available. If not, create defaults.
        try:
            # If a global Netzteil status exists, use it (legacy support)
            status = globals().get('status_Netzteil', False)
        except Exception:
            status = False

        # Create a default Netzteil and Kaffeemaschine for this tank
        self.netzteil = Netzteil(230)
        # For safety, do not block if Netzteil should remain off; leave it off by default
        # but you can enable it explicitly by calling self.netzteil.einschalten()
        # Create the Kaffeemaschine instance associated with this tank
        self.km = Kaffeemaschine(self.netzteil.status)
        # Record whether the machine started successfully
        try:
            self.km.Wassertank_Freigabe = self.km.start()
        except Exception:
            self.km.Wassertank_Freigabe = False

    def fuellen(self, menge):
        if self.km.Wassertank_Freigabe==True:
            """Tank um 'menge' ml auffüllen, aber nicht über Maximum hinaus."""
            self.fuellstand = min(self.fuellstand + menge, self.fassungsvermoegen)
        else:
            print("Der Tank kann nicht gefüllt werden, da die Kaffeemaschine nicht gestartet ist.")
    def entleeren(self, menge):
        if self.km.Wassertank_Freigabe==True:
            """Tank um 'menge' ml entleeren, aber nicht unter 0 gehen."""
            self.fuellstand = max(self.fuellstand - menge, 0)
        else:
            print("Der Tank kann nicht entleert werden, da die Kaffeemaschine nicht gestartet ist.")

    def pruefenFuellstand(self):
        """Gibt den aktuellen Füllstand zurück."""
        return self.fuellstand

class Wasserpumpe:
    def __init__(self,aktuelleTemp,status_Netzteil):
        self.aktuelleTemp=aktuelleTemp
        self.aktuelleTemp=self.aktuelleTemp +random.uniform(-20,20)
        #netzteil=Netzteil()
        self.status_Netzteil=status_Netzteil
    def pumpen_starten(self,aktuelleTemperatur):
        #Überschreitung der maximalen Empfangszeit wird von der Wasserpumpe erkannt
        end=time.time()
        if(end-start>60):
            print("Die Zeit für den Empfang des Temperaturwertes wurde überschritten.")
            pumpenstart=False
            maßnahme_temperatur="Ursache für Timeout überprüfen"
            return pumpenstart, maßnahme_temperatur
        # Überprüft die Einhaltung des Temperaturbereichs
        elif self.status_Netzteil==True:
            print("Die Pumpe wird mit Strom versorgt.")
            if self.aktuelleTemp>50 and self.aktuelleTemp<=100:
                print("Die Pumpe startet.")
                pumpenstart=True
                maßnahme_temperatur="kein"
                return pumpenstart, maßnahme_temperatur
            elif self.aktuelleTemp <50:
                print("Die Pumpe kann nicht starten, da die Temperatur zu niedrig ist.")
                pumpenstart=False
                maßnahme_temperatur="erhöhen"
                return pumpenstart,maßnahme_temperatur
            else:
                pumpenstart=False
                maßnahme_temperatur="verringern"
                return pumpenstart,maßnahme_temperatur
        else:
            print("Die Pumpe kann nicht starten, weil die Pumpe keinen Strom vom Netzteil erhält.")
            pumpenstart=False
            maßnahme_temperatur="Netzteil anschließen"
            return pumpenstart,maßnahme_temperatur
        

class Netzteil:
    def __init__(self, spannung):
        self.spannung = spannung
        self.status= False  # Netzteil ist standardmäßig ausgeschaltet
        
    def einschalten(self):
        self.status = True
        print("[NETZTEIL] Netzteil eingeschaltet ({} V)".format(self.spannung))

    def ausschalten(self):
        self.status = False
        print("[NETZTEIL] Netzteil ausgeschaltet")

    def ueberwachen(self):
        if not self.status:
            print("[NETZTEIL] Keine Spannung – Netzteil ist aus!")
        elif self.spannung <200:
            print("Die Netzspannung ist zu gering.")
        else:
            print("[NETZTEIL] Spannung stabil: {} V".format(self.spannung))

    def getSpannung(self):
        return self.spannung if self.status else 0.0

class Kaffeemaschine:
    def __init__(self,status_Netzteil):
        #netzteil=Netzteil()
        self.status_Netzteil=status_Netzteil
    def start(self):
        if  self.status_Netzteil==True:
            print("[KAFFEE] Starte Kaffeemaschine...")
            return True
        else:
            print("[KAFFEE] Netzteil ist ausgeschaltet. Bitte einschalten.")
            return False

    def stop(self):
        print("[KAFFEE] Stoppe Kaffeemaschine...")

if __name__ == "__main__":
    messung_json={}
    for i in range(5):
        netzteil=Netzteil(100)
        netzteil.ausschalten()
        netzteil.ueberwachen()
        status_Netzteil=netzteil.status
        print("Netzteil ist:",netzteil.status)
        km=Kaffeemaschine(status_Netzteil)
        km.start()
        #Temperatursensor testen
        temperatursensor1=TemperaturSensor(0,100)
        aktuelleTemperatur=temperatursensor1.temperatur_messen()
        print("Die gemessene Temperatur ist:",aktuelleTemperatur,"°C")
        #Pumpe testen
        pumpe1=Wasserpumpe(aktuelleTemperatur,status_Netzteil)
        pumpe1.pumpen_starten(aktuelleTemperatur)
        pumpenstart, maßnahme_temperatur=pumpe1.pumpen_starten(aktuelleTemperatur)
        print("Die Maßnahme für die Wassertemperatur ist:"+maßnahme_temperatur)
        # Beispiel
        tank = Wassertank(2000)
        
        #Füllen testen
        fuellmenge1=random.randint(500,4000)
        tank.fuellen(fuellmenge1)
        fuellmenge2=random.randint(500,4000)
        tank.fuellen(fuellmenge2)
        print("Füllstand:", tank.pruefenFuellstand(), "ml")
        #Entleeren testen
        entleermenge=random.randint(300,1500)
        tank.entleeren(entleermenge)
        print("Füllstand nach Entleerung:", tank.pruefenFuellstand(), "ml")
        
        #Daten in JSON speichern
        messung={
                    "Temperatur": aktuelleTemperatur,
                    "Füllstand": tank.pruefenFuellstand(),
                    "Pumpe gestartet": pumpenstart,
                    "Maßnahme für die gemessene Temperatur": maßnahme_temperatur
                }
        messung_json[i]=messung
        with open("messung_kaffeemaschine.json", "w", encoding="utf-8") as f:
            json.dump(messung_json, f, ensure_ascii=False, indent=4)