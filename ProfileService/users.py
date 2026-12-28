import pyodbc
from config import conn_str

#read all for users
def read_all():
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Users')
    users = cursor.fetchall()
    if not users:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "No users found"}, 404

    cursor.close()
    DBconnection.close()
    return [list(user) for user in users], 200



#read one for users
def read_one(userID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Users WHERE USER_ID = ?',(userID,))
    user = cursor.fetchall()

    if not user:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "No user found"}, 404
    cursor.close()
    DBconnection.close()
    return list(user[0]), 200





#create for users
def create(body):
    user_name = body.get("USER_NAME")
    first_name = body.get("FIRST_NAME")
    last_name = body.get("LAST_NAME")
    pass_word = body.get("PASS_WORD")
    about_me = body.get("ABOUT_ME")
    user_location = body.get("USER_LOCATION")
    unit_preference = body.get("UNIT_PREFERENCE")
    email = body.get("EMAIL")

    if not pass_word or not user_name:
        return {"ERROR": "Username and Password are required"}, 400

    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('INSERT INTO CW1.Users (USER_NAME, FIRST_NAME, LAST_NAME, PASS_WORD, ABOUT_ME,USER_LOCATION, UNIT_PREFERENCE, EMAIL) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',(user_name, first_name, last_name, pass_word,about_me, user_location, unit_preference, email))
    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User created"}, 201

#update for users
def update(userID, body):
    user_name = body.get("USER_NAME")
    first_name = body.get("FIRST_NAME")
    last_name = body.get("LAST_NAME")
    pass_word = body.get("PASS_WORD")
    about_me = body.get("ABOUT_ME")
    user_location = body.get("USER_LOCATION")
    unit_preference = body.get("UNIT_PREFERENCE")
    email = body.get("EMAIL")

    if not pass_word or not user_name:
        return {"ERROR": "Username and Password are required"}, 400
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('UPDATE CW1.Users SET USER_NAME = ?, FIRST_NAME = ?, LAST_NAME = ?, PASS_WORD = ?, ABOUT_ME = ?, USER_LOCATION = ?, UNIT_PREFERENCE = ?, EMAIL = ? WHERE USER_ID = ?',(user_name, first_name, last_name, pass_word, about_me, user_location, unit_preference, email, userID))
    exists = cursor.fetchall()
    if not exists:   
        DBconnection.commit()
        cursor.close()
        return {"ERROR": "User not found"}, 404
        

    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User updated"}, 200

#delete for users
def delete_one(userID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('DELETE FROM CW1.Users WHERE USER_ID = ?',(userID,))

    exists = cursor.fetchall()
    if not exists:   
        DBconnection.commit()
        cursor.close()
        return {"ERROR": "User not found"}, 404

    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User deleted"}, 200
