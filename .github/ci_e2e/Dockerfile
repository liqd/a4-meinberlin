ARG PLAYWRIGHT_IMAGE=mcr.microsoft.com/playwright/python:v1.62.0-noble

FROM ghcr.io/astral-sh/uv:0.14.0 AS uv
FROM node:26-bookworm-slim AS node

FROM ${PLAYWRIGHT_IMAGE}

RUN apt-get update && apt-get install -y --no-install-recommends \
        gdal-bin \
        libsqlite3-mod-spatialite \
        libmagic1 \
    && rm -rf /var/lib/apt/lists/*

COPY --from=uv /uv /uvx /bin/
COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules /usr/local/lib/node_modules

RUN ln -sf /usr/local/lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
    && ln -sf /usr/local/lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx \
    && npm install --global pnpm@12.30.1

ENV UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    HUSKY=0 \
    DJANGO_ALLOW_ASYNC_UNSAFE=1 \
    TERSER_PARALLEL=1

WORKDIR /work

COPY pyproject.toml uv.lock package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN uv sync --frozen --python 3.15 \
    && pnpm install --frozen-lockfile

COPY . .
RUN rm -rf meinberlin/static \
    && pnpm run build:prod \
    && pnpm run check:prod-assets \
    && uv run python manage.py collectstatic --noinput > /dev/null

CMD ["uv", "run", "py.test", "-m", "e2e", "-n", "auto", \
     "--ds=meinberlin.config.settings.e2e", \
     "--tracing", "retain-on-failure", "--screenshot", "only-on-failure"]
