from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QStackedWidget, QPushButton, QLabel, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from .login_widget import LoginWidget
from .dashboard_widget import DashboardWidget
from services.api_client import APIClient


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.api_client = APIClient()
        self.user = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Chemical Equipment Visualizer')
        self.setGeometry(100, 100, 1400, 900)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        self.stacked_widget = QStackedWidget()
        self.layout.addWidget(self.stacked_widget)
        
        self.login_widget = LoginWidget(self.api_client)
        self.login_widget.login_successful.connect(self.on_login_success)
        
        self.dashboard_widget = DashboardWidget(self.api_client)
        self.dashboard_widget.logout_requested.connect(self.on_logout)
        
        self.stacked_widget.addWidget(self.login_widget)
        self.stacked_widget.addWidget(self.dashboard_widget)
        
        self.stacked_widget.setCurrentWidget(self.login_widget)

    def on_login_success(self, user_data):
        self.user = user_data
        self.dashboard_widget.set_user(user_data)
        self.stacked_widget.setCurrentWidget(self.dashboard_widget)

    def on_logout(self):
        self.user = None
        self.api_client.username = None
        self.api_client.password = None
        self.stacked_widget.setCurrentWidget(self.login_widget)
