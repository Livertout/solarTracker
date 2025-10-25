import urequests

class APISoleil:
    def __init__(self):
        self.api_key = "fe2a14af32a2467585d32568e1661b1c"
        self.latitude = 45.492888
        self.longitude = 0.715288

    def get_position(self):
        url = f"https://api.ipgeolocation.io/astronomy?apiKey={self.api_key}&lat={self.latitude}&long={self.longitude}"
        try:
            r = urequests.get(url)
            data = r.json()
            azimuth = float(data["sun_azimuth"])
            elevation = float(data["sun_altitude"])
            print(elevation)
            return azimuth, elevation
        except:
            return 180.0, 45.0
