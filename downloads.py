import json
import os


DOWNLOAD_FILE = "downloads.json"


class Downloads:

    def __init__(self):
        self.downloads = []

        self.load()



    def load(self):

        if os.path.exists(DOWNLOAD_FILE):

            try:

                with open(
                    DOWNLOAD_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    self.downloads = json.load(f)

            except:

                self.downloads = []



    def save(self):

        with open(
            DOWNLOAD_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.downloads,
                f,
                indent=4
            )



    def add(
        self,
        filename,
        path,
        url
    ):

        download = {
            "filename": filename,
            "path": path,
            "url": url,
            "status": "Downloading",
            "progress": 0
        }


        self.downloads.append(
            download
        )


        self.save()


        return len(self.downloads) - 1



    def update(
        self,
        index,
        progress
    ):

        if index < len(self.downloads):

            self.downloads[index]["progress"] = progress

            self.save()



    def finish(
        self,
        index
    ):

        if index < len(self.downloads):

            self.downloads[index]["status"] = "Finished"

            self.downloads[index]["progress"] = 100

            self.save()



    def fail(
        self,
        index
    ):

        if index < len(self.downloads):

            self.downloads[index]["status"] = "Failed"

            self.save()



    def remove(
        self,
        index
    ):

        if index < len(self.downloads):

            self.downloads.pop(index)

            self.save()



    def get_all(self):

        return self.downloads