"""Repository para Cliente (MySQL)."""
from typing import List, Optional

from mysql.connector import Error

from src.database.mysql_connection import MySQLDatabase
from src.models.cliente import Cliente


class ClienteRepository:
    """Repository para operações de Cliente no MySQL."""

    def __init__(self, db: MySQLDatabase):
        """
        Inicializa o repository.

        Args:
            db: Instância do banco MySQL.
        """
        self.db = db

    def criar(self, cliente: Cliente) -> int:
        """
        Cria um novo cliente.

        Args:
            cliente: Objeto Cliente.

        Returns:
            ID do cliente criado.

        Raises:
            Error: Se falhar ao criar cliente.
        """
        query = """
            INSERT INTO clientes (cpf, nome, email, telefone, data_nascimento, endereco, ativo)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            cliente.cpf,
            cliente.nome,
            cliente.email,
            cliente.telefone,
            cliente.data_nascimento,
            cliente.endereco,
            cliente.ativo,
        )

        try:
            return self.db.execute_update(query, params)
        except Error as e:
            raise Error(f"Erro ao criar cliente: {e}")

    def buscar_por_id(self, cliente_id: int) -> Optional[Cliente]:
        """
        Busca cliente por ID.

        Args:
            cliente_id: ID do cliente.

        Returns:
            Cliente ou None se não encontrado.
        """
        query = "SELECT * FROM clientes WHERE id = %s"
        results = self.db.execute_query(query, (cliente_id,))

        if results:
            return Cliente.from_dict(results[0])
        return None

    def buscar_por_cpf(self, cpf: str) -> Optional[Cliente]:
        """
        Busca cliente por CPF.

        Args:
            cpf: CPF do cliente.

        Returns:
            Cliente ou None se não encontrado.
        """
        query = "SELECT * FROM clientes WHERE cpf = %s"
        results = self.db.execute_query(query, (cpf,))

        if results:
            return Cliente.from_dict(results[0])
        return None

    def listar_todos(self, apenas_ativos: bool = True) -> List[Cliente]:
        """
        Lista todos os clientes.

        Args:
            apenas_ativos: Se True, retorna apenas clientes ativos.

        Returns:
            Lista de clientes.
        """
        query = "SELECT * FROM clientes"
        if apenas_ativos:
            query += " WHERE ativo = TRUE"
        query += " ORDER BY nome"

        results = self.db.execute_query(query)
        return [Cliente.from_dict(row) for row in results]

    def atualizar(self, cliente: Cliente) -> bool:
        """
        Atualiza dados do cliente.

        Args:
            cliente: Cliente com dados atualizados.

        Returns:
            True se atualizado com sucesso.
        """
        query = """
            UPDATE clientes 
            SET nome = %s, email = %s, telefone = %s, endereco = %s, ativo = %s
            WHERE id = %s
        """
        params = (
            cliente.nome,
            cliente.email,
            cliente.telefone,
            cliente.endereco,
            cliente.ativo,
            cliente.id,
        )

        rows_affected = self.db.execute_update(query, params)
        return rows_affected > 0

    def deletar(self, cliente_id: int) -> bool:
        """
        Deleta cliente (soft delete).

        Args:
            cliente_id: ID do cliente.

        Returns:
            True se deletado com sucesso.
        """
        query = "UPDATE clientes SET ativo = FALSE WHERE id = %s"
        rows_affected = self.db.execute_update(query, (cliente_id,))
        return rows_affected > 0
