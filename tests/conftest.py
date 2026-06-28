"""Configurações e fixtures para testes."""
from datetime import datetime, timedelta

import pytest

from src.database.mongodb_connection import MongoDatabase
from src.database.mysql_connection import MySQLDatabase
from src.models.cliente import Cliente


@pytest.fixture(scope="session")
def mysql_test_db():
    """Fixture para banco MySQL de testes."""
    db = MySQLDatabase(use_test_db=True)
    yield db
    db.disconnect()


@pytest.fixture(scope="session")
def mongo_test_db():
    """Fixture para banco MongoDB de testes."""
    db = MongoDatabase(use_test_db=True)
    yield db
    db.disconnect()


@pytest.fixture(scope="function")
def limpar_mysql(mysql_test_db):
    """Limpa dados do MySQL antes de cada teste."""
    yield
    try:
        with mysql_test_db.get_cursor() as cursor:
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            cursor.execute("DELETE FROM clientes")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    except Exception as e:
        print(f"Aviso ao limpar MySQL: {e}")


@pytest.fixture(scope="function")
def limpar_mongo(mongo_test_db):
    """Limpa dados do MongoDB antes de cada teste."""
    yield
    try:
        db = mongo_test_db.get_database()
        db.logs_auditoria.delete_many({})
        db.anexos.delete_many({})
    except Exception as e:
        print(f"Aviso ao limpar MongoDB: {e}")


@pytest.fixture
def cliente_exemplo():
    """Fixture com um cliente exemplo."""
    return Cliente(
        cpf="123.456.789-00",
        nome="João da Silva",
        email="joao@example.com",
        telefone="(11) 98765-4321",
        data_nascimento=datetime.now() - timedelta(days=365 * 30),
        endereco="Rua Exemplo, 123",
    )


@pytest.fixture
def cliente_exemplo_2():
    """Fixture com segundo cliente exemplo."""
    return Cliente(
        cpf="987.654.321-00",
        nome="Maria Santos",
        email="maria@example.com",
        telefone="(11) 91234-5678",
        data_nascimento=datetime.now() - timedelta(days=365 * 25),
        endereco="Av. Teste, 456",
    )


@pytest.fixture
def lista_clientes():
    """Fixture com lista de clientes."""
    return [
        Cliente(
            cpf=f"{i:011d}",
            nome=f"Cliente {i}",
            email=f"cliente{i}@example.com",
            telefone=f"(11) 9{i:04d}-{i:04d}",
            data_nascimento=datetime.now() - timedelta(days=365 * 25),
            endereco=f"Endereço {i}",
        )
        for i in range(1, 6)
    ]
