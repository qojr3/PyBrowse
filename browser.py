from PyQt6.QtWidgets import (
    QMainWindow,
    QTabWidget,
    QToolBar,
    QLineEdit
)

from PyQt6.QtCore import QUrl

from PyQt6.QtGui import (
    QAction,
    QShortcut,
    QKeySequence
)

from PyQt6.QtWebEngineWidgets import QWebEngineView


from bookmarks import Bookmarks
from history import History
from downloads import Downloads
from incognito import Incognito
from settings import Settings
from newtab import NewTab

from history_page import HistoryPage
from bookmarks_page import BookmarksPage
from downloads_page import DownloadsPage
from settings_page import SettingsPage



class Browser(QMainWindow):

    def __init__(self):

        super().__init__()


        self.setWindowTitle(
            "PyBrowse"
        )

        self.resize(
            1200,
            800
        )


        # managers

        self.settings = Settings()

        self.bookmarks = Bookmarks()

        self.history = History()

        self.downloads = Downloads()

        self.incognito = Incognito()

        self.newtab = NewTab()



        # tabs

        self.tabs = QTabWidget()

        self.tabs.setTabsClosable(
            True
        )

        self.tabs.tabCloseRequested.connect(
            self.close_tab
        )

        self.setCentralWidget(
            self.tabs
        )



        # toolbar

        toolbar = QToolBar()

        self.addToolBar(
            toolbar
        )



        back = QAction(
            "←",
            self
        )

        back.triggered.connect(
            lambda:
            self.current().back()
        )


        forward = QAction(
            "→",
            self
        )

        forward.triggered.connect(
            lambda:
            self.current().forward()
        )


        refresh = QAction(
            "⟳",
            self
        )

        refresh.triggered.connect(
            lambda:
            self.current().reload()
        )


        home = QAction(
            "⌂",
            self
        )

        home.triggered.connect(
            self.home
        )


        bookmark = QAction(
            "⭐",
            self
        )

        bookmark.triggered.connect(
            self.add_bookmark
        )


        toolbar.addAction(back)
        toolbar.addAction(forward)
        toolbar.addAction(refresh)
        toolbar.addAction(home)
        toolbar.addAction(bookmark)



        # url bar

        self.urlbar = QLineEdit()

        self.urlbar.returnPressed.connect(
            self.navigate
        )


        toolbar.addWidget(
            self.urlbar
        )



        # shortcuts

        QShortcut(
            QKeySequence("Ctrl+T"),
            self,
            activated=self.new_tab
        )


        QShortcut(
            QKeySequence("Ctrl+W"),
            self,
            activated=lambda:
            self.close_tab(
                self.tabs.currentIndex()
            )
        )


        QShortcut(
            QKeySequence("Ctrl+R"),
            self,
            activated=lambda:
            self.current().reload()
        )


        QShortcut(
            QKeySequence("Ctrl+D"),
            self,
            activated=self.add_bookmark
        )


        QShortcut(
            QKeySequence("Ctrl+H"),
            self,
            activated=self.open_history
        )


        QShortcut(
            QKeySequence("Ctrl+B"),
            self,
            activated=self.open_bookmarks
        )


        QShortcut(
            QKeySequence("Ctrl+J"),
            self,
            activated=self.open_downloads
        )


        QShortcut(
            QKeySequence("Ctrl+,"),
            self,
            activated=self.open_settings
        )



        self.new_tab()



    def current(self):

        return self.tabs.currentWidget()


    def truncate_title(self, title):

        if len(title) > 15:
            return title[:12] + "..."

        return title


    def close_tab(self, index):
        """Close tab at given index"""
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)
        else:
            # Keep at least one tab open
            pass


    def navigate(self):
        """Navigate to URL in address bar"""
        url = self.urlbar.text()
        if url:
            if not url.startswith(("http://", "https://")):
                url = "https://" + url
            self.current().setUrl(QUrl(url))


    def update_url(self, url):
        """Update address bar when page URL changes"""
        self.urlbar.setText(url.toString())


    def home(self):
        """Navigate to home page"""
        self.current().setUrl(QUrl.fromLocalFile(self.newtab.create(
            self.bookmarks.get_all(),
            self.history.get_all()
        )))


    def add_bookmark(self):
        """Add current page to bookmarks"""
        if self.current():
            self.bookmarks.add(
                self.current().title(),
                self.current().url().toString()
            )


    def open_history(self):
        """Open history page"""
        history_page = HistoryPage(self.history)
        self.tabs.addTab(history_page, "History")
        self.tabs.setCurrentWidget(history_page)


    def open_bookmarks(self):
        """Open bookmarks page"""
        bookmarks_page = BookmarksPage(self.bookmarks)
        self.tabs.addTab(bookmarks_page, "Bookmarks")
        self.tabs.setCurrentWidget(bookmarks_page)


    def open_downloads(self):
        """Open downloads page"""
        downloads_page = DownloadsPage(self.downloads)
        self.tabs.addTab(downloads_page, "Downloads")
        self.tabs.setCurrentWidget(downloads_page)


    def open_settings(self):
        """Open settings page"""
        settings_page = SettingsPage(self.settings)
        self.tabs.addTab(settings_page, "Settings")
        self.tabs.setCurrentWidget(settings_page)


    def new_tab(self):

        page = QWebEngineView()


        page.urlChanged.connect(
            self.update_url
        )


        page.titleChanged.connect(
            lambda title, page=page:
            self.tabs.setTabText(
                self.tabs.indexOf(page),
                self.truncate_title(title)
            )
        )


        self.tabs.addTab(
            page,
            "New Tab"
        )


        self.tabs.setCurrentWidget(
            page
        )


        file = self.newtab.create(
            self.bookmarks.get_all(),
            self.history.get_all()
        )


        page.setUrl(
            QUrl.fromLocalFile(file)
        )