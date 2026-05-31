import os
import pyodbc

class MSSQLMCP:

    def __init__(self):
        self.conn = pyodbc.connect(
            f"""
            DRIVER={{ODBC Driver 18 for SQL Server}};
            SERVER={os.getenv('DB_HOST')},{os.getenv('DB_PORT')};
            DATABASE={os.getenv('DB_NAME')};
            UID={os.getenv('DB_USER')};
            PWD={os.getenv('DB_PASSWORD')};
            TrustServerCertificate=yes;
            """
        )

    def execute(self, sql: str):

        cursor = self.conn.cursor()

        cursor.execute(sql)

        columns = [c[0] for c in cursor.description]

        rows = cursor.fetchall()

        result = []

        for row in rows:
            result.append(
                dict(zip(columns, row))
            )

        return result

    def get_schema(self):

        sql = """
        SELECT
            TABLE_NAME,
            COLUMN_NAME
        FROM INFORMATION_SCHEMA.COLUMNS
        ORDER BY TABLE_NAME
        """

        cursor = self.conn.cursor()
        cursor.execute(sql)

        schema = {}

        for table, column in cursor.fetchall():

            if table not in schema:
                schema[table] = []

            schema[table].append(column)

        return schema