import pyodbc
import requests

server = 'dist-6-505.uopnet.plymouth.ac.uk'
database = 'COMP2001_FHalliday1'
username = 'FHalliday1'
password = 'RfhK785'
driver = '{ODBC Driver 18 for SQL Server}'
conn_str = (
f'DRIVER={driver};'
f'SERVER={server};'
f'DATABASE={database};'
f'UID={username};'
f'PWD={password};'
'Encrypt=Yes;'
'TrustServerCertificate=Yes;'
'Connection Timeout=30;'
'Trusted_Connection=No'
)
#this can be changed for other email in implentation of app
auth_url = 'https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users'
email = 'tim@plymouth.ac.uk'
password = 'COMP2001!'


credentials = {
    'email': email,
    'password': password
}

response = requests.post(auth_url, json=credentials)

if response.status_code == 200:
    try:
        json_response = response.json()
        print("Authenticated successfully:", json_response)
    except requests.JSONDecodeError:
        print("Response is not valid JSON. Raw response content:")
        print(response.text)
else:
    print(f"Authentication failed with status code {response.status_code}")
    print("Response content:", response.text)
