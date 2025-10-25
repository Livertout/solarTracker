import urequests

class APIMeteo:
    def __init__(self):
        self.latitude = 45.492888
        self.longitude = 0.715288

    def meteo_defavorable(self):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={self.latitude}&longitude={self.longitude}&current_weather=true"
        try:
            r = urequests.get(url)
            data = r.json()
            windspeed = data["current_weather"]["windspeed"]
            return windspeed > 30
        except:
            return False
