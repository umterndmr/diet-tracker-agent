import sqlite3
from datetime import datetime

DB_NAME = "diet_data.db"


def init_db():
    """Veritabanını ve tabloları (yoksa) oluşturur."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Öğünler tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            meal_name TEXT NOT NULL,
            calories INTEGER,
            protein REAL
        )
    """)

    # Kilo kayıtları tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            weight_kg REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# --- AJANIN ÇAĞIRACAĞI ARAÇLAR (TOOLS) ---

def log_meal(meal_name: str, calories: int, protein: float = 0.0) -> str:
    """Kullanıcının yediği bir öğünü veritabanına kaydeder.

    Args:
        meal_name: Yenilen yemeğin adı veya kısa açıklaması (örn. '2 haşlanmış yumurta').
        calories: Tahmini toplam kalori değeri (tam sayı).
        protein: Tahmini protein miktarı (gram cinsinden).
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute(
        "INSERT INTO meals (date, meal_name, calories, protein) VALUES (?, ?, ?, ?)",
        (today, meal_name, calories, protein),
    )
    conn.commit()
    conn.close()
    return f"Kaydedildi: {meal_name} ({calories} kcal, {protein}g protein) - {today}"


def log_weight(weight_kg: float) -> str:
    """Kullanıcının güncel kilosunu veritabanına kaydeder.

    Args:
        weight_kg: Kilogram cinsinden kilo (örn. 84.5).
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    today = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute(
        "INSERT INTO weights (date, weight_kg) VALUES (?, ?)",
        (today, weight_kg),
    )
    conn.commit()
    conn.close()
    return f"Kilo kaydedildi: {weight_kg} kg - {today}"


def get_summary(days: int = 7) -> str:
    """Son N gündeki öğün ve kilo kayıtlarını veritabanından getirir.

    Args:
        days: Kaç günlük özet istendiği (varsayılan 7).
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT date, meal_name, calories, protein FROM meals "
        "WHERE date >= datetime('now', ?) ORDER BY date DESC",
        (f"-{days} days",),
    )
    meals = cursor.fetchall()

    cursor.execute(
        "SELECT date, weight_kg FROM weights "
        "WHERE date >= datetime('now', ?) ORDER BY date DESC",
        (f"-{days} days",),
    )
    weights = cursor.fetchall()
    conn.close()

    result = f"--- Son {days} Günlük Özet ---\n"
    result += "\nÖğünler:\n"
    if meals:
        for d, name, cal, prot in meals:
            result += f"- [{d}] {name}: {cal} kcal, {prot}g protein\n"
    else:
        result += "Henüz öğün kaydı yok.\n"

    result += "\nKilo Kayıtları:\n"
    if weights:
        for d, w in weights:
            result += f"- [{d}] {w} kg\n"
    else:
        result += "Henüz kilo kaydı yok.\n"

    return result
