import psycopg2

conn = psycopg2.connect(
    host="ep-bitter-brook-adky0jvt-pooler.c-2.us-east-1.aws.neon.tech",
    port="5432",
    database="Data science",
    user="neondb_owner",
    password="npg_CfIcFp7dV6eb",
    sslmode="require"
)

cur = conn.cursor()
cur.execute("SELECT version();")
print(cur.fetchone())
cur.close()
conn.close()
