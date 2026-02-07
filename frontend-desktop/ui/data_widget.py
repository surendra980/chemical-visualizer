from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QTableWidget, QTableWidgetItem, QScrollArea,
                             QPushButton, QFileDialog, QMessageBox, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt


class DataWidget(QWidget):
    def __init__(self, api_client):
        super().__init__()
        self.api_client = api_client
        self.dataset = None
        self.init_ui()

    def init_ui(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none;")
        
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setSpacing(20)
        
        self.info_widget = QWidget()
        info_layout = QVBoxLayout(self.info_widget)
        
        self.title_label = QLabel('No dataset loaded')
        self.title_label.setFont(QFont('Arial', 18, QFont.Bold))
        self.title_label.setStyleSheet("color: #333;")
        info_layout.addWidget(self.title_label)
        
        self.date_label = QLabel()
        self.date_label.setStyleSheet("color: #666;")
        info_layout.addWidget(self.date_label)
        
        self.info_widget.hide()
        layout.addWidget(self.info_widget)
        
        self.summary_widget = QWidget()
        summary_layout = QHBoxLayout(self.summary_widget)
        summary_layout.setSpacing(15)
        
        self.summary_cards = []
        for _ in range(4):
            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #667eea, stop:1 #764ba2);
                    border-radius: 12px;
                    padding: 20px;
                }
            """)
            card_layout = QVBoxLayout(card)
            
            title = QLabel()
            title.setStyleSheet("color: white; font-size: 12px;")
            card_layout.addWidget(title)
            
            value = QLabel()
            value.setFont(QFont('Arial', 24, QFont.Bold))
            value.setStyleSheet("color: white;")
            card_layout.addWidget(value)
            
            self.summary_cards.append((card, title, value))
            summary_layout.addWidget(card)
        
        self.summary_widget.hide()
        layout.addWidget(self.summary_widget)
        
        charts_label = QLabel('Data Visualization')
        charts_label.setFont(QFont('Arial', 16, QFont.Bold))
        charts_label.setStyleSheet("color: #333;")
        layout.addWidget(charts_label)
        
        self.charts_widget = QWidget()
        charts_layout = QVBoxLayout(self.charts_widget)
        
        row1 = QHBoxLayout()
        self.fig1 = Figure(figsize=(6, 4))
        self.canvas1 = FigureCanvas(self.fig1)
        row1.addWidget(self.canvas1)
        
        self.fig2 = Figure(figsize=(6, 4))
        self.canvas2 = FigureCanvas(self.fig2)
        row1.addWidget(self.canvas2)
        
        charts_layout.addLayout(row1)
        
        row2 = QHBoxLayout()
        self.fig3 = Figure(figsize=(12, 4))
        self.canvas3 = FigureCanvas(self.fig3)
        row2.addWidget(self.canvas3)
        
        charts_layout.addLayout(row2)
        
        self.charts_widget.hide()
        layout.addWidget(self.charts_widget)
        
        table_header = QHBoxLayout()
        table_label = QLabel('Equipment Data')
        table_label.setFont(QFont('Arial', 16, QFont.Bold))
        table_label.setStyleSheet("color: #333;")
        table_header.addWidget(table_label)
        
        table_header.addStretch()
        
        self.pdf_btn = QPushButton('📄 Download PDF Report')
        self.pdf_btn.setStyleSheet("""
            QPushButton {
                background: #4caf50;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #45a049;
            }
        """)
        self.pdf_btn.clicked.connect(self.download_pdf)
        table_header.addWidget(self.pdf_btn)
        
        layout.addLayout(table_header)
        
        self.table = QTableWidget()
        self.table.setStyleSheet("""
            QTableWidget {
                border: none;
                border-radius: 8px;
                background: white;
            }
            QHeaderView::section {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)
        self.table.hide()
        layout.addWidget(self.table)
        
        self.empty_label = QLabel('No dataset loaded. Please upload a CSV file.')
        self.empty_label.setAlignment(Qt.AlignCenter)
        self.empty_label.setStyleSheet("color: #999; font-size: 16px; padding: 60px;")
        layout.addWidget(self.empty_label)
        
        scroll.setWidget(container)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

    def set_dataset(self, dataset):
        self.dataset = dataset
        self.empty_label.hide()
        self.info_widget.show()
        self.summary_widget.show()
        self.charts_widget.show()
        self.table.show()
        
        self.title_label.setText(dataset['filename'])
        from datetime import datetime
        date_str = datetime.fromisoformat(dataset['uploaded_at'].replace('Z', '+00:00'))
        self.date_label.setText(f"Uploaded: {date_str.strftime('%Y-%m-%d %H:%M:%S')}")
        
        stats = [
            ('Total Equipment', str(dataset['total_count'])),
            ('Avg Flowrate', f"{dataset['avg_flowrate']:.2f}"),
            ('Avg Pressure', f"{dataset['avg_pressure']:.2f}"),
            ('Avg Temperature', f"{dataset['avg_temperature']:.2f}")
        ]
        
        for i, (title, value) in enumerate(stats):
            _, title_label, value_label = self.summary_cards[i]
            title_label.setText(title)
            value_label.setText(value)
        
        self.plot_charts(dataset)
        self.populate_table(dataset['raw_data'])

    def plot_charts(self, dataset):
        dist = dataset['equipment_distribution']
        raw_data = dataset['raw_data']
        
        self.fig1.clear()
        ax1 = self.fig1.add_subplot(111)
        ax1.bar(dist.keys(), dist.values(), color=['#ff6384', '#36a2eb', '#ffce56', '#4bc0c0', '#9966ff'])
        ax1.set_title('Equipment Type Distribution', fontweight='bold')
        ax1.set_xlabel('Equipment Type')
        ax1.set_ylabel('Count')
        ax1.tick_params(axis='x', rotation=45)
        self.fig1.tight_layout()
        self.canvas1.draw()
        
        self.fig2.clear()
        ax2 = self.fig2.add_subplot(111)
        ax2.pie(dist.values(), labels=dist.keys(), autopct='%1.1f%%',
                colors=['#ff6384', '#36a2eb', '#ffce56', '#4bc0c0', '#9966ff'])
        ax2.set_title('Equipment Type Breakdown', fontweight='bold')
        self.fig2.tight_layout()
        self.canvas2.draw()
        
        self.fig3.clear()
        ax3 = self.fig3.add_subplot(111)
        
        indices = list(range(len(raw_data)))
        flowrates = [item['Flowrate'] for item in raw_data]
        pressures = [item['Pressure'] for item in raw_data]
        temps = [item['Temperature'] for item in raw_data]
        
        ax3.plot(indices, flowrates, label='Flowrate', marker='o', linewidth=2)
        ax3.plot(indices, pressures, label='Pressure', marker='s', linewidth=2)
        ax3.plot(indices, temps, label='Temperature', marker='^', linewidth=2)
        
        ax3.set_title('Parameter Trends', fontweight='bold')
        ax3.set_xlabel('Equipment Index')
        ax3.set_ylabel('Value')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        self.fig3.tight_layout()
        self.canvas3.draw()

    def populate_table(self, raw_data):
        self.table.clear()
        self.table.setRowCount(len(raw_data))
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            'Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'
        ])
        
        for i, item in enumerate(raw_data):
            self.table.setItem(i, 0, QTableWidgetItem(item['Equipment Name']))
            self.table.setItem(i, 1, QTableWidgetItem(item['Type']))
            self.table.setItem(i, 2, QTableWidgetItem(f"{item['Flowrate']:.2f}"))
            self.table.setItem(i, 3, QTableWidgetItem(f"{item['Pressure']:.2f}"))
            self.table.setItem(i, 4, QTableWidgetItem(f"{item['Temperature']:.2f}"))
        
        self.table.resizeColumnsToContents()

    def download_pdf(self):
        if not self.dataset:
            return
        
        save_path, _ = QFileDialog.getSaveFileName(
            self, 'Save PDF Report', f"report_{self.dataset['filename'].replace('.csv', '')}.pdf",
            'PDF Files (*.pdf)'
        )
        
        if save_path:
            try:
                self.api_client.download_pdf(self.dataset['id'], save_path)
                QMessageBox.information(self, 'Success', 'PDF report downloaded successfully!')
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Failed to download PDF: {str(e)}')
