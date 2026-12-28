import pyodbc
from config import conn_str

#read all for activities
def read_all():
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Activities_List')
    activities = cursor.fetchall()

    if not activities:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "No activities found"}, 404

    cursor.close()
    DBconnection.close()
    return [list(activity) for activity in activities], 200


#read one for activities
def read_one(activityID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Activities_List WHERE ACTIVITY_ID = ?', (activityID,))
    activity = cursor.fetchall()

    if not activity:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Activity not found"}, 404

    cursor.close()
    DBconnection.close()
    return list(activity[0]), 200


#create for activities
def create(body):
    activity_name = body.get("ACTIVITY_NAME")

    if not activity_name:
        return {"ERROR": "Activity Name is required"}, 400

    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('INSERT INTO CW1.Activities_List (ACTIVITY_NAME) OUTPUT INSERTED.ACTIVITY_ID VALUES (?)', (activity_name,))
    activity = cursor.fetchall()
    activity_id = activity[0][0]

    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "Activity created", "ACTIVITY_ID": activity_id}, 201


#update for activities
def update(activityID, body):
    activity_name = body.get("ACTIVITY_NAME")

    if not activity_name:
        return {"ERROR": "Activity Name is required"}, 400

    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('SELECT * FROM CW1.Activities_List WHERE ACTIVITY_ID = ?', (activityID,))
    exists = cursor.fetchall()

    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Activity not found"}, 404

    cursor.execute('UPDATE CW1.Activities_List SET ACTIVITY_NAME = ? WHERE ACTIVITY_ID = ?', (activity_name, activityID))

    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "Activity updated"}, 200





#delete for activities
def delete_one(activityID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('SELECT * FROM CW1.Activities_List WHERE ACTIVITY_ID = ?', (activityID,))
    exists = cursor.fetchall()

    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Activity not found"}, 404

    cursor.execute('DELETE FROM CW1.Activities_List WHERE ACTIVITY_ID = ?', (activityID,))

    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "Activity deleted"}, 200
