import pyodbc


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
