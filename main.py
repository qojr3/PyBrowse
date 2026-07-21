import sys
import os

# Disable sandbox and security features BEFORE importing PyQt6
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--no-sandbox --disable-web-security --disable-features=IsolateOrigins,site-per-process --no-proxy-server"

from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineCore import QWebEngineProfile

from browser import Browser



def main():

    app = QApplication(sys.argv)


    app.setApplicationName(
        "Pyoogle"
    )


    # enable persistent browser storage

    profile = QWebEngineProfile.defaultProfile()

    profile.setHttpCacheType(QWebEngineProfile.HttpCacheType.NoCache)

    profile.setPersistentStoragePath(
        "PyoogleData"
    )


    window = Browser()

    window.show()

    # Create first tab AFTER window is shown and app is initialized
    window.new_tab()

    sys.exit(
        app.exec()
    )



if __name__ == "__main__":

    main()