import mysql.connector

def Conectar_banco(host, usuario, senha, porta, banco):
    conn = mysql.connector.connect(host=host, user=usuario, password=senha, port=porta, database=banco)
    return conn
