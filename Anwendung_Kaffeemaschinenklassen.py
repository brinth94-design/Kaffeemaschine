import Kaffeemaschine.Kaffeemaschine as km


def fuellstandaktualisieren():
    fuellstand=tank.pruefenFuellstand()
    fassungsvermoegen=tank.fassungsvermoegen
    return fuellstand,fassungsvermoegen

def llvoll(fuellstand,fassungsvermoegen):
    if fuellstand==fassungsvermoegen:
        print("Der Tank ist voll.")
        #print("Nach dem Füllen beträgt der Füllstand: ", fuellstand, "ml") # Ausgabe: 4000 ml
    else:
        print("Der Tank ist nicht voll.")
        #print("Nach dem Füllen beträgt der Füllstand: ", fuellstand, "ml") # Ausgabe: 4500 ml

tank=km.Wassertank(4000) #Tank mit 4000 ml Kapazität
fuellstand,fassungsvermoegen=fuellstandaktualisieren()#Die Anfangswerte werden aktualisiert
print("Am Anfang beträgt der Füllstand: ", tank.pruefenFuellstand(), "ml")  # Ausgabe: 0 ml
llvoll(fuellstand,fassungsvermoegen)
tank.fuellen(3000)        # 3000 ml einfüllen
fuellstand,fassungsvermoegen=fuellstandaktualisieren() #Die Werte werden aktualisiert
print("Nach dem Füllen beträgt der Füllstand: ", tank.pruefenFuellstand(), "ml") # Ausgabe: 3000 ml
llvoll(fuellstand,fassungsvermoegen)
tank.entleeren(500)       # 500 ml entleeren
fuellstand,fassungsvermoegen=fuellstandaktualisieren()#Die Werte werden aktualisiert
print("Nach dem Entleeren beträgt der Füllstand: ", tank.pruefenFuellstand(), "ml") # Ausgabe: 2500 ml
tank.fuellen(2000)        # 2000 ml einfüllen
fuellstand,fassungsvermoegen=fuellstandaktualisieren()#Die Werte werden aktualisiert
print("Nach dem Füllen beträgt der Füllstand: ", tank.pruefenFuellstand(), "ml") # Ausgabe: 4000 ml
llvoll(fuellstand,fassungsvermoegen)


