"""Modelo de Cliente."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Cliente:
    """Representa um cliente no sistema."""

    cpf: str
    nome: str
    email: str
    telefone: str
    data_nascimento: datetime
    endereco: str
    id: Optional[int] = None
    data_cadastro: Optional[datetime] = None
    ativo: bool = True

    def __post_init__(self):
        """Validações após inicialização."""
        if self.data_cadastro is None:
            self.data_cadastro = datetime.now()

    @property
    def idade(self) -> int:
        """Calcula idade do cliente."""
        hoje = datetime.now()
        nasc = self.data_nascimento
        return hoje.year - nasc.year - ((hoje.month, hoje.day) < (nasc.month, nasc.day))

    def to_dict(self) -> dict:
        """Converte cliente para dicionário."""
        return {
            "id": self.id,
            "cpf": self.cpf,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "data_nascimento": self.data_nascimento,
            "endereco": self.endereco,
            "data_cadastro": self.data_cadastro,
            "ativo": self.ativo,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Cliente":
        """Cria cliente a partir de dicionário."""
        return cls(
            id=data.get("id"),
            cpf=data["cpf"],
            nome=data["nome"],
            email=data["email"],
            telefone=data["telefone"],
            data_nascimento=data["data_nascimento"],
            endereco=data["endereco"],
            data_cadastro=data.get("data_cadastro"),
            ativo=data.get("ativo", True),
        )
