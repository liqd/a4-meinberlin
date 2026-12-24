# Participation Platform mein.berlin

mein.berlin is a participation platform for the city of Berlin, Germany. It is
based on [adhocracy 4](https://github.com/liqd/adhocracy4).

![Build Status](https://github.com/liqd/a4-meinberlin/actions/workflows/django.yml/badge.svg)
[![Coverage Status](https://coveralls.io/repos/github/liqd/a4-meinberlin/badge.svg?branch=main)](https://coveralls.io/github/liqd/a4-meinberlin?branch=main)

## Requirements

- Node.js (+ pnpm, installed via Corepack)
- Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/)
- libmagic
- libjpeg
- libpq (only if PostgreSQL is used)
- GDAL
- SpatiaLite [with JSON1 enabled](https://code.djangoproject.com/wiki/JSON1Extension) (only if SpatiaLite is used for local development)
- Redis (required in production, optional for development)

## Installation (Development & Testing Only!)

**Note:** If you are on macOS, you need GNU sed installed for the following steps to work:

```
brew install gnu-sed
```

### Installing SpatiaLite

#### Ubuntu/Debian

```
sudo apt update && sudo apt install -y libsqlite3-mod-spatialite
```

#### macOS (with Homebrew)

```
brew update
brew install spatialite-tools
brew install gdal
```

For GeoDjango to be able to find the SpatiaLite library, add the following to your local.py:

```
SPATIALITE_LIBRARY_PATH = "/usr/local/lib/mod_spatialite.dylib"
```

#### Python version

`pyproject.toml` requires Python 3.12 and `uv sync` uses the interpreter it finds. With pyenv:

```
PYTHON_CONFIGURE_OPTS="--enable-loadable-sqlite-extensions" pyenv install 3.12
# use it for this project's uv commands in this shell; do not export it globally,
# otherwise it may pick another 3.12 without loadable SQLite extensions
export UV_PYTHON="$(pyenv prefix 3.12)/bin/python3"
```

### Steps to Install and Run Development Server

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) first
(`curl -LsSf https://astral.sh/uv/0.14.0/install.sh | sh`; 0.14.x satisfies the
`required-version` in `pyproject.toml`). Dependencies live in `pyproject.toml`
and are locked in `uv.lock`. `make install` installs into `.venv`. Unset any
inherited override first — `deactivate` if another environment is active and
`unset UV_PROJECT_ENVIRONMENT`.

Enable Corepack so `pnpm` matches the version pinned in `package.json` (on
Node.js 25+, where Corepack is no longer bundled, run `npm install -g corepack`
first):

```
corepack enable
```

Then:

```
git clone https://github.com/liqd/a4-meinberlin.git
cd a4-meinberlin
make install
make fixtures
make watch
```

If you still have a `venv/` directory from the previous pip setup, remove it (`rm -rf venv`);
the environment now lives in `.venv`.

### Run Several Dev Servers in Parallel

Browsers do not scope cookies by port, so two servers on `localhost` would
overwrite each other's `sessionid` cookie and log you out of one of them when
you log into the other. The dev settings derive the session cookie name from
the port the server is started on (`sessionid_8003`, `sessionid_8004`, ...), so
use a different port per server:

```
make watch 8004
make run 127.0.0.1:8004
```

Changing the port changes the cookie name, so you have to log in again once.

### Run browser smoke tests

Browser smoke tests use [pytest-playwright](https://pytest-playwright.readthedocs.io/) against the Django live server. Install Chromium once, build the production frontend, then run the smoke suite:

```
make e2e-install
pnpm run build:prod
make e2e
```

To run a single smoke test file, use pytest directly (it requires `DJANGO_ALLOW_ASYNC_UNSAFE`):

```
DJANGO_ALLOW_ASYNC_UNSAFE=1 .venv/bin/py.test -m e2e --ds=meinberlin.config.settings.e2e tests/e2e/test_frontend_smoke.py
```

The e2e job in CI runs the same tests against `pnpm run build:prod` and an enforced production-shaped CSP policy. CI also verifies that the pinned Playwright package matches the Playwright Docker image tag via `scripts/check-ci-playwright-sync.sh`.

To reproduce the CI e2e container locally (requires Docker), run:

```
make e2e-docker
```

### Run the CI checks locally

`make pytest` uses the local SpatiaLite/development settings, which differ from
CI (PostgreSQL, Redis, `meinberlin.config.settings.travis`). To run the Django
test suite the way CI does against your local PostgreSQL and Redis:

```
make postgres-start
redis-server --daemonize yes # or: brew services start redis
make pytest-ci
```

`make pytest-ci` defaults to `PGHOST=127.0.0.1`, `PGPORT=5555`,
`PGUSER=django`, `PGDATABASE=django` and `CACHE_URL=redis://127.0.0.1:6379`
(matching `make postgres-create`). Override them via the `PG*` and `CACHE_URL`
environment variables if your local setup differs.

To run the complete CI pipeline locally (checks, frozen installs, build,
collectstatic, linters, PostgreSQL tests, frontend tests, production assets and
the e2e tests in the Playwright image):

```
make ci
```

`make ci` requires local PostgreSQL and Redis as above and a running Docker
daemon for `make e2e-docker`.

### Start virtual environment

```
source .venv/bin/activate
```

To add a dependency use `uv add <package>`; it updates `pyproject.toml` and `uv.lock`.
adhocracy4 follows the commit locked in `uv.lock` and `pnpm-lock.yaml`;
`make bump-a4` runs `uv lock --upgrade-package adhocracy4`, `pnpm update adhocracy4`,
then `scripts/a4-check.sh` to verify both lockfiles agree.
Inside the environment you can also use `uv run python manage.py ...` without activating it.

### Production installation

Build the production environment with only the `prod` extra and no dev group:

```
uv sync --frozen --no-default-groups --extra prod
source .venv/bin/activate
```

Then run `pnpm install`, `pnpm run build:prod`, `python manage.py compilemessages`,
`python manage.py collectstatic`. The provided `make release` target runs
`uv sync --locked --no-default-groups --extra prod` for you.

### (Optional) PostgreSQL Database for Testing

If you need to test with PostgreSQL instead of SpatiaLite, run:

```
make postgres-create
```

To start the test server with PostgreSQL:

```
export DATABASE=postgresql
make postgres-start
make watch
```

To remove the Python virtual environment and node modules:

```
make clean
```

### (Optional) celery for task queues

If you need to do testing with a proper celery setup.

For celery to register and run tasks you need to make sure that:

- the redis server is running
- the celery config parameter "always eager" is disabled (add `CELERY_TASK_ALWAYS_EAGER = False` to your `local.py`)

To start a celery worker in the foreground, run:

```
make celery-worker-start
```

Stop celery with ctr+C

To inspect all registered tasks, list the running worker nodes, run:

```
make celery-worker-status
```

To send a dummy task to the queue and report the result, run:

```
make celery-worker-dummy-task
```

See more info about Celery in the [docs](./docs/celery.md)

### (Optional) celery beat for scheduled tasks in development

If you need to do testing with periodical task working.

For celery to run scheduled tasks you need to make sure that:

- the redis server is running
- the celery worker is running (see previous step)

To start celery beat in the foreground, run:

```
make celery-beat
```

Stop celery beat with ctr+C

### To add scheduled tasks (same for all environments) check the [docs](./docs/celerybeat.md)

In case of settings.TIME_ZONE change, tasks need to be synced with the new time. [See HOWTO](https://django-celery-beat.readthedocs.io/en/latest/#important-warning-about-time-zones)

### Style Library

Berlin.de base styles for the public site are vendored as `meinberlin/assets/berlin_css/berlin_marketing.scss` (from `berlin.de/i9f/r1/bundle/berlin_marketing.css`) and imported via `style_user_facing.scss`.

For style-guide alignment with the **Vertical Participation** design system ([designsystem.berlin.de](https://designsystem.berlin.de/latest/bundle/berlin_participation.css)), we **merge in only the relevant rules and tokens** via meinBerlin SCSS overrides — we do **not** replace the marketing bundle wholesale.

**Merged from participation (via overrides):**

| Change | Override location |
|--------|-------------------|
| Primary green `#439c76` (`$primary`, `$panel-colored`) | `styles_user_facing/variables/_colors.scss` |
| `.panel--colored` background | `components_user_facing/_service-panel.scss` |
| `.text--color-primary` | `styles_user_facing/_utility.scss` |
| Search submit arrow colour | `components_user_facing/_searchform-slot.scss` |
| Topic pills (`pill--topic`) | `components_user_facing/_pill.scss` |

**meinBerlin-only layout fixes** (not in either vendor bundle): teaser blocks, hero, accordion, content footer — see `components_user_facing/` and `changelog/style-guide-alignment.md`.

**Updating vendor CSS (before releases):**

- Download `berlin_marketing.css` from berlin.de; update paths in `berlin_marketing.scss` as noted in the file header.
- When the participation style guide changes, diff `berlin_participation.css` against marketing and port only what meinBerlin still needs into the override files above.
- Run `pnpm run build` and regression-test key pages.

Font Awesome and `berlin_marketing.js` are still loaded from berlin.de separately (`base.html`). Until upstream versions are pinned, update vendor CSS only before releases — breaking changes are not always announced.
