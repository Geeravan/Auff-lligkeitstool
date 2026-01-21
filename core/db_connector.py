import pyodbc as odbc
def connect_database():
    Server_Name = 'descus.de'
    DATABASE_NAME = "ComplianceTool"
    DB_USER = "sa"
    DB_PASSWORD = r":?\9E49{'`:D2Y.[~Pm,"
    driver_18 = '/opt/homebrew/lib/libmsodbcsql.18.dylib'
    actual_driver = driver_18

    connection_string = (
        f"DRIVER={{{actual_driver}}};"
        f"SERVER={Server_Name};"
        f"DATABASE={DATABASE_NAME};"
        f"UID={DB_USER};"
        f"PWD={DB_PASSWORD};"
        "TrustServerCertificate=yes;"
    )

    try:
        return odbc.connect(connection_string)
    except Exception as e:
        print(e)

    connect_database()