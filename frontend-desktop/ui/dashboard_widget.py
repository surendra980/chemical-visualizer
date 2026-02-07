from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QTabWidget, QMessageBox, QFileDialog)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
from .upload_widget import UploadWidget
from .data_widget import DataWidget
from .history_widget import HistoryWidget


class DashboardWidget(QWidget):
    logout_requested = pyqtSignal()

    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.user = None
        self.current_dataset = None
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        header = QWidget()
        header.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #667eea, stop:1 #764ba2);
        """)
        header.setFixedHeight(80)
        
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(30, 0, 30, 0)
        
        title = QLabel('Chemical Equipment Visualizer')
        title.setFont(QFont('Arial', 20, QFont.Bold))
        title.setStyleSheet("color: white;")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        self.user_label = QLabel()
        self.user_label.setStyleSheet("color: white; font-size: 14px;")
        header_layout.addWidget(self.user_label)
        
        logout_btn = QPushButton('Logout')
        logout_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.2);
                color: white;
                border: 2px solid white;
                border-radius: 8px;
                padding: 8px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: white;
                color: #667eea;
            }
        """)
        logout_btn.clicked.connect(self.logout_requested.emit)
        header_layout.addWidget(logout_btn)
        
        layout.addWidget(header)
        
        content = QWidget()
        content.setStyleSheet("background: #f5f7fa;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(30, 30, 30, 30)
        
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background: white;
                border-radius: 12px;
            }
            QTabBar::tab {
                background: #e0e0e0;
                color: #666;
                padding: 12px 30px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: white;
                color: #667eea;
            }
        """)
        
        self.upload_widget = UploadWidget(self.api_client)
        self.upload_widget.upload_successful.connect(self.on_upload_success)
        
        self.data_widget = DataWidget(self.api_client)
        
        self.history_widget = HistoryWidget(self.api_client)
        self.history_widget.dataset_selected.connect(self.on_dataset_selected)
        
        self.tabs.addTab(self.upload_widget, '📤 Upload')
        self.tabs.addTab(self.data_widget, '📊 Data & Charts')
        self.tabs.addTab(self.history_widget, '📜 History')
        
        content_layout.addWidget(self.tabs)
        
        layout.addWidget(content)
        self.setLayout(layout)

    def set_user(self, user_data):
        self.user = user_data
        self.user_label.setText(f"Welcome, {user_data['username']}")
        self.history_widget.load_history()

    def on_upload_success(self, dataset):
        self.current_dataset = dataset
        self.data_widget.set_dataset(dataset)
        self.history_widget.load_history()
        self.tabs.setCurrentIndex(1)

    def on_dataset_selected(self, dataset):
        self.current_dataset = dataset
        self.data_widget.set_dataset(dataset)
        self.tabs.setCurrentIndex(1)
