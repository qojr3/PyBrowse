import os
import json


EXTENSION_FOLDER = "extensions"
CONFIG_FILE = "extensions.json"


class Extensions:

    def __init__(self):

        self.extensions = {}

        self.load()

        self.scan()



    def load(self):

        if os.path.exists(CONFIG_FILE):

            try:

                with open(
                    CONFIG_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    self.extensions = json.load(f)

            except:

                self.extensions = {}



    def save(self):

        with open(
            CONFIG_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.extensions,
                f,
                indent=4
            )



    def scan(self):

        if not os.path.exists(EXTENSION_FOLDER):

            os.makedirs(
                EXTENSION_FOLDER
            )


        for folder in os.listdir(EXTENSION_FOLDER):

            path = os.path.join(
                EXTENSION_FOLDER,
                folder
            )


            if os.path.isdir(path):

                if folder not in self.extensions:

                    self.extensions[folder] = {
                        "enabled": True,
                        "path": path
                    }


        self.save()



    def enable(self, name):

        if name in self.extensions:

            self.extensions[name]["enabled"] = True

            self.save()



    def disable(self, name):

        if name in self.extensions:

            self.extensions[name]["enabled"] = False

            self.save()



    def remove(self, name):

        if name in self.extensions:

            del self.extensions[name]

            self.save()



    def get_enabled(self):

        return [
            name
            for name, data in self.extensions.items()
            if data["enabled"]
        ]



    def get_all(self):

        return self.extensions