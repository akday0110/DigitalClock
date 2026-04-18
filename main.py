import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
#v1

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel("00:00:00", self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(500,300, 300, 100)

        BoxLayout = QVBoxLayout()
        BoxLayout.addWidget(self.time_label)
        self.setLayout(BoxLayout)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 100px;"
                                      "font-family: Arial;"
                                      "color: hsl(125, 98%, 50%);")
        self.setStyleSheet("background-color: black")

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

def main():
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()