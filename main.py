import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QMessageBox

try:
    import sysv_ipc
except ImportError:
    print("Warning: sysv_ipc module not found. IPC functionality will be mocked or disabled on Windows without WSL.")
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
        self.path_input.setPlaceholderText("Select a text file (e.g., input.txt)")
        self.browse_btn = QPushButton("Browse")
        self.browse_btn.clicked.connect(self.browse_file)
        
        file_layout.addWidget(self.path_input)
        file_layout.addWidget(self.browse_btn)
        
        self.upload_btn = QPushButton("Upload & Send to C")
        self.upload_btn.clicked.connect(self.upload_file)
        
        layout.addLayout(file_layout)
        layout.addWidget(self.upload_btn)
        
        self.setLayout(layout)
        
        if sysv_ipc is not None:
            try:
                # We use key = 1234 as in the C application (ftok fallback)
                self.msg_queue = sysv_ipc.MessageQueue(1234, sysv_ipc.IPC_CREAT)
            except Exception as e:
                print("MessageQueue initialization failed.", e)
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
        
        # Determine title (the first line) and paragraphs (the rest)
        if len(lines) > 0:
            html_parts.append(f"<h1>{lines[0]}</h1>")
            for line in lines[1:]:
                html_parts.append(f"<p>{line}</p>")
                
        html_parts.append("</body>")
        html_parts.append("</html>")
        
        return "\n".join(html_parts)

    def upload_file(self):
        file_path = self.path_input.text()
        if not os.path.exists(file_path):
            QMessageBox.critical(self, "Error", "Selected file does not exist.")
            return
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            html_content = self.text_to_html(content)
            
            # Send message via Message Queue
            # msg type = 1
            if self.msg_queue:
                self.msg_queue.send(html_content.encode('utf-8'), type=1)
                QMessageBox.information(self, "Success", "File processed and sent to the C application via Message Queue!")
            else:
                QMessageBox.warning(self, "Warning", "Message Queue not available. HTML generated:\n" + html_content[:200] + "...")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to process file: {str(e)}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())
