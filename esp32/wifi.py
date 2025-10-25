import network
import time

def connecter_wifi():

    ssid = "Livebox-1800"
    password = "yHn2drwHmrzMtNXHcf"

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print(f"Connexion à {ssid}...")
        wlan.connect(ssid, password)
        timeout = 10
        while not wlan.isconnected() and timeout > 0:
            time.sleep(1)
            timeout -= 1

    if wlan.isconnected():
        print("Wi-Fi connecté :", wlan.ifconfig()[0])
    else:
        print("Échec de connexion Wi-Fi")

connecter_wifi()
