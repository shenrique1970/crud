import sqlite3


class CRUD:
    # Construtor
    def __init__(self, banco="academico.db"):
        self.banco = banco
        self.conectar()

    # Conectar com o banco de dados
    def conectar(self):
        self.conn = sqlite3.connect(self.banco)
        self.cursor = self.conn.cursor()
    
    # Fechar conexão com o banco de dados
    def fechar(self):
        self.conn.close()

    # CREATE TABLE
    def criar_tabela(self, dados):
        # dados é um dicionário com a estrutura da tabela
        tabela = dados["tabela"]
        campos = dados["campos"]

        # Monta a lista de campos para a criação da tabela
        sql_campos = []
        
        # Monta a lista de campos para a criação da tabela
        for campo, tipo in campos.items():
            sql_campos.append(f"{campo} {tipo}")
        
        # Monta a consulta SQL para criar a tabela
        sql = f"""
        CREATE TABLE IF NOT EXISTS {tabela}(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            {', '.join(sql_campos)}
        )
        """
        # Monta a consulta SQL para criar a tabela
        self.cursor.execute(sql)
        self.conn.commit()

    # INSERT de dados 
    def inserir(self, dados):
        tabela = dados["tabela"]
        campos = dados["campos"]

        nomes = ", ".join(campos.keys())
        valores = tuple(campos.values())
        marcadores = ", ".join(["?"] * len(campos))

        sql = f"""
        INSERT INTO {tabela}
        ({nomes})
        VALUES
        ({marcadores})
        """

        self.cursor.execute(sql, valores)
        self.conn.commit()

    # READ 
    def ler(self, dados):
        # Monta a consulta SQL para ler todos os registros de uma tabela
        tabela = dados["tabela"]
        # Monta a consulta SQL para ler todos os registros de uma tabela
        sql = f"SELECT * FROM {tabela}"
        # Executa a consulta SQL
        self.cursor.execute(sql)
        # Retorna todos os registros da tabela
        return self.cursor.fetchall()

    # BUSCAR POR ID
    def buscar(self, tabela, id):
        # Monta a consulta SQL para buscar um registro pelo ID
        sql = f"""
        SELECT * FROM {tabela}
        WHERE id = ?
        """
        # Executa a consulta SQL com o ID fornecido
        self.cursor.execute(sql, (id,))
        # Retorna o resultado da consulta (um único registro ou None se não encontrado)
        return self.cursor.fetchone()

    # UPDATE
    def alterar(self, dados):
        # Monta a consulta SQL para atualizar um registro existente
        tabela = dados["tabela"]
        id_registro = dados["id"]
        campos = dados["campos"]
        # Monta a lista de campos para a atualização
        set_sql = []
        # Monta a lista de campos para a atualização
        for campo in campos:
            set_sql.append(f"{campo}=?")
        # Monta a consulta SQL para atualizar um registro existente
        sql = f"""
        UPDATE {tabela}
        SET {', '.join(set_sql)}
        WHERE id=?
        """
        # Monta a lista de valores para a atualização
        valores = list(campos.values())
        valores.append(id_registro)
        # Executa a consulta SQL com os valores fornecidos
        self.cursor.execute(sql, tuple(valores))
        self.conn.commit()

    # DELETE
    def deletar(self, dados):

        tabela = dados["tabela"]
        id_registro = dados["id"]

        sql = f"""
        DELETE FROM {tabela}
        WHERE id = ?
        """

        self.cursor.execute(sql, (id_registro,))
        self.conn.commit()