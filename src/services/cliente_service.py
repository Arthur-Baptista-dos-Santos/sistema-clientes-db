"""Service para Cliente com integração MySQL + MongoDB."""
from typing import List, Optional

from src.database.mongodb_connection import MongoDatabase
from src.database.mysql_connection import MySQLDatabase
from src.models.cliente import Cliente
from src.repositories.mongodb.log_repository import LogRepository
from src.repositories.mysql.cliente_repository import ClienteRepository
from src.utils.exceptions import ClienteNaoEncontradoException, CPFJaExisteException


class ClienteService:
    """Service para operações de Cliente."""

    def __init__(self, mysql_db: MySQLDatabase, mongo_db: MongoDatabase):
        """
        Inicializa o service.

        Args:
            mysql_db: Instância MySQL.
            mongo_db: Instância MongoDB.
        """
        self.cliente_repo = ClienteRepository(mysql_db)
        self.log_repo = LogRepository(mongo_db)

    def criar_cliente(self, cliente: Cliente, usuario: Optional[str] = None) -> int:
        """
        Cria um novo cliente.

        Args:
            cliente: Dados do cliente.
            usuario: Usuário que está criando.

        Returns:
            ID do cliente criado.

        Raises:
            CPFJaExisteException: Se CPF já existe.
        """
        cliente_existente = self.cliente_repo.buscar_por_cpf(cliente.cpf)
        if cliente_existente:
            raise CPFJaExisteException(f"CPF {cliente.cpf} já cadastrado.")

        cliente_id = self.cliente_repo.criar(cliente)
        cliente.id = cliente_id

        self.log_repo.criar_log(
            entidade="Cliente",
            operacao="CREATE",
            entidade_id=cliente_id,
            dados_novos=cliente.to_dict(),
            usuario=usuario,
            detalhes=f"Cliente {cliente.nome} criado com sucesso.",
        )

        return cliente_id

    def buscar_cliente(self, cliente_id: int) -> Cliente:
        """
        Busca cliente por ID.

        Args:
            cliente_id: ID do cliente.

        Returns:
            Cliente encontrado.

        Raises:
            ClienteNaoEncontradoException: Se cliente não existe.
        """
        cliente = self.cliente_repo.buscar_por_id(cliente_id)
        if not cliente:
            raise ClienteNaoEncontradoException(f"Cliente {cliente_id} não encontrado.")
        return cliente

    def buscar_cliente_por_cpf(self, cpf: str) -> Cliente:
        """
        Busca cliente por CPF.

        Args:
            cpf: CPF do cliente.

        Returns:
            Cliente encontrado.

        Raises:
            ClienteNaoEncontradoException: Se cliente não existe.
        """
        cliente = self.cliente_repo.buscar_por_cpf(cpf)
        if not cliente:
            raise ClienteNaoEncontradoException(f"Cliente com CPF {cpf} não encontrado.")
        return cliente

    def listar_clientes(self, apenas_ativos: bool = True) -> List[Cliente]:
        """
        Lista todos os clientes.

        Args:
            apenas_ativos: Se True, retorna apenas ativos.

        Returns:
            Lista de clientes.
        """
        return self.cliente_repo.listar_todos(apenas_ativos)

    def atualizar_cliente(self, cliente: Cliente, usuario: Optional[str] = None) -> Cliente:
        """
        Atualiza dados do cliente.

        Args:
            cliente: Cliente com dados atualizados.
            usuario: Usuário que está atualizando.

        Returns:
            Cliente atualizado.

        Raises:
            ClienteNaoEncontradoException: Se cliente não existe.
        """
        cliente_anterior = self.buscar_cliente(cliente.id)

        sucesso = self.cliente_repo.atualizar(cliente)
        if not sucesso:
            raise ClienteNaoEncontradoException(f"Falha ao atualizar cliente {cliente.id}.")

        self.log_repo.criar_log(
            entidade="Cliente",
            operacao="UPDATE",
            entidade_id=cliente.id,
            dados_anteriores=cliente_anterior.to_dict(),
            dados_novos=cliente.to_dict(),
            usuario=usuario,
            detalhes=f"Cliente {cliente.nome} atualizado.",
        )

        return cliente

    def deletar_cliente(self, cliente_id: int, usuario: Optional[str] = None) -> bool:
        """
        Deleta cliente (soft delete).

        Args:
            cliente_id: ID do cliente.
            usuario: Usuário que está deletando.

        Returns:
            True se deletado com sucesso.

        Raises:
            ClienteNaoEncontradoException: Se cliente não existe.
        """
        cliente = self.buscar_cliente(cliente_id)

        sucesso = self.cliente_repo.deletar(cliente_id)
        if not sucesso:
            raise ClienteNaoEncontradoException(f"Falha ao deletar cliente {cliente_id}.")

        self.log_repo.criar_log(
            entidade="Cliente",
            operacao="DELETE",
            entidade_id=cliente_id,
            dados_anteriores=cliente.to_dict(),
            usuario=usuario,
            detalhes=f"Cliente {cliente.nome} deletado (soft delete).",
        )

        return True

    def buscar_historico_cliente(self, cliente_id: int, limite: int = 50) -> List[dict]:
        """
        Busca histórico de operações de um cliente.

        Args:
            cliente_id: ID do cliente.
            limite: Número máximo de logs.

        Returns:
            Lista de logs do cliente.
        """
        return self.log_repo.buscar_logs_por_entidade("Cliente", cliente_id, limite)
