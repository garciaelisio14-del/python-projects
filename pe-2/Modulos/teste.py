import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha",
    database="teste"
)

print("Ligado ao MySQL com sucesso")

conn.close()