"""Repository para Logs de Auditoria (MongoDB)."""
from datetime import date, datetime
from typing import Dict, List, Optional

from src.database.mongodb_connection import MongoDatabase


class LogRepository:
    """Repository para operações de Log no MongoDB."""

    def __init__(self, db: MongoDatabase):
        """
        Inicializa o repository.

        Args:
            db: Instância do banco MongoDB.
        """
        self.db = db
        self.collection_name = "logs_auditoria"

    def _converter_datas(self, obj):
        """Converte recursivamente date para datetime."""
        if isinstance(obj, dict):
            return {k: self._converter_datas(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._converter_datas(item) for item in obj]
        elif isinstance(obj, date) and not isinstance(obj, datetime):
            return datetime.combine(obj, datetime.min.time())
        return obj

    def criar_log(
        self,
        entidade: str,
        operacao: str,
        entidade_id: Optional[int] = None,
        dados_anteriores: Optional[dict] = None,
        dados_novos: Optional[dict] = None,
        usuario: Optional[str] = None,
        detalhes: Optional[str] = None,
    ) -> str:
        """
        Cria um novo log de auditoria.

        Args:
            entidade: Nome da entidade (Cliente, Apolice, Sinistro, etc).
            operacao: Tipo de operação (CREATE, UPDATE, DELETE, etc).
            entidade_id: ID da entidade afetada.
            dados_anteriores: Estado anterior dos dados.
            dados_novos: Novos dados.
            usuario: Usuário que executou a operação.
            detalhes: Detalhes adicionais.

        Returns:
            ID do log criado.
        """
        collection = self.db.get_collection(self.collection_name)

        log_doc = {
            "entidade": entidade,
            "operacao": operacao,
            "entidade_id": entidade_id,
            "dados_anteriores": self._converter_datas(dados_anteriores),
            "dados_novos": self._converter_datas(dados_novos),
            "usuario": usuario,
            "detalhes": detalhes,
            "timestamp": datetime.now(),
        }

        result = collection.insert_one(log_doc)
        return str(result.inserted_id)

    def buscar_logs_por_entidade(
        self, entidade: str, entidade_id: int, limite: int = 50
    ) -> List[Dict]:
        """
        Busca logs de uma entidade específica.

        Args:
            entidade: Nome da entidade.
            entidade_id: ID da entidade.
            limite: Número máximo de logs.

        Returns:
            Lista de logs.
        """
        collection = self.db.get_collection(self.collection_name)

        logs = (
            collection.find({"entidade": entidade, "entidade_id": entidade_id})
            .sort("timestamp", -1)
            .limit(limite)
        )

        return list(logs)

    def buscar_logs_por_periodo(
        self, data_inicio: datetime, data_fim: datetime, limite: int = 100
    ) -> List[Dict]:
        """
        Busca logs em um período específico.

        Args:
            data_inicio: Data inicial.
            data_fim: Data final.
            limite: Número máximo de logs.

        Returns:
            Lista de logs.
        """
        collection = self.db.get_collection(self.collection_name)

        logs = (
            collection.find({"timestamp": {"$gte": data_inicio, "$lte": data_fim}})
            .sort("timestamp", -1)
            .limit(limite)
        )

        return list(logs)

    def buscar_logs_por_operacao(self, operacao: str, limite: int = 50) -> List[Dict]:
        """
        Busca logs por tipo de operação.

        Args:
            operacao: Tipo de operação.
            limite: Número máximo de logs.

        Returns:
            Lista de logs.
        """
        collection = self.db.get_collection(self.collection_name)

        logs = collection.find({"operacao": operacao}).sort("timestamp", -1).limit(limite)

        return list(logs)

    def contar_logs(self, filtro: Optional[dict] = None) -> int:
        """
        Conta número de logs com filtro opcional.

        Args:
            filtro: Filtro de busca.

        Returns:
            Número de logs.
        """
        collection = self.db.get_collection(self.collection_name)
        return collection.count_documents(filtro or {})
