from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox
from random import randint
from data import fish_data
class FishingGame(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    def initUI(self):
        self.setWindowTitle("Fishing Game")
        self.setGeometry(300, 200, 400, 300)
        layout = QVBoxLayout()
        self.label_title = QLabel("================== FISHING GAME ==================")
        layout.addWidget(self.label_title)
        self.label_result = QLabel("let's gooo fishing!")
        layout.addWidget(self.label_result)
        self.btn_fish = QPushButton("Trow Bait")
        self.btn_fish.clicked.connect(self.catchFish)
        layout.addWidget(self.btn_fish)
        self.btn_stop = QPushButton("Stop Fishing")
        self.btn_stop.clicked.connect(self.closeGame)
        layout.addWidget(self.btn_stop)
        self.setLayout(layout)
    def catchFish(self):
        fish_number = randint(1, 100)
        caught = False
        for fish_name, info in fish_data.items():
            if fish_number in info["numbers"]:
                rarity = info["rarity"]
                self.label_result.setText(f"{rarity}\nYou got: {fish_name}!")
                self.showPopup(f"{rarity}\nYou got {fish_name}!")
                caught = True
                break
        if not caught:
            self.label_result.setText("No fish caught!")
            self.showPopup("No fish caught!")
    def showPopup(self, message):
        msg = QMessageBox()
        msg.setWindowTitle("Fish Result")
        msg.setText(message)
        msg.exec_()
    def closeGame(self):
        reply = QMessageBox.question(
            self, "Confirmation", "Are you sure you want to quit?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.close()
if __name__ == "__main__":
    app = QApplication([])  
    window = FishingGame()
    window.show()
    app.exec_()