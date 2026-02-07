from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton,
                             QFileDialog, QMessageBox, QFrame)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QDragEnterEvent, QDropEvent


class UploadWidget(QWidget):
    upload_successful = pyqtSignal(dict)

    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.selected_file = None
        self.init_ui()
        self.setAcceptDrops(True)

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        container = QFrame()
        container.setMaximumWidth(700)
        container.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 15px;
                padding: 40px;
            }
        """)
        
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(20)
        
        title = QLabel('Upload Chemical Equipment Data')
        title.setFont(QFont('Arial', 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #333;")
        container_layout.addWidget(title)
        
        description = QLabel(
            'Upload a CSV file containing equipment data with columns:\n'
            'Equipment Name, Type, Flowrate, Pressure, Temperature'
        )
        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)
        description.setStyleSheet("color: #666; font-size: 13px;")
        container_layout.addWidget(description)
        
        self.drop_zone = QFrame()
        self.drop_zone.setMinimumHeight(200)
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px dashed #ccc;
                border-radius: 12px;
                background: #fafafa;
            }
        """)
        
        drop_layout = QVBoxLayout(self.drop_zone)
        drop_layout.setAlignment(Qt.AlignCenter)
        
        drop_icon = QLabel('📁')
        drop_icon.setFont(QFont('Arial', 48))
        drop_icon.setAlignment(Qt.AlignCenter)
        drop_layout.addWidget(drop_icon)
        
        drop_text = QLabel('Drag and drop your CSV file here\nor')
        drop_text.setAlignment(Qt.AlignCenter)
        drop_text.setStyleSheet("color: #666; font-size: 14px;")
        drop_layout.addWidget(drop_text)
        
        browse_btn = QPushButton('Browse Files')
        browse_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 30px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5568d3, stop:1 #653a8b);
            }
        """)
        browse_btn.clicked.connect(self.browse_file)
        drop_layout.addWidget(browse_btn, alignment=Qt.AlignCenter)
        
        container_layout.addWidget(self.drop_zone)
        
        self.file_label = QLabel()
        self.file_label.setStyleSheet("""
            background: #e8f5e9;
            color: #2e7d32;
            padding: 12px;
            border-radius: 8px;
            border-left: 4px solid #4caf50;
        """)
        self.file_label.hide()
        container_layout.addWidget(self.file_label)
        
        self.error_label = QLabel()
        self.error_label.setStyleSheet("""
            background: #fee;
            color: #c33;
            padding: 12px;
            border-radius: 8px;
            border-left: 4px solid #c33;
        """)
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        container_layout.addWidget(self.error_label)
        
        self.upload_btn = QPushButton('Upload and Analyze')
        self.upload_btn.setEnabled(False)
        self.upload_btn.setStyleSheet("""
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
            QPushButton:hover:enabled {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5568d3, stop:1 #653a8b);
            }
            QPushButton:disabled {
                background: #ccc;
            }
        """)
        self.upload_btn.clicked.connect(self.upload_file)
        container_layout.addWidget(self.upload_btn)
        
        info = QLabel('💡 Use the provided sample_equipment_data.csv for testing')
        info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet("""
            background: #fff3cd;
            color: #856404;
            padding: 12px;
            border-radius: 8px;
        """)
        container_layout.addWidget(info)
        
        layout.addWidget(container)
        self.setLayout(layout)

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.drop_zone.setStyleSheet("""
                QFrame {
                    border: 3px dashed #667eea;
                    border-radius: 12px;
                    background: #f0f4ff;
                }
            """)

    def dragLeaveEvent(self, event):
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px dashed #ccc;
                border-radius: 12px;
                background: #fafafa;
            }
        """)

    def dropEvent(self, event: QDropEvent):
        self.drop_zone.setStyleSheet("""
            QFrame {
                border: 3px dashed #ccc;
                border-radius: 12px;
                background: #fafafa;
            }
        """)
        
        files = [u.toLocalFile() for u in event.mimeData().urls()]
        if files:
            file_path = files[0]
            if file_path.endswith('.csv'):
                self.set_file(file_path)
            else:
                self.show_error('Please drop a CSV file')

    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Select CSV File', '', 'CSV Files (*.csv)'
        )
        if file_path:
            self.set_file(file_path)

    def set_file(self, file_path):
        self.selected_file = file_path
        self.file_label.setText(f'📄 {file_path.split("/")[-1].split("\\")[-1]}')
        self.file_label.show()
        self.error_label.hide()
        self.upload_btn.setEnabled(True)

    def upload_file(self):
        if not self.selected_file:
            return
        
        self.upload_btn.setEnabled(False)
        self.upload_btn.setText('Uploading...')
        
        try:
            dataset = self.api_client.upload_dataset(self.selected_file)
            self.upload_successful.emit(dataset)
            self.selected_file = None
            self.file_label.hide()
            self.upload_btn.setText('Upload and Analyze')
            QMessageBox.information(self, 'Success', 'Dataset uploaded successfully!')
        except Exception as e:
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_data = e.response.json()
                    error_msg = error_data.get('error', str(e))
                except:
                    pass
            self.show_error(error_msg)
            self.upload_btn.setEnabled(True)
            self.upload_btn.setText('Upload and Analyze')

    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.show()
