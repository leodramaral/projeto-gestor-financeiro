# O `uv` é um estágio próprio porque o Dependabot só atualiza linhas `FROM`, não `COPY --from=<imagem>`.
# Vem do Docker Hub (a mesma imagem do ghcr.io) porque só dele o Dependabot obtém a data de publicação:
# de outro registro, a versão nova seria proposta sem prazo de espera.
FROM astral/uv:0.14.0 AS uv

FROM python:3.12-slim

# `uv` vem da imagem oficial, sem instalar curl nem compilar nada.
COPY --from=uv /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Dependências em camada própria, antes do código: só reinstala quando o lockfile muda.
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project

COPY manage.py ./
COPY config/ ./config/
COPY core/ ./core/
COPY templates/ ./templates/
COPY static/ ./static/

# Usuário sem privilégio.
RUN useradd --create-home --uid 1000 app \
    && chown -R app:app /opt/venv
USER app

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
