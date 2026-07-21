from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QCheckBox,
    QComboBox
)


class SettingsPage(QWidget):

    def __init__(self, settings):

        super().__init__()


        self.settings = settings


        layout = QVBoxLayout()



        layout.addWidget(
            QLabel("Homepage")
        )


        self.homepage = QLineEdit()

        self.homepage.setText(
            self.settings.get(
                "homepage"
            )
        )


        layout.addWidget(
            self.homepage
        )



        layout.addWidget(
            QLabel("Search Engine")
        )


        self.search = QLineEdit()

        self.search.setText(
            self.settings.get(
                "search_engine"
            )
        )


        layout.addWidget(
            self.search
        )



        self.history = QCheckBox(
            "Save browsing history"
        )

        self.history.setChecked(
            self.settings.get(
                "save_history"
            )
        )


        layout.addWidget(
            self.history
        )



        self.extensions = QCheckBox(
            "Enable extensions"
        )

        self.extensions.setChecked(
            self.settings.get(
                "enable_extensions"
            )
        )


        layout.addWidget(
            self.extensions
        )



        layout.addWidget(
            QLabel("Theme")
        )


        self.theme = QComboBox()


        self.theme.addItems(
            [
                "light",
                "dark"
            ]
        )


        self.theme.setCurrentText(
            self.settings.get(
                "theme"
            )
        )


        layout.addWidget(
            self.theme
        )



        save = QPushButton(
            "Save Settings"
        )


        save.clicked.connect(
            self.save
        )


        layout.addWidget(
            save
        )


        self.setLayout(
            layout
        )



    def save(self):

        self.settings.set(
            "homepage",
            self.homepage.text()
        )


        self.settings.set(
            "search_engine",
            self.search.text()
        )


        self.settings.set(
            "save_history",
            self.history.isChecked()
        )


        self.settings.set(
            "enable_extensions",
            self.extensions.isChecked()
        )


        self.settings.set(
            "theme",
            self.theme.currentText()
        )