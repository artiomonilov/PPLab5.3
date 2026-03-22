import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QMessageBox

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Text to HTML Converter')
        self.resize(400, 100)
        
        layout = QVBoxLayout()
        
        file_layout = QHBoxLayout()
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Select a text file...")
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
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Text File", "", "Text Files (*.txt);;All Files (*)", options=options)
        if file_path:
            self.path_input.setText(file_path)
            
    def text_to_html(self, content):
        lines = content.strip().split('\n')
        if not lines:
            return ""
            
        html = "<html>\n<head>\n<title>Converted document</title>\n</head>\n<body>\n"
        
        # Assume first non-empty line is the title
        title_added = False
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if not title_added:
                html += f"<h1>{line}</h1>\n"
                title_added = True
            else:
                html += f"<p>{line}</p>\n"
                
        html += "</body>\n</html>"
        return html

    def upload_file(self):
        file_path = self.path_input.text()
        if not os.path.exists(file_path):
            QMessageBox.critical(self, "Error", "File does not exist")
            return
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            html_content = self.text_to_html(content)
            # To be implemented: sending via Message Queue
            print(f"Generated HTML:\n{html_content}")
            QMessageBox.information(self, "Success", "File converted successfully. (Message Queue not yet implemented)")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
