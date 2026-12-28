import pyodbc
from config import conn_str

#read all for support tickets
def read_all():
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Support_Ticket')
    tickets = cursor.fetchall()
    if not tickets:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "No support tickets found"}, 404
    cursor.close()
    DBconnection.close()

    return [list(ticket) for ticket in tickets], 200

#read one for support tickets
def read_one(ticketID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()
    cursor.execute('SELECT * FROM CW1.Support_Ticket WHERE TICKET_ID = ?',(ticketID,))

    ticket = cursor.fetchall()
    if not ticket:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Support ticket not found"}, 404

    cursor.close()
    DBconnection.close()
    return list(ticket[0]), 200


#create for support tickets
def create(body):
    status = body.get("STATUS")
    user_id = body.get("USER_ID")
    subject = body.get("SUBJECT")
    description = body.get("DESCRIPTION")
    if not status:
        return {"ERROR": "Status is required"}, 400
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('INSERT INTO CW1.Support_Ticket (STATUS, USER_ID, SUBJECT, DESCRIPTION) OUTPUT INSERTED.TICKET_ID VALUES (?, ?, ?, ?)',(status, user_id, subject, description))

    ticket = cursor.fetchall()
    ticket_id = ticket[0][0]

    DBconnection.commit()
    cursor.close()
    DBconnection.close()

    return {"message": "Support ticket created","TICKET_ID": ticket_id}, 201

#update for support tickets
def update(ticketID, body):
    status = body.get("STATUS")
    user_id = body.get("USER_ID")
    subject = body.get("SUBJECT")
    description = body.get("DESCRIPTION")

    if not status:
        return {"ERROR": "Status is required"}, 400

    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('SELECT * FROM CW1.Support_Ticket WHERE TICKET_ID = ?',(ticketID,))

    exists = cursor.fetchall()
    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Support ticket not found"}, 404

    cursor.execute('UPDATE CW1.Support_Ticket  SET STATUS = ?, USER_ID = ?, SUBJECT = ?, DESCRIPTION = ? WHERE TICKET_ID = ?',(status, user_id, subject, description, ticketID))
    DBconnection.commit()
    cursor.close()
    DBconnection.close()
    return {"message": "Support ticket updated"}, 200


#delete for support tickets
def delete_one(ticketID):
    DBconnection = pyodbc.connect(conn_str)
    cursor = DBconnection.cursor()

    cursor.execute('SELECT * FROM CW1.Support_Ticket WHERE TICKET_ID = ?',(ticketID,))

    exists = cursor.fetchall()
    if not exists:
        cursor.close()
        DBconnection.close()
        return {"ERROR": "Support ticket not found"}, 404

    cursor.execute('DELETE FROM CW1.Support_Ticket WHERE TICKET_ID = ?',(ticketID,))