import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QMessageBox

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Text to HTML Converter - SETUP')
        self.resize(500, 150)
        
        layout = QVBoxLayout()
        
        # UI pentru selectarea fișierului
        file_layout = QHBoxLayout()
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Alege un fișier text...")
        self.browse_btn = QPushButton("Browse")
        self.browse_btn.clicked.connect(self.browse_file)
        
        file_layout.addWidget(self.path_input)
        file_layout.addWidget(self.browse_btn)
        
        self.upload_btn = QPushButton("Upload & Converteste (De implementat)")
        self.upload_btn.clicked.connect(self.upload_file)
        
        layout.addLayout(file_layout)
        layout.addWidget(self.upload_btn)
        
        self.setLayout(layout)
        
    def browse_file(self):
        """ Funcționalitatea gata făcută de căutare a fișierului pe disc """
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Text File", "", "Text Files (*.txt);;All Files (*)", options=options)
        if file_path:
            self.path_input.setText(file_path)

    def upload_file(self):
        file_path = self.path_input.text()
        
        if not os.path.exists(file_path):
            QMessageBox.warning(self, "Avertisment", "Te rog selectează un fișier valid.")
            return

        print(f"Fișier selectat: {file_path}")
        # TODO: Citește conținutul fișierului text
        # TODO: Convertește conținutul în format HTML (Titlu și Paragrafe)
        # TODO: Inițializează coada de mesaje și transmite conținutul HTML aplicației C

        QMessageBox.information(self, "Procesare", "Aici trebuie scrisă logica de conversie HTML și trimitere IPC (Mesaje).")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
