"""Testes unitários para modelos."""
from datetime import datetime, timedelta

import pytest

from src.models.cliente import Cliente


@pytest.mark.unit
class TestClienteModel:
    """Testes para o modelo Cliente."""

    def test_criar_cliente_valido(self):
        """Testa criação de cliente válido."""
        cliente = Cliente(
            cpf="123.456.789-00",
            nome="João da Silva",
            email="joao@example.com",
            telefone="(11) 98765-4321",
            data_nascimento=datetime(1990, 5, 15),
            endereco="Rua Exemplo, 123",
        )

        assert cliente.cpf == "123.456.789-00"
        assert cliente.nome == "João da Silva"
        assert cliente.email == "joao@example.com"
        assert cliente.ativo is True
        assert cliente.data_cadastro is not None

    def test_calcular_idade(self):
        """Testa cálculo de idade do cliente."""
        data_nascimento = datetime.now() - timedelta(days=365 * 30)
        cliente = Cliente(
            cpf="123.456.789-00",
            nome="João da Silva",
            email="joao@example.com",
            telefone="(11) 98765-4321",
            data_nascimento=data_nascimento,
            endereco="Rua Exemplo, 123",
        )

        assert cliente.idade in [29, 30]

    def test_to_dict(self):
        """Testa conversão de cliente para dicionário."""
        cliente = Cliente(
            id=1,
            cpf="123.456.789-00",
            nome="João da Silva",
            email="joao@example.com",
            telefone="(11) 98765-4321",
            data_nascimento=datetime(1990, 5, 15),
            endereco="Rua Exemplo, 123",
        )

        cliente_dict = cliente.to_dict()

        assert cliente_dict["id"] == 1
        assert cliente_dict["cpf"] == "123.456.789-00"
        assert cliente_dict["nome"] == "João da Silva"
        assert cliente_dict["email"] == "joao@example.com"

    def test_from_dict(self):
        """Testa criação de cliente a partir de dicionário."""
        data = {
            "id": 1,
            "cpf": "123.456.789-00",
            "nome": "João da Silva",
            "email": "joao@example.com",
            "telefone": "(11) 98765-4321",
            "data_nascimento": datetime(1990, 5, 15),
            "endereco": "Rua Exemplo, 123",
            "ativo": True,
        }

        cliente = Cliente.from_dict(data)

        assert cliente.id == 1
        assert cliente.cpf == "123.456.789-00"
        assert cliente.nome == "João da Silva"
        assert cliente.ativo is True

    def test_cliente_inativo(self):
        """Testa criação de cliente inativo."""
        cliente = Cliente(
            cpf="123.456.789-00",
            nome="João da Silva",
            email="joao@example.com",
            telefone="(11) 98765-4321",
            data_nascimento=datetime(1990, 5, 15),
            endereco="Rua Exemplo, 123",
            ativo=False,
        )

        assert cliente.ativo is False
