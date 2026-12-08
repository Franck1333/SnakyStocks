import flet as ft
import asyncio
import time
import datetime

#Obtention de la date et de l'heure actuelle
def temps_actuel():   
    tt = time.time()
    system_time = datetime.datetime.fromtimestamp(tt).strftime("%d/%m/%Y %H:%M:%S")
    print(("Voici la date et l'heure:",system_time))
    return system_time
#---------------------------------------------



if __name__ == "__main__":
    temps_actuel() #Permet d'obtenir la date et l'heure actuelle et de les afficher dans la console.
    #ft.run()
