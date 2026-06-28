"""Gerenciamento de conexão MongoDB."""
from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database
from pymongo.errors import ConnectionFailure

from config.settings import settings


class MongoDatabase:
    """Classe para gerenciar conexões MongoDB."""

    def __init__(self, use_test_db: bool = False):
        """
        Inicializa o gerenciador de banco MongoDB.

        Args:
            use_test_db: Se True, usa o banco de testes.
        """
        self.connection_string = settings.get_mongodb_connection_string(use_test_db)
        self.database_name = (
            settings.MONGODB_TEST_DATABASE if use_test_db else settings.MONGODB_DATABASE
        )
        self._client: Optional[MongoClient] = None
        self._database: Optional[Database] = None

    def connect(self) -> Database:
        """
        Estabelece conexão com o MongoDB.

        Returns:
            Objeto Database do MongoDB.

        Raises:
            ConnectionFailure: Se falhar ao conectar.
        """
        try:
            self._client = MongoClient(self.connection_string)
            self._client.admin.command("ping")
            self._database = self._client[self.database_name]
            return self._database
        except ConnectionFailure as e:
            raise ConnectionFailure(f"Erro ao conectar no MongoDB: {e}")

    def disconnect(self):
        """Fecha a conexão com o banco."""
        if self._client:
            self._client.close()
            self._client = None
            self._database = None

    def get_database(self) -> Database:
        """
        Obtém instância do banco de dados.

        Returns:
            Database do MongoDB.
        """
        if self._database is None:
            return self.connect()
        return self._database

    def get_collection(self, collection_name: str):
        """
        Obtém uma coleção do MongoDB.

        Args:
            collection_name: Nome da coleção.

        Returns:
            Objeto Collection.
        """
        db = self.get_database()
        return db[collection_name]


# Instância global
mongo_db = MongoDatabase()
