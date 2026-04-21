import pyodbc
from datetime import datetime
from config import DB_CONFIG

def get_connection():
    conn_str = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={DB_CONFIG['server']};"
        f"DATABASE={DB_CONFIG['database']};"
        f"UID={DB_CONFIG['username']};"
        f"PWD={DB_CONFIG['password']};"
    )
    print ("before")
    return pyodbc.connect(conn_str)

def init_table():
    conn = get_connection()
    print("init successfully")
    cursor = conn.cursor()
    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM sysobjects 
            WHERE name='sensor_data' AND xtype='U'
        )
        CREATE TABLE sensor_data (
            id          INT IDENTITY PRIMARY KEY,
            device_id   VARCHAR(50),
            temperature FLOAT,
            humidity    FLOAT,
            recorded_at DATETIME DEFAULT GETDATE()
        )
    """)
    conn.commit()
    conn.close()
    print("資料表確認完成")

def insert_sensor_data(data: dict):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO sensor_data (device_id, temperature, humidity)
            VALUES (?, ?, ?)
        """, data["device_id"], data["temperature"], data["humidity"])
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"寫入資料庫失敗: {e}")