from Core.DBConnection import get_db

class dbCreation:

    def __init__(self):
        self.conn=get_db()

    def TableCreation(self):
        cur = self.conn.cursor()
        cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS jira_tickets (
                ticketid TEXT PRIMARY KEY,
                title TEXT,
                description TEXT,
                embedding VECTOR(384),
                status TEXT
            );
        """)
        self.conn.commit()
        self.conn.close()