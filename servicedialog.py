from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QDateEdit,
    QDoubleSpinBox, QPushButton, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QTextEdit, QGridLayout, QInputDialog,
    QDialog, QDialogButtonBox, QFormLayout
)


class AddServiceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Service")
        self.setModal(True)
        self.resize(400, 300)

        layout = QFormLayout()

        # Service/Product name
        self.service_input = QLineEdit()
        self.service_input.setPlaceholderText("Enter service/product name")
        layout.addRow("Service/Product:", self.service_input)

        # Quantity
        self.quantity_input = QDoubleSpinBox()
        self.quantity_input.setMaximum(9999)
        self.quantity_input.setDecimals(0)
        self.quantity_input.setValue(1)
        layout.addRow("Quantity:", self.quantity_input)

        # Price
        self.price_input = QDoubleSpinBox()
        self.price_input.setMaximum(999999.99)
        self.price_input.setDecimals(2)
        layout.addRow("Price:", self.price_input)

        # Staff
        self.staff_input = QLineEdit()
        self.staff_input.setPlaceholderText("Enter staff name (optional)")
        layout.addRow("Staff:", self.staff_input)

        # Buttons
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)

        self.setLayout(layout)

    def get_data(self):
        return {
            'service_product': self.service_input.text().strip(),
            'quantity': self.quantity_input.value(),
            'price': self.price_input.value(),
            'staff': self.staff_input.text().strip()
        }