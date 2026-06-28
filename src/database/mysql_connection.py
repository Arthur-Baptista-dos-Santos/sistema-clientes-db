"""Gerenciamento de conexão MySQL."""
from contextlib import contextmanager
from typing import Generator, Optional

import mysql.connector
from mysql.connector import Error, MySQLConnection
from mysql.connector.cursor import MySQLCursor

from config.settings import settings


class MySQLDatabase:
    """Classe para gerenciar conexões MySQL."""

    def __init__(self, use_test_db: bool = False):
        """
        Inicializa o gerenciador de banco MySQL.

        Args:
            use_test_db: Se True, usa o banco de testes.
        """
        self.config = settings.get_mysql_connection_string(use_test_db)
        self._connection: Optional[MySQLConnection] = None

    def connect(self) -> MySQLConnection:
        """
        Estabelece conexão com o banco MySQL.

        Returns:
            Objeto de conexão MySQL.

        Raises:
            Error: Se falhar ao conectar.
        """
        try:
            self._connection = mysql.connector.connect(**self.config)
            return self._connection
        except Error as e:
            raise Error(f"Erro ao conectar no MySQL: {e}")

    def disconnect(self):
        """Fecha a conexão com o banco."""
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self._connection = None

    @contextmanager
    def get_cursor(self, dictionary: bool = True) -> Generator[MySQLCursor, None, None]:
        """
        Context manager para obter cursor MySQL.

        Args:
            dictionary: Se True, retorna resultados como dicionários.

        Yields:
            Cursor MySQL.
        """
        connection = None
        cursor = None
        try:
            connection = self.connect()
            cursor = connection.cursor(dictionary=dictionary)
            yield cursor
            connection.commit()
        except Error as e:
            if connection:
                connection.rollback()
            raise Error(f"Erro na operação MySQL: {e}")
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def execute_query(self, query: str, params: tuple = None) -> list:
        """
        Executa uma query SELECT.

        Args:
            query: Query SQL.
            params: Parâmetros da query.

        Returns:
            Lista de resultados.
        """
        with self.get_cursor() as cursor:
            cursor.execute(query, params or ())
            return cursor.fetchall()

    def execute_update(self, query: str, params: tuple = None) -> int:
        """
        Executa uma query INSERT/UPDATE/DELETE.

        Args:
            query: Query SQL.
            params: Parâmetros da query.

        Returns:
            Número de linhas afetadas ou ID inserido.
        """
        with self.get_cursor() as cursor:
            cursor.execute(query, params or ())
            return cursor.lastrowid or cursor.rowcount


# Instância global
mysql_db = MySQLDatabase()
