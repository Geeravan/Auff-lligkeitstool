import pypyodbc as odbc


def connect_database():
    DRIVER_NAME = 'SQL Server'
    Server_Name = 'Howard'
    DATABASE_NAME = "inactiveaccount"

    connection_string = f"""
        DRIVER={{{DRIVER_NAME}}};
        SERVER={Server_Name};
        DATABASE={DATABASE_NAME};
        Trusted_connection= yes;
    """

    return odbc.connect(connection_string)

