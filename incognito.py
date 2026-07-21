import tempfile
import shutil
import os


class Incognito:

    def __init__(self):
        self.enabled = False
        self.profile = None



    def enable(self):

        if self.enabled:
            return


        self.profile = tempfile.mkdtemp(
            prefix="Pyoogle_Private_"
        )

        self.enabled = True

        return self.profile



    def disable(self):

        if not self.enabled:
            return


        if self.profile and os.path.exists(self.profile):

            shutil.rmtree(
                self.profile,
                ignore_errors=True
            )


        self.profile = None
        self.enabled = False



    def is_enabled(self):

        return self.enabled



    def get_profile(self):

        return self.profile