import pyodbc
from config import conn_str

#read all for user activities
def read_all():
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.User_activities')
    activities = cursor.fetchall()

    if not activities:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "No user activities found"}, 404

    cursor.close()
    DBconnection.close()
    return [list(activity) for activity in activities], 200


#read one for user activities
def read_one(activityID, userID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.User_activities WHERE ACTIVITY_ID = ? AND USER_ID = ?', (activityID, userID))
    activity = cursor.fetchall()

    if not activity:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "User or Activity not found"}, 404

    cursor.close()
    DBconnection.close()
    return list(activity[0]), 200


#create for user activities
def create(body):
    activity_id = body.get("ACTIVITY_ID")
    user_id = body.get("USER_ID")
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('INSERT INTO CW1.User_activities (ACTIVITY_ID, USER_ID) VALUES (?, ?)', (activity_id, user_id))
    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User activity created"}, 201


#update for user activities
def update(activityID, userID, body):
    new_activity_id = body.get("ACTIVITY_ID")
    new_user_id = body.get("USER_ID")


    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.User_activities WHERE ACTIVITY_ID = ? AND USER_ID = ?', (activityID, userID))
    exists = cursor.fetchall()
    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "User activity not found"}, 404
    cursor.execute('UPDATE CW1.User_activities SET ACTIVITY_ID = ?, USER_ID = ? WHERE ACTIVITY_ID = ? AND USER_ID = ?', (new_activity_id, new_user_id, activityID, userID))
    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User activity updated"}, 200




#delete for user activities
def delete_one(activityID, userID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.User_activities WHERE ACTIVITY_ID = ? AND USER_ID = ?', (activityID, userID))

    exists = cursor.fetchall()
    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "User activity not found"}, 404

    cursor.execute('DELETE FROM CW1.User_activities WHERE ACTIVITY_ID = ? AND USER_ID = ?', (activityID, userID))
    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "User activity deleted"}, 200
