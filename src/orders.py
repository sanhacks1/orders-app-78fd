def order(db, order_id):
    return db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()


def search(db, name):
    return db.execute(f"SELECT * FROM orders WHERE customer = '{name}'").fetchall()
