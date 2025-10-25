import socket
import json
import network
#from bdd import BaseDeDonnees
#from utils import charger_config

class ServeurREST:
    def __init__(self, port=80):
        self.port = port
        #self.db = BaseDeDonnees()
        #self.config = charger_config()

    def demarrer(self):
        addr = socket.getaddrinfo('0.0.0.0', self.port)[0][-1]
        s = socket.socket()
        s.bind(addr)
        s.listen(1)
        print(f"Serveur REST en écoute sur le port {self.port}")
        while True:
            cl, addr = s.accept()
            print('Client connecté depuis', addr)
            request = cl.recv(1024).decode('utf-8')
            #print("Requête brute:", request)

            if "GET /logs" in request:
                #reponse = self.get_logs()
                self.envoyer_reponse(cl, "ici les logs")
            elif "GET /ipadress" in request:
                print(network.WLAN(network.STA_IF).ifconfig()[0])
            elif "POST /variables" in request:
                body = self.extraire_corps(request)
                self.update_variables(body)
                self.envoyer_reponse(cl, {"status": "ok"})
            elif "POST /ota" in request:
                body = self.extraire_corps(request)
                self.executer_ota(body.get("fichiers", []), body.get("url_base"))
                self.envoyer_reponse(cl, {"status": "OTA effectué"})
            else:
                self.envoyer_reponse(cl, {"erreur": "endpoint non reconnu"}, status=404)

            cl.close()

    def extraire_corps(self, req):
        try:
            return json.loads(req.split("\r\n\r\n")[1])
        except:
            return {}

    def envoyer_reponse(self, cl, data, status=200):
        cl.send(f"HTTP/1.1 {status} OK\r\nContent-Type: application/json\r\n\r\n")
        cl.send(json.dumps(data))

#     def get_logs(self):
#         try:
#             conn = self.db._connect()
#             cur = conn.cursor()
#             cur.execute("SELECT * FROM logs ORDER BY timestamp DESC LIMIT 10")
#             rows = cur.fetchall()
#             conn.close()
#             return {"logs": rows}
#         except Exception as e:
#             return {"erreur": str(e)}

#     def update_variables(self, variables):
#         try:
#             conn = self.db._connect()
#             cur = conn.cursor()
#             for nom, valeur in variables.items():
#                 cur.execute("INSERT OR REPLACE INTO variables VALUES (?, ?)", (nom, str(valeur)))
#             conn.commit()
#             conn.close()
#         except Exception as e:
#             print("Erreur update_variables:", e)

    def executer_ota(self, fichiers, url_base):
        import urequests
        for fichier in fichiers:
            try:
                url = f"{url_base}/{fichier}"
                print("Téléchargement :", url)
                r = urequests.get(url)
                with open(fichier, "w") as f:
                    f.write(r.text)
                print(f"{fichier} mis à jour.")
            except Exception as e:
                print("Erreur OTA sur", fichier, ":", e)

if __name__ == "__main__":
    serveur = ServeurREST()
    serveur.demarrer()
