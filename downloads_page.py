from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QListWidget,
    QListWidgetItem,
    QPushButton
)


class DownloadsPage(QWidget):

    def __init__(self, downloads):

        super().__init__()


        self.downloads = downloads


        layout = QVBoxLayout()


        self.list = QListWidget()


        layout.addWidget(
            self.list
        )


        self.remove_button = QPushButton(
            "Remove Selected Download"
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


        for index, item in enumerate(
            self.downloads.get_all()
        ):

            widget = QListWidgetItem(

                f"""
⬇️ {item['filename']}

Status: {item['status']}
Progress: {item['progress']}%

{item['path']}
"""

            )


            widget.setData(
                1000,
                index
            )


            self.list.addItem(
                widget
            )



    def remove(self):

        item = self.list.currentItem()


        if item:

            index = item.data(
                1000
            )


            self.downloads.remove(
                index
            )


            self.refresh()