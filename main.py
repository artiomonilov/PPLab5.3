import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QMessageBox

try:
    import sysv_ipc
except ImportError:
    print("Warning: sysv_ipc este necesar pentru System V Message Queues. Folosește WSL/Linux.")
    sysv_ipc = None

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.msg_queue = None
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Text to HTML Converter')
        self.resize(500, 150)
        
        layout = QVBoxLayout()
        
        file_layout = QHBoxLayout()
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Selectează un fișier text (ex: input.txt)")
        self.browse_btn = QPushButton("Browse")
        self.browse_btn.clicked.connect(self.browse_file)
        
        file_layout.addWidget(self.path_input)
        file_layout.addWidget(self.browse_btn)
        
        self.upload_btn = QPushButton("Upload & Send to C via Queue")
        self.upload_btn.clicked.connect(self.upload_file)
        
        layout.addLayout(file_layout)
        layout.addWidget(self.upload_btn)
        
        self.setLayout(layout)
        
        if sysv_ipc is not None:
            try:
                # Folosim key = 1234, cum e definit în aplicația C
                self.msg_queue = sysv_ipc.MessageQueue(1234, sysv_ipc.IPC_CREAT)
            except Exception as e:
                print("Eroare la crearea cozii de mesaje:", e)
                self.msg_queue = None
        
    def browse_file(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Text File", "", "Text Files (*.txt);;All Files (*)", options=options)
        if file_path:
            self.path_input.setText(file_path)
            
    def text_to_html(self, content):
        lines = [line.strip() for line in content.split('\n') if line.strip()]
        if not lines:
            return ""
            
        html_parts = []
        html_parts.append("<html>")
        html_parts.append("<head><title>Converted Output</title></head>")
        html_parts.append("<body>")
        
        # Titlul este considerat prima linie
        if len(lines) > 0:
            html_parts.append(f"<h1>{lines[0]}</h1>")
            # Paragrafele sunt considerate restul liniilor
            for line in lines[1:]:
                html_parts.append(f"<p>{line}</p>")
                
        html_parts.append("</body>")
        html_parts.append("</html>")
        
        return "\n".join(html_parts)

    def upload_file(self):
        file_path = self.path_input.text()
        if not os.path.exists(file_path):
            QMessageBox.critical(self, "Error", "Fișierul selectat nu există.")
            return
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            html_content = self.text_to_html(content)
            
            # Trimiterea mesajului via Coadă de Mesaje (System V Message Queue)
            if self.msg_queue:
                self.msg_queue.send(html_content.encode('utf-8'), type=1)
                QMessageBox.information(self, "Success", "Fișier parsat și trimis aplicației C prin UNIX Message Queue!")
            else:
                QMessageBox.warning(self, "Warning", "Coada de mesaje nu există. Instalează pachetul 'sysv_ipc' și rulează din Ubuntu/WSL.\n\nHTML:\n" + html_content[:150] + "...")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Eroare: {str(e)}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
