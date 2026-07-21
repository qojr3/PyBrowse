import json
import os
from datetime import datetime


HISTORY_FILE = "history.json"


class History:

    def __init__(self):

        self.history = []

        self.load()



    def load(self):

        if os.path.exists(HISTORY_FILE):

            try:

                with open(
                    HISTORY_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    self.history = json.load(f)

            except:

                self.history = []



    def save(self):

        with open(
            HISTORY_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.history,
                f,
                indent=4
            )



    def add(
        self,
        title,
        url
    ):

        if not url.startswith(
            "http"
        ):
            return


        entry = {

            "title": title,

            "url": url,

            "time": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        }


        self.history.append(
            entry
        )


        # keep only last 500 pages

        if len(self.history) > 500:

            self.history.pop(0)


        self.save()



    def search(
        self,
        text
    ):

        text = text.lower()


        return [

            item

            for item in self.history

            if text in item["title"].lower()

            or text in item["url"].lower()

        ]



    def remove(
        self,
        url
    ):

        self.history = [

            item

            for item in self.history

            if item["url"] != url

        ]

        self.save()



    def clear(self):

        self.history = []

        self.save()



    def get_all(self):

        return self.history