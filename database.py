import sqlite3
import os
from typing import List, Tuple, Optional

class Database:
    def __init__(self, db_path: str = None):
        """Initialize the database"""
        if db_path is None:
            #basically it creates the data folder if it doesn't exist and then creates the database file in the data folder
            base_dir = os.path.dirname(os.path.abspath(__file__))  
            data_dir = os.path.join(base_dir, "data")
            os.makedirs(data_dir, exist_ok=True)
            db_path = os.path.join(data_dir, "invoices.db")
        self.db_path = db_path
        self._ensure_db()

    def _connect(self):
        """Connect to the database"""
        return sqlite3.connect(self.db_path)

    def _ensure_db(self):
        """Ensure the database is created"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT NOT NULL,
            registration_no TEXT NOT NULL,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            job_card_number TEXT,
            mobile_number TEXT,
            model TEXT,
            address TEXT
        );
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            registration_no TEXT NOT NULL,
            customer TEXT NOT NULL,
            entry_date TEXT NOT NULL,
            job_card_number TEXT,
            service_product TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            staff TEXT NOT NULL
        );
        """)
        conn.commit()
        conn.close()

    def add(self, customer: str, registration_no: str, date: str, amount: float, 
            job_card_number: Optional[str], mobile_number: Optional[str], 
            model: Optional[str], address: Optional[str]):
        """Add a new record to the invoices table"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO invoices (customer, registration_no, date, amount, job_card_number, mobile_number, model, address)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (customer, registration_no, date, amount, job_card_number, mobile_number, model, address))
        conn.commit()
        conn.close()

    def update(self, record_id: int, customer: str, registration_no: str, date: str, amount: float, 
               job_card_number: Optional[str], mobile_number: Optional[str], 
               model: Optional[str], address: Optional[str]):
        """Update a record in the invoices table"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            UPDATE invoices
            SET customer=?, registration_no=?, date=?, amount=?, job_card_number=?, mobile_number=?, model=?, address=?
            WHERE id=?
        """, (customer, registration_no, date, amount, job_card_number, mobile_number, model, address, record_id))
        conn.commit()
        conn.close()

    def delete(self, record_id: int):
        """Delete a record from the invoices table"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM invoices WHERE id=?", (record_id,))
        conn.commit()
        conn.close()

    def all(self) -> List[Tuple]:
        """Return all records from the invoices table"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT id, customer, registration_no, date, amount, job_card_number, mobile_number, model, address
            FROM invoices
            ORDER BY date DESC
        """)
        rows = cur.fetchall()
        conn.close()
        return rows

    def search(self, q: str) -> List[Tuple]:
        """Search for records in the invoices table"""
        q_like = f"%{q}%"
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT id, customer, registration_no, date, amount, job_card_number, mobile_number, model, address
            FROM invoices
            WHERE customer LIKE ? OR registration_no LIKE ? OR job_card_number LIKE ? 
                  OR mobile_number LIKE ? OR model LIKE ? OR address LIKE ?
            ORDER BY date DESC
        """, (q_like, q_like, q_like, q_like, q_like, q_like))
        rows = cur.fetchall()
        conn.close()
        return rows

    def get_services_by_registration(self, registration_no: str, entry_date: str = None):
        """Get all services for a specific registration and optionally by entry date"""
        conn = self._connect()
        cur = conn.cursor()
        if entry_date:
            cur.execute("""
                SELECT * FROM services
                WHERE registration_no = ? AND entry_date = ?
                ORDER BY id
            """, (registration_no, entry_date))
        else:
            cur.execute("""
                SELECT * FROM services
                WHERE registration_no = ?
                ORDER BY id
            """, (registration_no,))
        rows = cur.fetchall()
        conn.close()
        return rows

    def delete_service(self, service_id: int):
        """Delete a specific service"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("DELETE FROM services WHERE id = ?", (service_id,))
        conn.commit()
        conn.close()

    def add_service(self, registration_no: str, customer: str, entry_date: str, job_card_number: str, 
                    service_product: str, quantity: int, price: float, staff: str):
        """Add a service/product entry for a registration"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO services (registration_no, customer, entry_date, job_card_number, service_product, quantity, price, staff) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (registration_no, customer, entry_date, job_card_number, service_product, quantity, price, staff))
        conn.commit()
        conn.close()

    def update_service(self, service_id: int, service_product: str, quantity: int, price: float, staff: str):
        """Update a specific service"""
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("""
            UPDATE services 
            SET service_product=?, quantity=?, price=?, staff=? 
            WHERE id=?
        """, (service_product, quantity, price, staff, service_id))
        conn.commit()
        conn.close()

    def get_by_date_range(self, start_date: Optional[str], end_date: Optional[str]) -> List[Tuple]:
        """Fetch invoice data between two dates, including new columns"""
        conn = self._connect()
        cur = conn.cursor()

        if start_date and end_date:
            cur.execute("""
                SELECT id, customer, registration_no, date, amount, job_card_number, mobile_number, model, address
                FROM invoices
                WHERE date BETWEEN ? AND ?
                ORDER BY date DESC
            """, (start_date, end_date))
        else:
            cur.execute("""
                SELECT id, customer, registration_no, date, amount, job_card_number, mobile_number, model, address
                FROM invoices
                ORDER BY date DESC
            """)

        rows = cur.fetchall()
        conn.close()
        return rows
