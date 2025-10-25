from machine import Pin
import time

class ControleurMoteur:
    def __init__(self):
        self.moteur_x_1 = Pin(14, Pin.OUT)
        self.moteur_x_2 = Pin(27, Pin.OUT)
        self.moteur_y_1 = Pin(26, Pin.OUT)
        self.moteur_y_2 = Pin(25, Pin.OUT)

    def ajuster_position(self, azimuth, elevation):
        self.moteur_x_1.on()
        self.moteur_x_2.off()
        time.sleep(1)
        self.stop()

    def repli_soir(self):
        self.moteur_x_1.off()
        self.moteur_x_2.on()
        self.moteur_y_1.off()
        self.moteur_y_2.on()
        time.sleep(5)
        self.stop()

    def mettre_a_plat(self):
        self.moteur_y_1.on()
        self.moteur_y_2.off()
        time.sleep(2)
        self.stop()

    def stop(self):
        self.moteur_x_1.off()
        self.moteur_x_2.off()
        self.moteur_y_1.off()
        self.moteur_y_2.off()
