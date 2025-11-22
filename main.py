# main.py
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QDateEdit,
    QDoubleSpinBox, QPushButton, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QTextEdit, QGridLayout, QInputDialog,
    QDialog, QDialogButtonBox, QFormLayout
)
from PyQt5.QtCore import QDate
from database import Database
from datetime import datetime

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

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

class MainWindow(QMainWindow):
    def __init__(self):
        """Constructor for the MainWindow class"""
        super().__init__()
        self.setWindowTitle("Panja Trading")
        self.db = Database("data/invoices.db")
        self.selected_id = None
        self.selected_service_id = None
        self._build_ui()
        self.load_table()
    
    def _build_ui(self):
        """Build the UI for the MainWindow"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Create labels and date selectors
        self.start_label = QLabel("Start Date:")
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDate(QDate.currentDate())

        self.end_label = QLabel("End Date:")
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDate(QDate.currentDate())

        # Create buttons
        self.filter_button = QPushButton("Filter")
        self.clear_filter_button = QPushButton("Clear Filter")

        # Connect actions
        self.filter_button.clicked.connect(self.filter_by_date)
        self.clear_filter_button.clicked.connect(self.clear_date_filter)

        # Add to layout
        date_layout = QHBoxLayout()
        date_layout.addWidget(self.start_label)
        date_layout.addWidget(self.start_date)
        date_layout.addWidget(self.end_label)
        date_layout.addWidget(self.end_date)
        date_layout.addWidget(self.filter_button)
        date_layout.addWidget(self.clear_filter_button)

        # Add this date_layout above your main table in your existing layout
        layout.addLayout(date_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Registration")
        self.details_btn = QPushButton("Details")
        self.add_service_btn = QPushButton("Add Service")
        self.delete_btn = QPushButton("Delete")

        self.add_btn.clicked.connect(self.add_registration_dialog)
        self.details_btn.clicked.connect(self.show_details)
        self.add_service_btn.clicked.connect(self.add_service_dialog)
        self.delete_btn.clicked.connect(self.delete_record)

        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.details_btn)
        btn_layout.addWidget(self.add_service_btn)
        btn_layout.addWidget(self.delete_btn)

        layout.addLayout(btn_layout)

        # Search
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by customer, registration no or job card number...")
        self.search_input.textChanged.connect(self.on_search)
        search_layout.addWidget(QLabel("Search:"))
        search_layout.addWidget(self.search_input)

        layout.addLayout(search_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels(["ID", "Customer", "Registration No", "Entry Date", "Total Amount", "Job Card Number", "Mobile Number", "Model", "Address"])
        self.table.setColumnHidden(0, True)  # hide id column
        self.table.cellClicked.connect(self.on_table_select)
        self.table.cellChanged.connect(self.on_main_table_edit)
        layout.addWidget(self.table)

        # Services table
        self.services_table = QTableWidget()
        self.services_table.setColumnCount(4)
        self.services_table.setHorizontalHeaderLabels(["Service/Product", "Quantity", "Price", "Staff"])
        self.services_table.setMaximumHeight(200)  # Limit height
        self.services_table.cellChanged.connect(self.on_services_table_edit)
        self.services_table.cellClicked.connect(self.on_services_table_select)
        layout.addWidget(self.services_table)

        # Initially hide the services table
        self.services_table.setVisible(False)

        widget.setLayout(layout)
        self.setCentralWidget(widget)
        self.resize(800, 600)

    def load_table(self, rows=None):
        """Load the table with the data from the database"""
        if rows is None:
            rows = self.db.all()
        self.table.setRowCount(0)

        self.table.blockSignals(True)
        self.table.setRowCount(0)
        for row in rows:
            r = self.table.rowCount()
            self.table.insertRow(r)
            for c, val in enumerate(row):
                item = QTableWidgetItem(str(val) if val is not None else "")
                # Align amount column to right maybe, or adjust formatting
                if c == 4:
                    # amount formatting
                    try:
                        item = QTableWidgetItem(f"{float(val):.2f}")
                    except:
                        item = QTableWidgetItem(str(val))
                self.table.setItem(r, c, item)
        self.table.blockSignals(False)

    def add_registration_dialog(self):
        """Open dialog to add new registration"""
        dialog = AddRegistrationDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            
            # Validate required fields
            if not data['customer'] or not data['registration_no']:
                QMessageBox.warning(self, "Validation", "Customer and Registration Number are required")
                return
            
            # Add to database
            self.db.add(data['customer'], data['registration_no'], data['date'], 
                       data['amount'], data['job_card_number'], data["mobile_no"], data['model'], data['address'])
            self.load_table()
            QMessageBox.information(self, "Success", "Registration added successfully!")

    def delete_record(self):
        """Delete selected record from either main table or services table"""
        if self.selected_service_id is not None:
            # Delete service
            confirm = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to delete this service?")
            if confirm == QMessageBox.StandardButton.Yes:
                self.db.delete_service(self.selected_service_id)
                registration_no = self.get_selected_registration_no()
                self.load_services_table(registration_no)
                self.selected_service_id = None
        elif self.selected_id is not None:
            # Delete main registration
            confirm = QMessageBox.question(self, "Confirm Delete", "Are you sure you want to delete this registration and all its services?")
            if confirm == QMessageBox.StandardButton.Yes:
                self.db.delete(self.selected_id)
                self.load_table()
                self.services_table.setVisible(False)
                self.selected_id = None
        else:
            QMessageBox.information(self, "Info", "Select a row to delete")

    def get_selected_registration_no(self):
        """Get registration number from selected main table row"""
        if self.selected_id is None:
            return None
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                return self.table.item(row, 2).text()  # Column 2 = Registration No
        return None

    def get_selected_customer(self):
        """Get customer from selected main table row"""
        if self.selected_id is None:
            return None
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                return self.table.item(row, 1).text()  # Column 1 = Customer
        return None

    def get_selected_date(self):
        """Get date from selected main table row"""
        if self.selected_id is None:
            return None
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                return self.table.item(row, 3).text()  # Column 3 = Date
        return None

    def get_selected_job_card(self):
        """Get job card number from selected main table row"""
        if self.selected_id is None:
            return None
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                return self.table.item(row, 5).text()  # Column 5 = Job Card Number
        return None

    def get_mobile_no(self, value): ###TODO Move the other function to one function
        """Get mobile number from selected main table row"""
        if self.selected_id is None:
            return None
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                return self.table.item(row, value).text()  # Column 6 = Mobile number
        return None

    def on_table_select(self, row, column):
        try:
            item = self.table.item(row, 0)  # ID
            if item is None:
                return
            record_id = int(item.text())
            self.selected_id = record_id
            self.selected_service_id = None  # Clear service selection
        except Exception as e:
            print("Selection error:", e)

    def on_search(self, text):
        text = text.strip()
        if text == "":
            rows = self.db.all()
        else:
            rows = self.db.search(text)
        self.load_table(rows)

    def show_details(self):
        if self.selected_id is None:
            QMessageBox.information(self, "Info", "Select a row to view details")
            return
        
        # Get registration_no from selected row
        registration_no = self.get_selected_registration_no()
        
        if not registration_no:
            QMessageBox.warning(self, "Error", "No registration number found")
            return
        
        # Load services for this registration
        self.load_services_table(registration_no)
        
        # Show the services table
        self.services_table.setVisible(True)

    def load_services_table(self, registration_no):
        """Load services for a specific registration"""
        # Get entry date from selected row to ensure we get services for the correct date
        entry_date = self.get_selected_date()
        services = self.db.get_services_by_registration(registration_no, entry_date)
        self.services_table.blockSignals(True)
        self.services_table.setRowCount(0)
        
        for service in services:
            r = self.services_table.rowCount()
            self.services_table.insertRow(r)
            
            # Service/Product, Quantity, Price, Staff
            item0 = QTableWidgetItem(str(service[5]))  # service_product
            item0.service_id = service[0]  # Store service ID
            self.services_table.setItem(r, 0, item0)
            
            self.services_table.setItem(r, 1, QTableWidgetItem(str(service[6])))  # quantity
            self.services_table.setItem(r, 2, QTableWidgetItem(f"{service[7]:.2f}"))  # price
            self.services_table.setItem(r, 3, QTableWidgetItem(str(service[8])))  # staff
        self.services_table.blockSignals(False)
      
    def on_services_table_select(self, row, column):
        """Handle service table selection"""
        try:
            item = self.services_table.item(row, 0)
            if item is None:
                return
            service_id = getattr(item, 'service_id', None)
            if service_id:
                self.selected_service_id = service_id
                self.selected_id = None  # Clear main table selection
        except Exception as e:
            print("Service selection error:", e)

    def add_service_dialog(self):
        """Open dialog to add new service"""
        if self.selected_id is None:
            QMessageBox.information(self, "Info", "Select a registration first")
            return

        registration_no = self.get_selected_registration_no()
        if not registration_no:
            QMessageBox.warning(self, "Error", "No registration number found")
            return

        customer = self.get_selected_customer()
        entry_date = self.get_selected_date()
        job_card_number = self.get_selected_job_card()

        dialog = AddServiceDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()

            # Validate
            if not data['service_product']:
                QMessageBox.warning(self, "Validation", "Service/Product name is required")
                return

            # Add to DB
            self.db.add_service(
                registration_no, customer, entry_date, job_card_number,
                data['service_product'], data['quantity'], data['price'], data['staff']
            )

            # Refresh services table if visible
            if self.services_table.isVisible():
                self.load_services_table(registration_no)

            # Update totals
            self.update_main_table_amount()

            QMessageBox.information(self, "Success", "Service added successfully!")


    def on_main_table_edit(self, row, column):
        """Handle direct editing of main table"""
        if self.selected_id is None:
            return
        
        try:
            # Get the updated values with error handling
            customer = self.table.item(row, 1).text() if self.table.item(row, 1) else ""
            registration_no = self.table.item(row, 2).text() if self.table.item(row, 2) else ""
            date = self.table.item(row, 3).text() if self.table.item(row, 3) else ""
            amount_text = self.table.item(row, 4).text() if self.table.item(row, 4) else "0.0"
            job_card_number = self.table.item(row, 5).text() if self.table.item(row, 5) else ""
            mobile_no = self.table.item(row, 6).text() if self.table.item(row, 6) else ""
            model = self.table.item(row, 7).text() if self.table.item(row, 6) else ""
            address = self.table.item(row, 8).text() if self.table.item(row, 6) else ""
            
            amount = float(amount_text)
            
            # Update database
            self.db.update(self.selected_id, customer, registration_no, date, amount, job_card_number, mobile_no, model, address)
            
            # No form fields to update - data is in the table
        except (ValueError, AttributeError) as e:
            print(f"Error updating main table: {e}")
            return

    def on_services_table_edit(self, row, column):
        """Handle direct editing of services table"""
        if not self.services_table.isVisible():
            return
        
        # Get service ID from the row
        service_id = getattr(self.services_table.item(row, 0), 'service_id', None)
        if not service_id:
            return
        
        # Get updated values with error handling
        try:
            service_product = self.services_table.item(row, 0).text() if self.services_table.item(row, 0) else ""
            quantity_text = self.services_table.item(row, 1).text() if self.services_table.item(row, 1) else "1"
            price_text = self.services_table.item(row, 2).text() if self.services_table.item(row, 2) else "0.0"
            staff = self.services_table.item(row, 3).text() if self.services_table.item(row, 3) else ""
            
            quantity = int(quantity_text)
            price = float(price_text)
            
            # Update database
            self.db.update_service(service_id, service_product, quantity, price, staff)
            
            # Update main table amount
            self.update_main_table_amount()
        except (ValueError, AttributeError) as e:
            print(f"Error updating service: {e}")
            return

    def update_main_table_amount(self):
        """Update the main table amount based on services total"""
        if self.selected_id is None:
            return
        
        registration_no = self.get_selected_registration_no()
        if not registration_no:
            return
        
        # Calculate total from services for the specific entry date
        entry_date = self.get_selected_date()
        services = self.db.get_services_by_registration(registration_no, entry_date)
        total_amount = sum(service[6] * service[7] for service in services)  # quantity * price
        
        # Update main table amount
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).text() == str(self.selected_id):
                self.table.setItem(row, 4, QTableWidgetItem(f"{total_amount:.2f}"))
                break
        
        # Update database
        customer = self.get_selected_customer()
        date = self.get_selected_date()
        job_card_number = self.get_selected_job_card()
        mobile_number = self.get_mobile_no(6)
        model = self.get_mobile_no(7)
        address = self.get_mobile_no(8)
        self.db.update(self.selected_id, customer, registration_no, date, total_amount, job_card_number, mobile_number, model, address)

    def filter_by_date(self):
        start = self.start_date.date().toString("yyyy-MM-dd")
        end = self.end_date.date().toString("yyyy-MM-dd")
        data = self.db.get_by_date_range(start, end)
        self.load_table(data)

    def clear_date_filter(self):
        # Reset to show all data
        self.start_date.setDate(QDate.currentDate())
        self.end_date.setDate(QDate.currentDate())
        data = self.db.get_by_date_range(None, None)
        self.load_table(data)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
