from Core.DBConnection import get_db
from psycopg2.extras import execute_values



def insertorupdate(records):
    conn=get_db()
    cur=conn.cursor()
    execute_values(cur, """
            INSERT INTO jira_tickets (ticketid,title,description,status,embedding)
            VALUES %s
            ON CONFLICT (ticketid) DO UPDATE SET
                title=EXCLUDED.title,
                description=EXCLUDED.description,
                status=EXCLUDED.status,
                embedding=EXCLUDED.embedding;
        """, records)
    conn.commit()
    cur.close()
    
def get_data(vector_str):
    conn=get_db()
    cur=conn.cursor()
    cur.execute(f"""
            SELECT ticketid,title,description,status
            FROM jira_tickets
            ORDER BY embedding <-> '{vector_str}'::vector
            LIMIT 5;
        """)
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results