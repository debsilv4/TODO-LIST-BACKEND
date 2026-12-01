"""Dependências da API para injeção no FastAPI."""

from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.config import obter_configuracao
from app.core.email import EnviadorDeEmail, EnviadorNoConsole, EnviadorResend
from app.core.exceptions import NaoAutenticado, TokenInvalido
from app.core.security import HashBcrypt, HashDeSenha, TokenJWT
from app.db.database import obter_sessao
from app.models.usuario import Usuario
from app.repositories import (
    TarefaRepositorio,
    TokenRedefinicaoRepositorio,
    UsuarioRepositorio,
)
from app.services import (
    AnalyticsServico,
    SenhaServico,
    TarefaServico,
    UsuarioServico,
)


bearer = HTTPBearer(auto_error=False)


def obter_hasher() -> HashDeSenha:
    return HashBcrypt()


def obter_usuario_servico(
    sessao: Annotated[Session, Depends(obter_sessao)],
    hasher: Annotated[HashDeSenha, Depends(obter_hasher)],
) -> UsuarioServico:

    configuracao = obter_configuracao()

    repositorio = UsuarioRepositorio(sessao)

    tokens = TokenJWT(
        segredo=configuracao.segredo_jwt(),
        expira_minutos=configuracao.jwt_expira_minutos,
    )

    return UsuarioServico(
        repositorio=repositorio,
        hasher=hasher,
        tokens=tokens,
    )


def obter_tarefa_servico(
    sessao: Annotated[Session, Depends(obter_sessao)]
) -> TarefaServico:

    repositorio = TarefaRepositorio(sessao)

    return TarefaServico(repositorio)


def obter_analytics_servico(
    sessao: Session = Depends(obter_sessao),
) -> AnalyticsServico:
    return AnalyticsServico(TarefaRepositorio(sessao))


def obter_enviador_de_email() -> EnviadorDeEmail:
    """Resend quando há chave no .env; sem chave, o e-mail aparece no terminal.

    Declarado como dependência: a rota recebe o enviador pronto, sem saber qual é.
    """
    config = obter_configuracao()
    if config.resend_api_key:
        return EnviadorResend(config.resend_api_key, config.email_remetente)
    return EnviadorNoConsole()


def obter_senha_servico(
    sessao: Session = Depends(obter_sessao),
    hasher: HashDeSenha = Depends(obter_hasher),
    enviador: EnviadorDeEmail = Depends(obter_enviador_de_email),
) -> SenhaServico:
    """Serviço do esqueci minha senha, com os dois repositórios na mesma sessão."""
    config = obter_configuracao()
    return SenhaServico(
        UsuarioRepositorio(sessao),
        TokenRedefinicaoRepositorio(sessao),
        hasher,
        enviador,
        config.frontend_url,
        config.redefinicao_expira_minutos,
    )


def obter_usuario_atual(
    credenciais: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(bearer)
    ],
    servico: Annotated[
        UsuarioServico,
        Depends(obter_usuario_servico)
    ],
) -> Usuario:

    if credenciais is None:
        raise NaoAutenticado("Token de acesso ausente.")

    token = credenciais.credentials

    try:
        return servico.usuario_do_token(token)
    except TokenInvalido:
        raise
    except Exception as erro:
        raise TokenInvalido() from erro
UsuarioAtual = Annotated[
    Usuario,
    Depends(obter_usuario_atual)
]