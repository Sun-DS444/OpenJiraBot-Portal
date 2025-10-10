import psycopg2

DB_HOST = "ep-bitter-brook-adky0jvt-pooler.c-2.us-east-1.aws.neon.tech"
DB_PORT = "5432"
DB_NAME = "Data science"
DB_USER = "neondb_owner"
DB_PASSWORD = "npg_CfIcFp7dV6eb"
# Dependency for FastAPI to get a DB session
def get_db():
    return psycopg2.connect(
        host=DB_HOST, port=DB_PORT, database=DB_NAME,
        user=DB_USER, password=DB_PASSWORD, sslmode="require"
    )
