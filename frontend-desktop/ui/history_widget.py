from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QScrollArea, QFrame, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont


class HistoryWidget(QWidget):
    dataset_selected = pyqtSignal(dict)

    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        
        header = QHBoxLayout()
        
        title = QLabel('Upload History (Last 5 Datasets)')
        title.setFont(QFont('Arial', 18, QFont.Bold))
        title.setStyleSheet("color: #333;")
        header.addWidget(title)
        
        header.addStretch()
        
        refresh_btn = QPushButton('🔄 Refresh')
        refresh_btn.setStyleSheet("""
            QPushButton {
                background: #667eea;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #5568d3;
            }
        """)
        refresh_btn.clicked.connect(self.load_history)
        header.addWidget(refresh_btn)
        
        layout.addLayout(header)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")
        
        self.history_container = QWidget()
        self.history_layout = QVBoxLayout(self.history_container)
        self.history_layout.setSpacing(15)
        self.history_layout.setAlignment(Qt.AlignTop)
        
        scroll.setWidget(self.history_container)
        layout.addWidget(scroll)
        
        self.setLayout(layout)

    def load_history(self):
        try:
            history = self.api_client.get_dataset_history()
            self.display_history(history)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load history: {str(e)}')

    def display_history(self, history):
        while self.history_layout.count():
            child = self.history_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        if not history:
            empty_label = QLabel('No datasets uploaded yet\nUpload your first CSV file to get started!')
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #999; font-size: 16px; padding: 60px;")
            self.history_layout.addWidget(empty_label)
            return
        
        for dataset in history:
            card = self.create_history_card(dataset)
            self.history_layout.addWidget(card)

    def create_history_card(self, dataset):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 12px;
                padding: 20px;
            }
            QFrame:hover {
                background: #f9f9f9;
            }
        """)
        
        layout = QVBoxLayout(card)
        
        header = QHBoxLayout()
        
        title = QLabel(dataset['filename'])
        title.setFont(QFont('Arial', 16, QFont.Bold))
        title.setStyleSheet("color: #333;")
        header.addWidget(title)
        
        header.addStretch()
        
        from datetime import datetime
        date_str = datetime.fromisoformat(dataset['uploaded_at'].replace('Z', '+00:00'))
        date_label = QLabel(date_str.strftime('%Y-%m-%d %H:%M:%S'))
        date_label.setStyleSheet("color: #666;")
        header.addWidget(date_label)
        
        layout.addLayout(header)
        
        stats_layout = QHBoxLayout()
        stats = [
            ('Total Count', str(dataset['total_count'])),
            ('Avg Flowrate', f"{dataset['avg_flowrate']:.2f}"),
            ('Avg Pressure', f"{dataset['avg_pressure']:.2f}"),
            ('Avg Temperature', f"{dataset['avg_temperature']:.2f}")
        ]
        
        for label, value in stats:
            stat_widget = QWidget()
            stat_layout = QVBoxLayout(stat_widget)
            stat_layout.setSpacing(5)
            
            stat_label = QLabel(label)
            stat_label.setStyleSheet("color: #666; font-size: 12px;")
            stat_layout.addWidget(stat_label)
            
            stat_value = QLabel(value)
            stat_value.setFont(QFont('Arial', 18, QFont.Bold))
            stat_value.setStyleSheet("color: #333;")
            stat_layout.addWidget(stat_value)
            
            stats_layout.addWidget(stat_widget)
        
        layout.addLayout(stats_layout)
        
        types_label = QLabel('Equipment Types:')
        types_label.setStyleSheet("color: #666; font-weight: bold; margin-top: 10px;")
        layout.addWidget(types_label)
        
        badges_layout = QHBoxLayout()
        badges_layout.setAlignment(Qt.AlignLeft)
        
        for eq_type, count in dataset['equipment_distribution'].items():
            badge = QLabel(f'{eq_type}: {count}')
            badge.setStyleSheet("""
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                padding: 6px 12px;
                border-radius: 15px;
                font-size: 12px;
                font-weight: bold;
            """)
            badges_layout.addWidget(badge)
        
        layout.addLayout(badges_layout)
        
        actions = QHBoxLayout()
        actions.setSpacing(10)
        
        view_btn = QPushButton('View Details')
        view_btn.setStyleSheet("""
            QPushButton {
                background: #667eea;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #5568d3;
            }
        """)
        view_btn.clicked.connect(lambda: self.view_dataset(dataset))
        actions.addWidget(view_btn)
        
        layout.addLayout(actions)
        
        return card

    def view_dataset(self, dataset):
        try:
            full_dataset = self.api_client.get_dataset(dataset['id'])
            self.dataset_selected.emit(full_dataset)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load dataset: {str(e)}')
