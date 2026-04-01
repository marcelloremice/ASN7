import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QRadioButton, QGroupBox, QVBoxLayout,
    QHBoxLayout, QMessageBox, QFrame
)
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtCore import Qt

INCH_TO_METER = 0.0254


class ConverterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Converter App")
        self.resize(880, 540)
        self._build_ui()
        self._connect_events()
        self._reset_form()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(22)

        # Title
        title = QLabel("Converter App")
        title.setFont(QFont("Arial", 28, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #2b1a3c;")
        main_layout.addWidget(title)

        # Top row
        top_layout = QHBoxLayout()
        top_layout.setSpacing(28)

        # Image panel
        self.imgFrame = QFrame()
        self.imgFrame.setFixedSize(310, 215)
        img_layout = QVBoxLayout(self.imgFrame)
        img_layout.setContentsMargins(5, 5, 5, 5)

        self.imgLabel = QLabel()
        self.imgLabel.setAlignment(Qt.AlignCenter)

        pix = QPixmap(r"C:\Users\Swift King\OneDrive\Desktop\Assignment 7\house.png")
        if not pix.isNull():
            self.imgLabel.setPixmap(
                pix.scaled(300, 206, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )

        img_layout.addWidget(self.imgLabel)
        top_layout.addWidget(self.imgFrame)

        # Right side form
        right_layout = QVBoxLayout()
        right_layout.setSpacing(20)

        # Prompt
        self.lblPrompt = QLabel("Enter a value and\nchoose conversion")
        self.lblPrompt.setFont(QFont("Arial", 16, QFont.Bold))
        self.lblPrompt.setAlignment(Qt.AlignLeft)
        self.lblPrompt.setStyleSheet("color: Black;")
        right_layout.addWidget(self.lblPrompt)

        # Input box
        self.txtInput = QLineEdit()
        self.txtInput.setFixedSize(158, 28)
        self.txtInput.setAlignment(Qt.AlignCenter)
        self.txtInput.setFont(QFont("Arial", 13))
        self.txtInput.setStyleSheet("""
            QLineEdit {
                background: purple;
                color: white;
                border: 1px solid white;
                border-radius: 8px;
                padding: 3px;
            }
        """)
        right_layout.addWidget(self.txtInput, alignment=Qt.AlignRight)

        # Conversion group box
        self.grp = QGroupBox("Convert Measurement")
        self.grp.setFont(QFont("Arial", 14 ))
        self.grp.setStyleSheet("""
            QGroupBox {
                color: white;
                background: dark purple;
                border: 2px solid white;
                border-radius: 20px;
                margin-top: 2px;
                padding-top: 22px;
                padding-bottom: 15px;
                padding-left: 22px;
                padding-right: 22px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 16px;
                top: 6px;
                padding: 0 8px;
            }
        """)

        radio_layout = QVBoxLayout()
        radio_layout.setSpacing(8)

        self.rbInToM = QRadioButton("Inches to Meters")
        self.rbMToIn = QRadioButton("Meters to Inches")
        self.rbInToM.setChecked(True)

        for rb in (self.rbInToM, self.rbMToIn):
            rb.setFont(QFont("Arial", 13))
            rb.setStyleSheet("""
        QRadioButton {
            color: white;
            background-color: transparent;
        }

        /* Outer circle */
        QRadioButton::indicator {
            width: 14px;
            height: 14px;
            border: 2px solid white;
            border-radius: 7px;
            background-color: transparent;
        }

        /* When selected (filled circle) */
        QRadioButton::indicator:checked {
            background-color: black;
            border: 2px solid lime green;
        }
    """)

        radio_layout.addWidget(self.rbInToM)
        radio_layout.addWidget(self.rbMToIn)
        self.grp.setLayout(radio_layout)
        right_layout.addWidget(self.grp)

        # RESULT BOX - UNDERNEATH CONVERT MEASUREMENT BOX
        self.lblResult = QLabel("100.000 inches = 2.540 meters.")
        self.lblResult.setFont(QFont("Arial", 16, QFont.Bold))
        self.lblResult.setAlignment(Qt.AlignCenter)
        self.lblResult.setFont(QFont("Arial", 16, QFont.Bold))
        self.lblResult.setStyleSheet("""
            QLabel {
                color: black;
                min-height: 58px;
                padding: 12px;
                margin-top: 8px;
            }
        """)
        right_layout.addWidget(self.lblResult)

        right_layout.addStretch(1)
        top_layout.addLayout(right_layout)

        main_layout.addLayout(top_layout)

        main_layout.addStretch(1)

        # Bottom buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(45)

        self.btnConvert = QPushButton("Convert")
        self.btnClear = QPushButton("Clear")
        self.btnExit = QPushButton("Exit")

        btn_style = """
            QPushButton {
                background: white;
                color: #1a1a1a;
                border: 1px solid #c8c8c8;
                border-radius: 4px;
                min-width: 130px;
                height: 36px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #f5f5f5;
            }
        """

        for btn in (self.btnConvert, self.btnClear, self.btnExit):
            btn.setStyleSheet(btn_style)
            btn_layout.addWidget(btn)

        main_layout.addLayout(btn_layout)

        self.setStyleSheet("background: #d9ccf6;")

    def _connect_events(self):
        self.btnConvert.clicked.connect(self.on_convert)
        self.btnClear.clicked.connect(self.on_clear)
        self.btnExit.clicked.connect(QApplication.instance().quit)

    def _reset_form(self):
        self.txtInput.clear()
        self.lblResult.setText("")
        self.rbInToM.setChecked(True)
        self.txtInput.setFocus()

    def _error(self, message: str):
        QMessageBox.critical(self, "Error", message)

    def on_clear(self):
        self._reset_form()

    def on_convert(self):
        text = self.txtInput.text().strip()

        if not text:
            self._error("Please enter a value.")
            return

        try:
            value = float(text)
        except ValueError:
            self._error("Value entered is not numeric.")
            return

        if value <= 0:
            self._error("Value must be positive.")
            return

        if self.rbInToM.isChecked():
            meters = value * INCH_TO_METER
            self.lblResult.setText(f"{value:.3f} inches = {meters:.3f} meters.")
        else:
            inches = value / INCH_TO_METER
            self.lblResult.setText(f"{value:.3f} meters = {inches:.3f} inches.")


def main():
    app = QApplication(sys.argv)
    w = ConverterWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
