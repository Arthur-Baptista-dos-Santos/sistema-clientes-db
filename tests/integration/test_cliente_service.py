"""Testes de integração para ClienteService."""
import pytest

from src.services.cliente_service import ClienteService
from src.utils.exceptions import ClienteNaoEncontradoException, CPFJaExisteException


@pytest.mark.integration
class TestClienteServiceIntegration:
    """Testes de integração para ClienteService."""

    @pytest.fixture(autouse=True)
    def setup(self, mysql_test_db, mongo_test_db, limpar_mysql, limpar_mongo):
        """Setup para cada teste."""
        self.service = ClienteService(mysql_test_db, mongo_test_db)

    def test_criar_cliente_sucesso(self, cliente_exemplo):
        """Testa criação de cliente com sucesso."""
        cliente_id = self.service.criar_cliente(cliente_exemplo, usuario="admin")

        assert cliente_id > 0
        cliente_salvo = self.service.buscar_cliente(cliente_id)
        assert cliente_salvo.cpf == cliente_exemplo.cpf
        assert cliente_salvo.nome == cliente_exemplo.nome

    def test_criar_cliente_cpf_duplicado(self, cliente_exemplo):
        """Testa erro ao criar cliente com CPF duplicado."""
        self.service.criar_cliente(cliente_exemplo, usuario="admin")

        with pytest.raises(CPFJaExisteException):
            self.service.criar_cliente(cliente_exemplo, usuario="admin")

    def test_buscar_cliente_inexistente(self):
        """Testa erro ao buscar cliente inexistente."""
        with pytest.raises(ClienteNaoEncontradoException):
            self.service.buscar_cliente(9999)

    def test_buscar_cliente_por_cpf(self, cliente_exemplo):
        """Testa busca de cliente por CPF."""
        self.service.criar_cliente(cliente_exemplo, usuario="admin")

        cliente_encontrado = self.service.buscar_cliente_por_cpf(cliente_exemplo.cpf)
        assert cliente_encontrado.nome == cliente_exemplo.nome

    def test_listar_clientes(self, lista_clientes):
        """Testa listagem de clientes."""
        for cliente in lista_clientes:
            self.service.criar_cliente(cliente, usuario="admin")

        clientes = self.service.listar_clientes()
        assert len(clientes) == len(lista_clientes)

    def test_atualizar_cliente(self, cliente_exemplo):
        """Testa atualização de cliente."""
        cliente_id = self.service.criar_cliente(cliente_exemplo, usuario="admin")
        cliente_exemplo.id = cliente_id

        cliente_exemplo.nome = "João Silva Atualizado"
        cliente_exemplo.email = "joao.novo@example.com"

        cliente_atualizado = self.service.atualizar_cliente(cliente_exemplo, usuario="admin")

        assert cliente_atualizado.nome == "João Silva Atualizado"
        assert cliente_atualizado.email == "joao.novo@example.com"

    def test_deletar_cliente(self, cliente_exemplo):
        """Testa deleção de cliente (soft delete)."""
        cliente_id = self.service.criar_cliente(cliente_exemplo, usuario="admin")

        sucesso = self.service.deletar_cliente(cliente_id, usuario="admin")
        assert sucesso is True

        clientes_ativos = self.service.listar_clientes(apenas_ativos=True)
        assert len(clientes_ativos) == 0

        clientes_todos = self.service.listar_clientes(apenas_ativos=False)
        assert len(clientes_todos) == 1

    def test_historico_cliente(self, cliente_exemplo):
        """Testa busca de histórico do cliente."""
        cliente_id = self.service.criar_cliente(cliente_exemplo, usuario="admin")
        cliente_exemplo.id = cliente_id

        cliente_exemplo.nome = "Nome Atualizado"
        self.service.atualizar_cliente(cliente_exemplo, usuario="admin")

        historico = self.service.buscar_historico_cliente(cliente_id)

        assert len(historico) >= 2
        assert any(log["operacao"] == "CREATE" for log in historico)
        assert any(log["operacao"] == "UPDATE" for log in historico)
