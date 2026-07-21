import json
import os


BOOKMARK_FILE = "bookmarks.json"


class Bookmarks:

    def __init__(self):
        self.bookmarks = []

        self.load()



    def load(self):

        if os.path.exists(BOOKMARK_FILE):

            try:
                with open(
                    BOOKMARK_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    self.bookmarks = json.load(f)

            except:

                self.bookmarks = []



    def save(self):

        with open(
            BOOKMARK_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.bookmarks,
                f,
                indent=4
            )



    def add(self, title, url):

        # prevent duplicates

        for bookmark in self.bookmarks:

            if bookmark["url"] == url:
                return False


        self.bookmarks.append(
            {
                "title": title,
                "url": url
            }
        )


        self.save()

        return True



    def remove(self, url):

        self.bookmarks = [
            b for b in self.bookmarks
            if b["url"] != url
        ]

        self.save()



    def exists(self, url):

        for bookmark in self.bookmarks:

            if bookmark["url"] == url:
                return True

        return False



    def get_all(self):

        return self.bookmarks