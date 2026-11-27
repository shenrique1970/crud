import sqlite3


class CRUD:
    # Construtor
    def __init__(self, banco="academico.db"):
        self.banco = banco
        self.conectar()

    # Destrutor
    def conectar(self):
        self.conn = sqlite3.connect(self.banco)
        self.cursor = self.conn.cursor()
    
    def fechar(self):
        self.conn.close()

    # CREATE TABLE
    def criar_tabela(self, dados):
        # dados é um dicionário com a estrutura da tabela
        tabela = dados["tabela"]
        campos = dados["campos"]

        # Monta a lista de campos para a criação da tabela
        sql_campos = []
        
        for campo, tipo in campos.items():
            sql_campos.append(f"{campo} {tipo}")

        sql = f"""
        CREATE TABLE IF NOT EXISTS {tabela}(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            {', '.join(sql_campos)}
        )
        """

        self.cursor.execute(sql)
        self.conn.commit()

    # INSERT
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

        tabela = dados["tabela"]

        sql = f"SELECT * FROM {tabela}"

        self.cursor.execute(sql)

        return self.cursor.fetchall()

    # BUSCAR POR ID
    def buscar(self, tabela, id):

        sql = f"""
        SELECT * FROM {tabela}
        WHERE id = ?
        """

        self.cursor.execute(sql, (id,))

        return self.cursor.fetchone()

    # UPDATE
    def alterar(self, dados):

        tabela = dados["tabela"]
        id_registro = dados["id"]
        campos = dados["campos"]

        set_sql = []

        for campo in campos:
            set_sql.append(f"{campo}=?")

        sql = f"""
        UPDATE {tabela}
        SET {', '.join(set_sql)}
        WHERE id=?
        """

        valores = list(campos.values())
        valores.append(id_registro)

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