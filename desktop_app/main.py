import sys
import requests

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QListWidget,
    QLabel,
    QMessageBox,
    QListWidgetItem,
    QFrame
)

from PyQt6.QtGui import (
    QColor,
    QFont
)

from PyQt6.QtCore import (
    Qt,
    QTimer
)


class QuantumEDR(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Quantum EDR - Security Operations Center")
        self.setGeometry(100, 50, 1200, 700)

        self.init_ui()

        self.timer = QTimer()
        self.timer.timeout.connect(self.load_alerts)
        self.timer.start(5000)

        self.load_alerts()

    def init_ui(self):

        self.setStyleSheet("""

            QWidget {
                background-color: #121212;
                color: white;
                font-family: Arial;
                font-size: 14px;
            }

            QLabel {
                color: white;
            }

            QListWidget {
                background-color: #1e1e1e;
                border: 1px solid #333;
                padding: 10px;
                font-size: 14px;
            }

            QPushButton {
                background-color: #2d2d2d;
                border: 1px solid #444;
                padding: 10px;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #3d3d3d;
            }

        """)

        main_layout = QVBoxLayout()

        # ===== HEADER =====

        header = QLabel("Quantum EDR - SOC Dashboard")
        header.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(header)

        # ===== STATUS =====

        self.status = QLabel("🟢 Monitoring Active")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("color: lightgreen;")

        main_layout.addWidget(self.status)

        # ===== STATS =====

        stats_layout = QHBoxLayout()

        self.total_logs_label = self.create_stat_card("Total Logs", "0")
        self.malicious_label = self.create_stat_card("Malicious", "0")
        self.suspicious_label = self.create_stat_card("Suspicious", "0")
        self.normal_label = self.create_stat_card("Normal", "0")

        stats_layout.addWidget(self.total_logs_label)
        stats_layout.addWidget(self.malicious_label)
        stats_layout.addWidget(self.suspicious_label)
        stats_layout.addWidget(self.normal_label)

        main_layout.addLayout(stats_layout)

        # ===== ALERT LIST =====

        self.alert_list = QListWidget()

        main_layout.addWidget(self.alert_list)

        # ===== BUTTONS =====

        button_layout = QHBoxLayout()

        refresh_btn = QPushButton("Refresh Alerts")
        refresh_btn.clicked.connect(self.load_alerts)

        kill_btn = QPushButton("Kill Process")
        kill_btn.clicked.connect(self.kill_process)

        block_btn = QPushButton("Block IP")
        block_btn.clicked.connect(self.block_ip)

        quarantine_btn = QPushButton("Quarantine File")
        quarantine_btn.clicked.connect(self.quarantine_file)

        button_layout.addWidget(refresh_btn)
        button_layout.addWidget(kill_btn)
        button_layout.addWidget(block_btn)
        button_layout.addWidget(quarantine_btn)

        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

    def create_stat_card(self, title, value):

        frame = QFrame()

        frame.setStyleSheet("""
            QFrame {
                background-color: #1e1e1e;
                border: 1px solid #333;
                border-radius: 10px;
                padding: 10px;
            }
        """)

        layout = QVBoxLayout()

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setFont(QFont("Arial", 20, QFont.Weight.Bold))

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        frame.setLayout(layout)

        frame.value_label = value_label

        return frame

    def load_alerts(self):

        try:

            response = requests.get("http://127.0.0.1:5000/alerts")

            data = response.json()

            self.alert_list.clear()

            malicious_count = 0
            suspicious_count = 0
            normal_count = 0

            for item in data:

                source = item.get("_source", {})

                process = source.get("process", "unknown")
                network = source.get("network", 0)
                file_access = source.get("file", 0)
                registry = source.get("registry", 0)

                score = network + file_access + registry

                if score >= 2:

                    severity = "MALICIOUS"
                    color = QColor("#ff4d4d")

                    malicious_count += 1

                elif score == 1:

                    severity = "SUSPICIOUS"
                    color = QColor("#ffaa00")

                    suspicious_count += 1

                else:

                    severity = "NORMAL"
                    color = QColor("#66ff66")

                    normal_count += 1

                text = (
                    f"[{severity}]  "
                    f"Process={process}  |  "
                    f"Network={network}  |  "
                    f"File={file_access}  |  "
                    f"Registry={registry}"
                )

                list_item = QListWidgetItem(text)

                list_item.setForeground(color)

                self.alert_list.addItem(list_item)

            # ===== UPDATE STATS =====

            self.total_logs_label.value_label.setText(str(len(data)))
            self.malicious_label.value_label.setText(str(malicious_count))
            self.suspicious_label.value_label.setText(str(suspicious_count))
            self.normal_label.value_label.setText(str(normal_count))

        except Exception as e:

            QMessageBox.critical(
                self,
                "Connection Error",
                str(e)
            )

    def get_selected_alert(self):

        item = self.alert_list.currentItem()

        if not item:

            QMessageBox.warning(
                self,
                "No Selection",
                "Please select an alert."
            )

            return None

        return item.text()

    def kill_process(self):

        alert = self.get_selected_alert()

        if alert:

            QMessageBox.information(
                self,
                "Response Action",
                f"Simulated Kill Process:\n\n{alert}"
            )

    def block_ip(self):

        alert = self.get_selected_alert()

        if alert:

            QMessageBox.information(
                self,
                "Response Action",
                f"Simulated Block IP:\n\n{alert}"
            )

    def quarantine_file(self):

        alert = self.get_selected_alert()

        if alert:

            QMessageBox.information(
                self,
                "Response Action",
                f"Simulated Quarantine File:\n\n{alert}"
            )


app = QApplication(sys.argv)

window = QuantumEDR()
window.show()

sys.exit(app.exec())