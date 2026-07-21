import json
import os


SETTINGS_FILE = "settings.json"


DEFAULT_SETTINGS = {
    "homepage": "https://www.google.com",
    "search_engine": "https://www.google.com/search?q=",
    "theme": "light",
    "download_folder": "Downloads",
    "save_history": True,
    "enable_extensions": True
}


class Settings:

    def __init__(self):

        self.settings = DEFAULT_SETTINGS.copy()

        self.load()



    def load(self):

        if os.path.exists(SETTINGS_FILE):

            try:

                with open(
                    SETTINGS_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    saved = json.load(f)

                    self.settings.update(saved)

            except:

                self.settings = DEFAULT_SETTINGS.copy()



    def save(self):

        with open(
            SETTINGS_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.settings,
                f,
                indent=4
            )



    def get(self, key):

        return self.settings.get(key)



    def set(self, key, value):

        self.settings[key] = value

        self.save()



    def reset(self):

        self.settings = DEFAULT_SETTINGS.copy()

        self.save()



    def get_all(self):

        return self.settings