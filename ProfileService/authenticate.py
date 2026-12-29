import pyodbc
from config import conn_str



def authenticate(body):
    email = body.get("email")
    password = body.get("password")
    if not email or not password:
        return {"ERROR": "Email and Password Required"}, 400

    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT EMAIL, PASS_WORD FROM CW1.Users WHERE EMAIL =? AND PASS_WORD =?',(email,password))
    tested_value = cursor.fetchall()

    cursor.close()
    DBconnection.close()

    if not tested_value:
        return {"ERROR": "Email and / or password are not valid"}, 401
    return {"message": "Authentication Successfull"}, 200


