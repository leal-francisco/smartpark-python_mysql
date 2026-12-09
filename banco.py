import mysql.connector

import conexao as c

def carregar_estado():

    try:
        conn = c.Conectar_banco("127.0.0.1","root","",3306,"smartpark")
        cursor = conn.cursor()
        sql = "select vagas_ocupadas, total_entradas, total_saidas, faturamento from estado where id_estado=1"
        cursor.execute(sql)
        linha = cursor.fetchone()
        cursor.close()
        conn.close()
        return linha[0], linha[1], linha[2], float(linha[3])
    except mysql.connector.Error as err:
        print(err)

def salvar_estado(ocupadas,entradas,saidas,faturamento):

    try:
        conn = c.Conectar_banco("127.0.0.1","root","",3306,"smartpark")
        cursor = conn.cursor()
        sql = "update estado set vagas_ocupadas=%s, total_entradas=%s, total_saidas=%s, faturamento=%s where id_estado=1"
        valores = (ocupadas,entradas,saidas,faturamento)
        cursor.execute(sql,valores)
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(err)

def registrar_movimentacao(tipo,placa,modelo,horas,valor):

    try:
        conn = c.Conectar_banco("127.0.0.1","root","",3306,"smartpark")
        cursor = conn.cursor()
        sql = "insert into movimentacoes (tipo, placa, modelo, horas, valor, data) values (%s, %s, %s, %s, %s, curdate())"
        valores = (tipo,placa,modelo,horas,valor)
        cursor.execute(sql,valores)
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(err)

def deletar_historico():

    try:
        conn = c.Conectar_banco("127.0.0.1","root","",3306,"smartpark")
        cursor = conn.cursor()
        sql = "delete from movimentacoes"
        cursor.execute(sql)
        sql = "update estado set vagas_ocupadas=0, total_entradas=0, total_saidas=0, faturamento=0 where id_estado=1"
        cursor.execute(sql)
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(err)
