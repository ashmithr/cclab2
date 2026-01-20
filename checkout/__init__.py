from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None  

    events = db.execute("SELECT fee FROM events").fetchall()

    # Uncomment this line initially for the crash screenshot task
    # 1 / 0

    # Optimized: directly sum fees instead of incrementing one by one
    total = sum(e[0] for e in events)

    return total
