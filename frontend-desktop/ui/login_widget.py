from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QMessageBox, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont


class LoginWidget(QWidget):
    login_successful = pyqtSignal(dict)

    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.is_register_mode = False
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        container = QFrame()
        container.setMaximumWidth(450)
        container.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 15px;
            }
        """)
        
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(20)
        container_layout.setContentsMargins(40, 40, 40, 40)
        
        title = QLabel('Chemical Equipment Visualizer')
        title.setFont(QFont('Arial', 24, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #667eea;")
        container_layout.addWidget(title)
        
        subtitle = QLabel('Analyze and visualize chemical equipment parameters')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #666; font-size: 13px;")
        container_layout.addWidget(subtitle)
        
        container_layout.addSpacing(20)
        
        self.form_title = QLabel('Sign In')
        self.form_title.setFont(QFont('Arial', 18, QFont.Bold))
        self.form_title.setAlignment(Qt.AlignCenter)
        container_layout.addWidget(self.form_title)
        
        self.error_label = QLabel()
        self.error_label.setStyleSheet("""
            background: #fee;
            color: #c33;
            padding: 10px;
            border-radius: 5px;
            border-left: 4px solid #c33;
        """)
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        container_layout.addWidget(self.error_label)
        
        username_label = QLabel('Username')
        username_label.setStyleSheet("color: #555; font-weight: 500;")
        container_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Enter username')
        self.username_input.setStyleSheet("""
            QLineEdit {
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #667eea;
            }
        """)
        container_layout.addWidget(self.username_input)
        
        self.email_label = QLabel('Email')
        self.email_label.setStyleSheet("color: #555; font-weight: 500;")
        self.email_label.hide()
        container_layout.addWidget(self.email_label)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText('Enter email (optional)')
        self.email_input.setStyleSheet(self.username_input.styleSheet())
        self.email_input.hide()
        container_layout.addWidget(self.email_input)
        
        password_label = QLabel('Password')
        password_label.setStyleSheet("color: #555; font-weight: 500;")
        container_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText('Enter password')
        self.password_input.setStyleSheet(self.username_input.styleSheet())
        container_layout.addWidget(self.password_input)
        
        self.submit_btn = QPushButton('Login')
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 14px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5568d3, stop:1 #653a8b);
            }
        """)
        self.submit_btn.clicked.connect(self.handle_submit)
        container_layout.addWidget(self.submit_btn)
        
        toggle_layout = QHBoxLayout()
        toggle_layout.setAlignment(Qt.AlignCenter)
        
        self.toggle_label = QLabel("Don't have an account?")
        self.toggle_label.setStyleSheet("color: #666;")
        toggle_layout.addWidget(self.toggle_label)
        
        self.toggle_btn = QPushButton('Register')
        self.toggle_btn.setStyleSheet("""
            QPushButton {
                background: none;
                border: none;
                color: #667eea;
                font-weight: bold;
                text-decoration: underline;
            }
        """)
        self.toggle_btn.clicked.connect(self.toggle_mode)
        toggle_layout.addWidget(self.toggle_btn)
        
        container_layout.addLayout(toggle_layout)
        
        layout.addWidget(container)
        self.setLayout(layout)
        
        self.setStyleSheet("background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #667eea, stop:1 #764ba2);")

    def toggle_mode(self):
        self.is_register_mode = not self.is_register_mode
        self.error_label.hide()
        
        if self.is_register_mode:
            self.form_title.setText('Create Account')
            self.submit_btn.setText('Register')
            self.toggle_label.setText('Already have an account?')
            self.toggle_btn.setText('Sign In')
            self.email_label.show()
            self.email_input.show()
        else:
            self.form_title.setText('Sign In')
            self.submit_btn.setText('Login')
            self.toggle_label.setText("Don't have an account?")
            self.toggle_btn.setText('Register')
            self.email_label.hide()
            self.email_input.hide()

    def handle_submit(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.show_error('Username and password are required')
            return
        
        try:
            if self.is_register_mode:
                email = self.email_input.text().strip()
                self.api_client.register(username, password, email)
                user_data = self.api_client.login(username, password)
            else:
                user_data = self.api_client.login(username, password)
            
            self.login_successful.emit(user_data['user'])
        except Exception as e:
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_data = e.response.json()
                    error_msg = error_data.get('error', str(e))
                except:
                    pass
            self.show_error(error_msg)

    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.show()
