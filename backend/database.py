import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).parent.parent / "vehicle_import.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT NOT NULL,
            model TEXT NOT NULL,
            year INTEGER NOT NULL,
            origin_country TEXT,
            purchase_price REAL NOT NULL,
            import_cost REAL NOT NULL,
            market_average REAL NOT NULL,
            potential_margin REAL NOT NULL,
            margin_percentage REAL NOT NULL,
            opportunity_score INTEGER NOT NULL,
            classification TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(vehicle, result):
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO analyses (
            brand,
            model,
            year,
            origin_country,
            purchase_price,
            import_cost,
            market_average,
            potential_margin,
            margin_percentage,
            opportunity_score,
            classification
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        vehicle.brand,
        vehicle.model,
        vehicle.year,
        vehicle.origin_country,
        vehicle.purchase_price,
        result["import"]["total_cost"],
        result["market"]["average_price"],
        result["opportunity"]["potential_margin"],
        result["opportunity"]["margin_percentage"],
        result["opportunity"]["score"],
        result["opportunity"]["classification"]
    ))

    connection.commit()

    analysis_id = cursor.lastrowid

    connection.close()

    return analysis_id


def get_analyses():
    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM analyses
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]


def clear_analyses():
    connection = get_connection()

    connection.execute("DELETE FROM analyses")

    connection.commit()
    connection.close()