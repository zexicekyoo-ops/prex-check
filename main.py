import os
import sys
import time
from datetime import datetime
from PyQt5 import QtWidgets, QtCore

class FileScannerApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('FiveM Folder Scanner')
        self.setGeometry(100, 100, 600, 400)

        self.layout = QtWidgets.QVBoxLayout()

        self.scanButton = QtWidgets.QPushButton('Scan for .exe and .dll files')
        self.scanButton.clicked.connect(self.scanFolders)
        self.layout.addWidget(self.scanButton)

        self.resultText = QtWidgets.QTextEdit()
        self.resultText.setReadOnly(True)
        self.layout.addWidget(self.resultText)

        self.setLayout(self.layout)

    def scanFolders(self):
        directory = QtWidgets.QFileDialog.getExistingDirectory(self, 'Select Folder')
        if directory:
            result = self.scanFiles(directory)
            self.resultText.setPlainText(result)

    def scanFiles(self, directory):
        result = ''
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith('.exe') or file.endswith('.dll'):
                    file_path = os.path.join(root, file)
                    last_access_time = time.ctime(os.path.getatime(file_path))
                    result += f'Filename: {file}\nFull Path: {file_path}\nLast Access Time: {last_access_time}\n\n'
        return result

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    scanner = FileScannerApp()
    scanner.show()
    sys.exit(app.exec_())