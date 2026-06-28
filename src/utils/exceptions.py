"""Exceções customizadas do sistema."""


class SegurosException(Exception):
    """Exceção base do sistema de seguros."""

    pass


class ClienteNaoEncontradoException(SegurosException):
    """Exceção quando cliente não é encontrado."""

    pass


class CPFJaExisteException(SegurosException):
    """Exceção quando CPF já existe no sistema."""

    pass


class ApoliceNaoEncontradaException(SegurosException):
    """Exceção quando apólice não é encontrada."""

    pass


class SinistroNaoEncontradoException(SegurosException):
    """Exceção quando sinistro não é encontrado."""

    pass


class ValidacaoException(SegurosException):
    """Exceção para erros de validação."""

    pass


class OperacaoInvalidaException(SegurosException):
    """Exceção quando operação não é permitida."""

    pass
