
from datetime import date

from pydantic import Field

from app.models.enums import PrioridadeTarefa
from app.schemas.base import EsquemaDeSaida


class ConcluidasNoDia(EsquemaDeSaida):
    dia: date
    quantidade: int


class AnalyticsOut(EsquemaDeSaida):
    total: int
    concluidas: int
    taxa_conclusao: int = Field(
        description="Percentual de concluídas, de 0 a 100"
    )
    concluidas_na_janela: int = Field(
        description="Soma de concluidasPorDia"
    )
    concluidas_por_dia: list[ConcluidasNoDia]
    pendentes_por_prioridade: dict[PrioridadeTarefa, int]
