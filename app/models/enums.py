
"""Enumerações do domínio."""

from enum import Enum


class StatusTarefa(str, Enum):
    """Situação em que uma tarefa pode estar."""

    PENDENTE = "pendente"
    CONCLUIDA = "concluida"


class PrioridadeTarefa(str, Enum):
    """Nível de prioridade de uma tarefa."""

    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"
    URGENTE = "urgente"

    @property
    def peso(self) -> int:
        """Posição na ordenação por prioridade."""
        return _PESO[self]

    @classmethod
    def mapa_de_pesos(cls) -> dict[str, int]:
        """Mapa de valor para peso."""
        return {
            prioridade.value: prioridade.peso
            for prioridade in cls
        }


_PESO = {
    PrioridadeTarefa.URGENTE: 0,
    PrioridadeTarefa.ALTA: 1,
    PrioridadeTarefa.MEDIA: 2,
    PrioridadeTarefa.BAIXA: 3,
}


class CampoOrdenacao(str, Enum):
    CRIADO_EM = "criado_em"
    PRAZO = "prazo"
    PRIORIDADE = "prioridade"
    TITULO = "titulo"
    ATUALIZADO_EM = "atualizado_em"


class Ordem(str, Enum):
    ASC = "asc"
    DESC = "desc"
