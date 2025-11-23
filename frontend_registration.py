
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QDateEdit,
    QDoubleSpinBox, QPushButton, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QTextEdit, QGridLayout, QInputDialog,
    QDialog, QDialogButtonBox, QFormLayout
)
from PyQt5.QtCore import QDate

class AddRegistrationDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Registration")
        self.setModal(True)
        self.resize(400, 300)
        
        layout = QFormLayout()
        
        # Customer input
        self.customer_input = QLineEdit()
        self.customer_input.setPlaceholderText("Enter customer name")
        layout.addRow("Customer:", self.customer_input)
        
        # Registration number input
        self.registration_input = QLineEdit()
        self.registration_input.setPlaceholderText("Enter registration number")
        layout.addRow("Registration No:", self.registration_input)
        
        # Date input with calendar
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        layout.addRow("Entry Date:", self.date_input)
        
        # Job card number input
        self.job_card_input = QLineEdit()
        self.job_card_input.setPlaceholderText("Enter job card number")
        layout.addRow("Job Card Number:", self.job_card_input)
        
        # Amount input
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setMaximum(999999.99)
        self.amount_input.setDecimals(2)
        self.amount_input.setValue(0.0)
        layout.addRow("Total Amount:", self.amount_input)

         # Mobile number input
        self.mobile_input = QLineEdit()
        self.mobile_input.setPlaceholderText("Enter Mobile number")
        layout.addRow("Mobile No:", self.mobile_input)

         # Model input
        self.model_input = QLineEdit()
        self.model_input.setPlaceholderText("Enter Model")
        layout.addRow("Model:", self.model_input)

         # Address input
        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Enter Address")
        layout.addRow("Address:", self.address_input)
        
        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
        
        self.setLayout(layout)

        def get_data(self):
            return {
                'customer': self.customer_input.text().strip(),
                'registration_no': self.registration_input.text().strip(),
                'date': self.date_input.date().toString("yyyy-MM-dd"),
                'job_card_number': self.job_card_input.text().strip(),
                'amount': self.amount_input.value(),
                'mobile_no': self.mobile_input.text().strip(),
                'model': self.model_input.text().strip(),
                'address': self.address_input.text().strip()
            }