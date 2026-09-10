class Auto:
    def __init__(self,marke):
        self.strecke=0
        self.marke=marke
    def fahren(self,geschwindigkeit,zeit):
        self.strecke=self.strecke+geschwindigkeit*zeit
        return self.strecke
    def getMarke(self):
        return self.marke

if __name__=="__main__":
    # Geschwindigkeit in km/h
    geschwindigkeit_porsche=100*(1000/3600)
    # Zeit in Sekunde
    zeit_porsche=10
    #Marke des Autos
    marke="Porsche"
    auto_porsche=Auto(marke)
    print("Die  zurückgelegte Strecke des Autos",auto_porsche.getMarke()," beträgt: ",auto_porsche.fahren(geschwindigkeit_porsche,zeit_porsche)/1000,"km")
    print("Die  zurückgelegte Strecke des Autos",auto_porsche.getMarke()," beträgt: ",auto_porsche.fahren(geschwindigkeit_porsche,zeit_porsche)/1000,"km")

    # Geschwindigkeit in km/h
    geschwindigkeit_lamborghini=250*(1000/3600)
    # Zeit in Sekunde
    zeit_lamborghini=10
    #Marke des Autos
    marke="Lamborghini"
    auto_lamborghini=Auto(marke)
    print("Die  zurückgelegte Strecke des Autos",auto_lamborghini.getMarke()," beträgt: ",auto_lamborghini.fahren(geschwindigkeit_lamborghini,zeit_lamborghini)/1000,"km")
    print("Die  zurückgelegte Strecke des Autos",auto_lamborghini.getMarke()," beträgt: ",auto_lamborghini.fahren(geschwindigkeit_lamborghini,zeit_lamborghini)/1000,"km")