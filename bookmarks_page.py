from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem
)

from PyQt6.QtCore import pyqtSignal


class BookmarksPage(QWidget):

    open_url = pyqtSignal(str)


    def __init__(self, bookmarks):

        super().__init__()


        self.bookmarks = bookmarks


        layout = QVBoxLayout()


        self.search = QLineEdit()

        self.search.setPlaceholderText(
            "Search bookmarks..."
        )

        self.search.textChanged.connect(
            self.refresh
        )


        layout.addWidget(
            self.search
        )


        self.list = QListWidget()

        self.list.itemDoubleClicked.connect(
            self.open_item
        )


        layout.addWidget(
            self.list
        )


        self.remove_button = QPushButton(
            "Remove Selected Bookmark"
        )

        self.remove_button.clicked.connect(
            self.remove
        )


        layout.addWidget(
            self.remove_button
        )


        self.setLayout(
            layout
        )


        self.refresh()



    def refresh(self):

        self.list.clear()


        text = self.search.text().lower()


        for item in self.bookmarks.get_all():

            if (
                text in item["title"].lower()
                or text in item["url"].lower()
                or not text
            ):

                widget = QListWidgetItem(
                    f"⭐ {item['title']}\n{item['url']}"
                )


                widget.setData(
                    1000,
                    item["url"]
                )


                self.list.addItem(
                    widget
                )



    def open_item(
        self,
        item
    ):

        url = item.data(
            1000
        )


        if url:

            self.open_url.emit(
                url
            )



    def remove(self):

        item = self.list.currentItem()


        if item:

            url = item.data(
                1000
            )


            self.bookmarks.remove(
                url
            )


            self.refresh()