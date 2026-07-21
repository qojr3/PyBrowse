from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem
)

from PyQt6.QtCore import pyqtSignal


class HistoryPage(QWidget):

    open_url = pyqtSignal(str)


    def __init__(self, history):

        super().__init__()


        self.history = history


        layout = QVBoxLayout()


        self.search = QLineEdit()

        self.search.setPlaceholderText(
            "Search history..."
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


        self.clear_button = QPushButton(
            "Clear History"
        )

        self.clear_button.clicked.connect(
            self.clear
        )


        layout.addWidget(
            self.clear_button
        )


        self.setLayout(
            layout
        )


        self.refresh()



    def refresh(self):

        self.list.clear()


        text = self.search.text()


        if text:

            items = self.history.search(
                text
            )

        else:

            items = self.history.get_all()



        for item in reversed(items):

            widget = QListWidgetItem(

                f"{item['title']}\n{item['url']}\n{item['time']}"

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



    def clear(self):

        self.history.clear()

        self.refresh()