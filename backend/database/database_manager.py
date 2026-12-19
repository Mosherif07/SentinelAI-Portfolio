import sqlite3
from datetime import datetime


class DatabaseManager:

    def __init__(self):

        # Create or connect to SQLite database
        self.connection = sqlite3.connect(
            "backend/database/sentinelai.db"
        )

        self.cursor = self.connection.cursor()

        # Create alerts table
        self.create_alerts_table()


    def create_alerts_table(self):

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS alerts (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                alert_type TEXT NOT NULL,

                timestamp TEXT NOT NULL,

                evidence_path TEXT

            )
            """
        )

        self.connection.commit()


    def save_alert(self, alert_type, evidence_path):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.cursor.execute(
            """
            INSERT INTO alerts
            (
                alert_type,
                timestamp,
                evidence_path
            )

            VALUES (?, ?, ?)
            """,
            (
                alert_type,
                timestamp,
                evidence_path
            )
        )

        self.connection.commit()

        print(
            f"Alert saved to database: {alert_type}"
        )


    def close(self):

        self.connection.close()