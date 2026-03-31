import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QMessageBox

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Text to HTML Converter')
        self.resize(500, 150)
        
        layout = QVBoxLayout()
        
        file_layout = QHBoxLayout()
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Alege un fisier text...")
        self.browse_btn = QPushButton("Browse")
        self.browse_btn.clicked.connect(self.browse_file)
        
        file_layout.addWidget(self.path_input)
        file_layout.addWidget(self.browse_btn)
        
        self.upload_btn = QPushButton("Upload")
        self.upload_btn.clicked.connect(self.upload_file)
        
        layout.addLayout(file_layout)
        layout.addWidget(self.upload_btn)
        
        self.setLayout(layout)
        
    def browse_file(self):
        """ Functionalitatea gata facuta de cautare a fisierului pe disc """
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Text File", "", "Text Files (*.txt);;All Files (*)", options=options)
        if file_path:
            self.path_input.setText(file_path)

    def upload_file(self):
        file_path = self.path_input.text()
        
        if not os.path.exists(file_path):
            QMessageBox.warning(self, "Avertisment", "Te rog selecteaza un fisier valid.")
            return

        print(f"Fisier selectat: {file_path}")

        QMessageBox.information(self, "Procesare", "Aici trebuie scrisa logica de conversie HTML si trimitere IPC (Mesaje).")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
