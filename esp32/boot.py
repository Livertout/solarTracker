import _thread
import ntptime
import time
#from bdd import BaseDeDonnees
from moteur import ControleurMoteur
from soleil import APISoleil
from meteo import APIMeteo
from api_server import ServeurREST
import wifi

def est_soir():
    return time.localtime()[3] < 2

def demarrer_api():
    try:
        serveur = ServeurREST()
        serveur.demarrer()
    except Exception as e:
        print("Erreur dans le serveur REST:", e)


wifi.connecter_wifi()
_thread.start_new_thread(demarrer_api, ())

def boucle_principale():
    #config = charger_config()
    #db = BaseDeDonnees()
    moteur = ControleurMoteur()
    api_soleil = APISoleil()
    api_meteo = APIMeteo()
    ntptime.settime()

    while True:
        try:
            #db.init_db()
            #db.log("DEBUT", "Début de la boucle")
            print("Début de la boucle")
            print(time.localtime())
            if api_meteo.meteo_defavorable():
                moteur.mettre_a_plat()
                #db.log("ACTION", "Panneau mis à plat (météo défavorable)")
                print("Panneau mis à plat (météo défavorable)")
            else:
                azimuth, elevation = api_soleil.get_position()
                moteur.ajuster_position(azimuth, elevation)
                #db.log("ACTION", f"Panneau ajusté - Azimuth: {azimuth}, Élévation: {elevation}")
                print(f"Panneau ajusté - Azimuth: {azimuth}, Élévation: {elevation}")
                
            if est_soir():
                moteur.repli_soir()
                #db.log("ACTION", "Panneau replié pour la nuit")
                print("Panneau replié pour la nuit")
            else:
                print(f"N'est pas le soir")

            #db.log("FIN", "Fin de la boucle")
            print("Fin de la boucle")
        except Exception as e:
            #db.log("ERREUR", str(e))
            print(str(e))

        time.sleep(600)

boucle_principale()
