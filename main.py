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

    def text_to_html(self, content):
        lines = [line.strip() for line in content.split('\n') if line.strip()]
        if not lines:
            return ""
            
        html_parts = ["<html>\n<head><title>Document Convertit</title></head>\n<body>\n"]
        
        # Prima linie devine Titlu
        html_parts.append(f"  <h1>{lines[0]}</h1>\n")
        
        # Restul liniilor devin paragrafe
        for line in lines[1:]:
            html_parts.append(f"  <p>{line}</p>\n")
            
        html_parts.append("</body>\n</html>")
        
        return "".join(html_parts)

    def upload_file(self):
        file_path = self.path_input.text()
        
        if not os.path.exists(file_path):
            QMessageBox.warning(self, "Avertisment", "Te rog selecteaza un fisier valid.")
            return

        print(f"Fisier selectat: {file_path}")

        try:
            # 1. Citirea fisierului text
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 2. Conversia in HTML
            html_content = self.text_to_html(content)
            print("--- HTML Generat ---")
            print(html_content)
            print("--------------------")

            QMessageBox.information(self, "Pasul 1 Complet", "Fisierul a fost citit si convertit in HTML. Urmeaza trimiterea prin Coada de Mesaje!")

        except Exception as e:
            QMessageBox.critical(self, "Eroare", f"Eroare la citire/conversie: {str(e)}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
