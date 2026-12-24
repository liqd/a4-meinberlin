# One environment path for everything: uv syncs into it and every target runs
# the binaries from it. An explicit UV_PROJECT_ENVIRONMENT wins over VIRTUAL_ENV,
# absolute paths are kept and relative ones resolve against the checkout.
VIRTUAL_ENV ?= .venv
CHECKOUT_DIR := $(shell python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$(CURDIR)")
ENV_PATH := $(or $(UV_PROJECT_ENVIRONMENT),$(VIRTUAL_ENV),.venv)
ENV_DIR := $(shell python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$(ENV_PATH)")
ENV_BIN := $(ENV_DIR)/bin
ENV_IGNORE := $(shell python3 -c 'import os, sys; print(os.path.relpath(sys.argv[1], sys.argv[2]))' "$(ENV_DIR)" "$(CHECKOUT_DIR)")
DEFAULT_ENV_DIR := $(CHECKOUT_DIR)/.venv
LEGACY_ENV_DIR := $(CHECKOUT_DIR)/venv
ifeq ($(strip $(CHECKOUT_DIR)),)
$(error python3 is required to resolve the checkout directory)
endif
ifeq ($(strip $(ENV_DIR)),)
$(error python3 is required to resolve the project environment)
endif
override UV_PROJECT_ENVIRONMENT := $(ENV_DIR)
export UV_PROJECT_ENVIRONMENT
CLEAN_EXTERNAL_ENV ?= 0
MEDIA_ROOT = media
NODE_BIN = node_modules/.bin
SOURCE_DIRS = meinberlin tests
ARGUMENTS=$(filter-out $(firstword $(MAKECMDGOALS)), $(MAKECMDGOALS))
RUN_HOST ?= 127.0.0.1
RUN_PORT ?= 8003
WATCH_ADDRESS=$(or $(firstword $(ARGUMENTS)),8003)

# for mac os gsed is needed (brew install gnu-sed and brew install gsed)
SED = sed
ifneq (, $(shell command -v gsed;))
	SED = gsed
endif

# checks the OS uname respones (mac will respond with Darwin)
OS := $(shell uname)

	START_NOW := $(shell date -u +"%Y-%m-%dT%H:%M:%SZ")

ifeq ($(OS),Darwin)
	END_NOW = $(shell date -u -v+30d +"%Y-%m-%dT%H:%M:%SZ")
	START_2 = $(shell date -u -v+30d +"%Y-%m-%dT%H:%M:%SZ")
	END_2 = $(shell date -u -v+30d +"%Y-%m-%dT%H:%M:%SZ")
	START_3 = $(shell date -u -v+30d +"%Y-%m-%dT%H:%M:%SZ")
	END_3 = $(shell date -u -v+30d +"%Y-%m-%dT%H:%M:%SZ")
else
	END_NOW = $(shell date -u +"%Y-%m-%dT%H:%M:%SZ" -d "+30 days")
	START_2 = $(shell date -u +"%Y-%m-%dT%H:%M:%SZ" -d "+31 days")
	END_2 = $(shell date -u +"%Y-%m-%dT%H:%M:%SZ" -d "+61 days")
	START_3 = $(shell date -u +"%Y-%m-%dT%H:%M:%SZ" -d "+62 days")
	END_3 = $(shell date -u +"%Y-%m-%dT%H:%M:%SZ" -d "+92 days")
endif

.PHONY: all
all: help

.PHONY: help
help:
	@echo mein.berlin development tools
	@echo
	@echo It manages the Python environment with uv in the .venv directory.
	@echo
	@echo usage:
	@echo
	@echo "  make install					-- install dev setup"
	@echo "  make clean						-- delete node modules and checkout-local environments"
	@echo "  CLEAN_EXTERNAL_ENV=1 make clean	-- also remove the configured external environment"
	@echo "  make fixtures					-- install regions"
	@echo "  make server					-- start a dev server"
	@echo "  make watch						-- start a dev server and rebuild js and css files on changes"
	@echo "  make watch <port> | <host:port>		-- same, but bind to the given port/host (default 8003)"
	@echo "  make run [port] | [host:port]		-- rebuild js and css, then start granian (default 127.0.0.1:8003, or a random free 8xxx port if 8003 is taken)"
	@echo "  make background				-- start background processes"
	@echo "  make test						-- run all test cases"
	@echo "  make pytest					-- run all test cases with pytest"
	@echo "  make pytest-ci				-- run all test cases against PostgreSQL and Redis like CI"
	@echo "  make pytest-lastfailed			-- run test that failed last"
	@echo "  make pytest-clean				-- test on new database"
	@echo "  make jstest					-- run js tests with coverage"
	@echo "  make jstest-nocov				-- run js tests without coverage"
	@echo "  make jstest-debug				-- run changed tests only, no coverage"
	@echo "  make jstest-updateSnapshots	-- update jest snapshots"
	@echo "  make e2e					-- run browser smoke tests (pytest-playwright)"
	@echo "  make e2e-install			-- install the playwright chromium browser"
	@echo "  make e2e-docker				-- run e2e tests in the exact CI Playwright image"
	@echo "  make ci					-- run all CI build checks and e2e tests locally"
	@echo "  make coverage					-- write coverage report to dir htmlcov"
	@echo "  make lint						-- lint all project files"
	@echo "  make lint-quick				-- lint all files staged in git"
	@echo "  make lint-js-fix				-- fix linting for all js files staged in git"
	@echo "  make lint-html-fix				-- fix linting for all html files passed as argument"
	@echo "  make lint-html-files			-- lint for all html files with django profile rules"
	@echo "  make lint-python-files			-- lint all python files passed as argument"
	@echo "  make review					-- run CodeRabbit review on branch changes"
	@echo "  make review-staged				-- run CodeRabbit review on uncommitted changes"
	@echo "  make po						-- create new po files from the source"
	@echo "  make mo						-- create new mo files from the translated po files"
	@echo "  make release					-- build everything required for a release"
	@echo "  make postgres-start			-- start the local postgres cluster"
	@echo "  make postgres-stop				-- stops the local postgres cluster"
	@echo "  make postgres-create			-- create the local postgres cluster (only works on ubuntu 20.04)"
	@echo "  make local-a4					-- patch to use local a4 (needs to have path ../adhocracy4)"
	@echo "  make bump-a4					-- update a4 to the latest commit on its configured branch"
	@echo "  make celery-worker-start		-- starts the celery worker in the foreground"
	@echo "  make celery-worker-status		-- lists all registered tasks and active worker nodes"
	@echo "  make celery-worker-dummy-task	-- calls the dummy task and prints result from redis"
	@echo "  make celery-beat		-- starts the celery beat in the foreground"
	@echo

.PHONY: install
install:
	pnpm install
	pnpm run build
	uv sync
	"$(ENV_BIN)/python" manage.py migrate
	mkdir -p $(MEDIA_ROOT)

.PHONY: clean
clean:
	@case "$(CHECKOUT_DIR)" in /*) ;; *) echo "Invalid checkout path: $(CHECKOUT_DIR)" >&2; exit 1 ;; esac
	@case "$(ENV_DIR)" in /*) ;; *) echo "Invalid environment path: $(ENV_DIR)" >&2; exit 1 ;; esac
	if [ -d node_modules ]; then rm -rf node_modules; fi
	@for env_dir in "$(ENV_DIR)" "$(DEFAULT_ENV_DIR)" "$(LEGACY_ENV_DIR)"; do \
		[ -d "$$env_dir" ] || continue; \
		case "$(CHECKOUT_DIR)" in \
			"$$env_dir"/*) echo "Refusing to remove directory containing the checkout: $$env_dir"; continue ;; \
		esac; \
		case "$$env_dir" in \
			"/"|"$(CHECKOUT_DIR)") echo "Refusing to remove protected path: $$env_dir" ;; \
			"$(CHECKOUT_DIR)"/*) rm -rf "$$env_dir" || exit 1 ;; \
			*) \
				if [ "$(CLEAN_EXTERNAL_ENV)" = "1" ]; then \
					rm -rf "$$env_dir" || exit 1; \
				else \
					echo "Skipping external environment: $$env_dir (set CLEAN_EXTERNAL_ENV=1 to remove it)"; \
				fi ;; \
		esac; \
	done

.PHONY: fixtures
fixtures:
	# set start date of active phase to today
	$(SED) -i "s/2022-12-31T23:00:00Z/$(START_NOW)/g" meinberlin/fixtures/phases.json
	$(SED) -i "s/2023-01-31T22:59:00Z/$(END_NOW)/g" meinberlin/fixtures/phases.json
	# set start date of upcoming phase to today + 31
	$(SED) -i "s/2023-01-31T23:00:00Z/$(START_2)/g" meinberlin/fixtures/phases.json
	$(SED) -i "s/2023-02-28T22:59:00Z/$(END_2)/g" meinberlin/fixtures/phases.json
	# set start date of last phase to today + 62
	$(SED) -i "s/2023-02-28T23:00:00Z/$(START_3)/g" meinberlin/fixtures/phases.json
	$(SED) -i "s/2023-03-31T21:59:00Z/$(END_3)/g" meinberlin/fixtures/phases.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/site-dev.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/users.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/accounts.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/administrative_districts.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/map-preset.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/organisations.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/projects.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/modules.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/phases.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/maps.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/polls.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/live_questions.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/categories.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/documents.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/labels.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/moderationtasks.json
	"$(ENV_BIN)/python" manage.py loaddata meinberlin/fixtures/votes.json
	git restore meinberlin/fixtures/phases.json

.PHONY: server
server:
	"$(ENV_BIN)/python" manage.py runserver 8003

.PHONY: watch
watch:
	trap 'kill %1' KILL; \
	pnpm run watch & \
	"$(ENV_BIN)/python" manage.py runserver $(WATCH_ADDRESS)

.PHONY: run
run:
	ARG="$(firstword $(ARGUMENTS))"; \
	HOST="$(RUN_HOST)"; PORT="$(RUN_PORT)"; \
	if [ -n "$$ARG" ]; then \
		case "$$ARG" in \
			*:*) HOST="$${ARG%%:*}"; PORT="$${ARG##*:}";; \
			*) PORT="$$ARG";; \
		esac; \
	elif [ "$(origin RUN_PORT)" = "file" ]; then \
		PORT="$$("$(ENV_BIN)/python" scripts/free_port.py "$$HOST" "$$PORT")"; \
	fi; \
	echo "Serving on http://$$HOST:$$PORT"; \
	pnpm run build && \
	"$(ENV_BIN)/granian" --interface wsgi --host "$$HOST" --port "$$PORT" meinberlin.config.wsgi:application

.PHONY: background
background:
	"$(ENV_BIN)/python" manage.py process_tasks

.PHONY: test
test:
	"$(ENV_BIN)/py.test" --reuse-db
	pnpm run testNoCov

.PHONY: pytest
pytest:
	"$(ENV_BIN)/py.test" --reuse-db

.PHONY: pytest-ci
pytest-ci:
	PGHOST="$${PGHOST:-127.0.0.1}" \
	PGPORT="$${PGPORT:-5555}" \
	PGUSER="$${PGUSER:-django}" \
	PGPASSWORD="$${PGPASSWORD-}" \
	PGDATABASE="$${PGDATABASE:-django}" \
	CACHE_URL="$${CACHE_URL:-redis://127.0.0.1:6379}" \
	"$(ENV_BIN)/py.test" --ds=meinberlin.config.settings.travis -n auto

.PHONY: pytest-lastfailed
pytest-lastfailed:
	"$(ENV_BIN)/py.test" --reuse-db --last-failed

.PHONY: pytest-clean
pytest-clean:
	if [ -f test_db.sqlite3 ]; then rm test_db.sqlite3; fi
	"$(ENV_BIN)/py.test"

.PHONY: jstest
jstest:
	pnpm run test

.PHONY: jstest-nocov
jstest-nocov:
	pnpm run testNoCov

.PHONY: jstest-debug
jstest-debug:
	pnpm run testDebug

.PHONY: jstest-updateSnapshots
jstest-updateSnapshots:
	pnpm run updateSnapshots

.PHONY: e2e
e2e:
	DJANGO_ALLOW_ASYNC_UNSAFE=1 "$(ENV_BIN)/py.test" -n auto -m e2e --ds=meinberlin.config.settings.e2e

.PHONY: e2e-install
e2e-install:
	"$(ENV_BIN)/python" -m playwright install chromium

.PHONY: e2e-docker
e2e-docker:
	scripts/run-e2e-docker.sh

.PHONY: ci
ci:
	./scripts/a4-check.sh
	scripts/check-ci-playwright-sync.sh
	uv lock --check
	uv sync --frozen
	pnpm install --frozen-lockfile
	pnpm run build
	"$(ENV_BIN)/python" manage.py collectstatic --noinput
	mkdir -p media
	"$(ENV_BIN)/isort" --diff -c meinberlin tests
	"$(ENV_BIN)/python" manage.py makemigrations --dry-run --check --noinput
	"$(ENV_BIN)/python" manage.py clear_cache
	"$(ENV_BIN)/flake8" meinberlin tests --exclude migrations,settings
	$(MAKE) pytest-ci
	pnpm test
	pnpm run lint
	rm -rf meinberlin/static
	pnpm run build:prod
	pnpm run check:prod-assets
	$(MAKE) e2e-docker

.PHONY: coverage
coverage:
	"$(ENV_BIN)/py.test" --reuse-db --cov --cov-report=html

.PHONY: lint
lint:
	EXIT_STATUS=0; \
	"$(ENV_BIN)/isort" --diff -c $(SOURCE_DIRS) ||  EXIT_STATUS=$$?; \
	"$(ENV_BIN)/flake8" $(SOURCE_DIRS) --exclude migrations,settings ||  EXIT_STATUS=$$?; \
	scripts/check-ci-playwright-sync.sh ||  EXIT_STATUS=$$?; \
	pnpm run lint ||  EXIT_STATUS=$$?; \
	"$(ENV_BIN)/python" manage.py makemigrations --dry-run --check --noinput || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

.PHONY: lint-quick
lint-quick:
	EXIT_STATUS=0; \
	pnpm run lint-staged ||  EXIT_STATUS=$$?; \
	scripts/check-ci-playwright-sync.sh ||  EXIT_STATUS=$$?; \
	"$(ENV_BIN)/python" manage.py makemigrations --dry-run --check --noinput || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

.PHONY: lint-js-fix
lint-js-fix:
	EXIT_STATUS=0; \
	pnpm run lint-fix || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

# Use with caution, the automatic fixing might produce bad results
.PHONY: lint-html-fix
lint-html-fix:
	EXIT_STATUS=0; \
	"$(ENV_BIN)/djlint" $(ARGUMENTS) --reformat --profile=django --ignore=H030,H031,T002 || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

.PHONY: lint-html-files
lint-html-files:
	EXIT_STATUS=0; \
	"$(ENV_BIN)/djlint" $(ARGUMENTS) --profile=django --ignore=H030,H031,T002 || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

.PHONY: lint-python-files
lint-python-files:
	EXIT_STATUS=0; \
	"$(ENV_BIN)/black" $(ARGUMENTS) || EXIT_STATUS=$$?; \
	"$(ENV_BIN)/isort" $(ARGUMENTS) --filter-files || EXIT_STATUS=$$?; \
	"$(ENV_BIN)/flake8" $(ARGUMENTS) || EXIT_STATUS=$$?; \
	exit $${EXIT_STATUS}

.PHONY: po
po:
	"$(ENV_BIN)/python" manage.py makemessages --all --no-obsolete -d django --extension html,email,py --ignore '$(ENV_IGNORE)/*' --ignore 'node_modules/adhocracy4/adhocracy4/*'
	"$(ENV_BIN)/python" manage.py makemessages --all --no-obsolete -d djangojs --ignore '$(ENV_IGNORE)/*' --ignore 'node_modules/dsgvo-video-embed/dist/*'
	$(foreach file, $(wildcard locale/*/LC_MESSAGES/django*.po), \
		$(SED) -i 's%#: .*/adhocracy4%#: adhocracy4%' $(file);)
	$(foreach file, $(wildcard locale/*/LC_MESSAGES/django*.po), \
		$(SED) -i 's%#: .*/dsgvo-video-embed/js%#: dsgvo-video-embed/js%' $(file);)
	msgen locale/en_GB/LC_MESSAGES/django.po -o locale/en_GB/LC_MESSAGES/django.po
	msgen locale/en_GB/LC_MESSAGES/djangojs.po -o locale/en_GB/LC_MESSAGES/djangojs.po

.PHONY: mo
mo:
	"$(ENV_BIN)/python" manage.py compilemessages

.PHONY: release
release: export DJANGO_SETTINGS_MODULE ?= meinberlin.config.settings.build
release:
	pnpm install
	pnpm run build:prod
	uv sync --locked --no-default-groups --extra prod
	"$(ENV_BIN)/python" manage.py compilemessages -v0
	"$(ENV_BIN)/python" manage.py collectstatic --noinput -v0

.PHONY: postgres-start
start-postgres:
	sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/pg_ctl start

.PHONY: postgres-stop
stop-postgres:
	sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/pg_ctl stop

.PHONY: postgres-create
create-postgres:
	if [ -d "pgsql" ]; then \
		echo "postgresql has already been initialized"; \
	else \
		sudo install -d -m 774 -o postgres -g $(USER) pgsql; \
		sudo -u postgres /usr/lib/postgresql/12/bin/initdb pgsql; \
		sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/pg_ctl start; \
		sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/createuser -s django; \
		sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/createdb -O django django; \
		sudo -u postgres PGDATA=pgsql PGPORT=5555 /usr/lib/postgresql/12/bin/pg_ctl stop; \
	fi

.PHONY: local-a4
local-a4:
	if [ -d "../adhocracy4" ]; then \
		uv pip install --python "$(ENV_BIN)/python" --reinstall ../adhocracy4; \
		"$(ENV_BIN)/python" manage.py migrate; \
		pnpm link ../adhocracy4; \
	fi

.PHONY: bump-a4
bump-a4:
	uv lock --upgrade-package adhocracy4
	@A4_SHA=$$(grep -oE 'liqd/adhocracy4\.git[^#"]*#[0-9a-f]{40}' uv.lock | head -n1 | sed -E 's/.*#([0-9a-f]{40})$$/\1/'); \
	if [ -z "$$A4_SHA" ]; then echo "Could not resolve adhocracy4 commit from uv.lock" >&2; exit 1; fi; \
	$(SED) -i -E "s#(codeload\.github\.com/liqd/adhocracy4/tar\.gz/)[0-9a-f]{40}#\1$$A4_SHA#g" pnpm-workspace.yaml; \
	grep -q "tar\.gz/$$A4_SHA" pnpm-workspace.yaml || { echo "Failed to approve adhocracy4 build for $$A4_SHA in pnpm-workspace.yaml" >&2; exit 1; }
	pnpm update adhocracy4
	./scripts/a4-check.sh

.PHONY: local-dsgvo
local-dsgvo:
	if [ -d "../dsgvo-video-embed" ]; then \
		pnpm link ../dsgvo-video-embed; \
	fi

.PHONY: celery-worker-start
celery-worker-start:
	"$(ENV_BIN)/celery" --app meinberlin worker --loglevel INFO

.PHONY: celery-worker-status
celery-worker-status:
	"$(ENV_BIN)/celery" --app meinberlin inspect registered

.PHONY: celery-worker-dummy-task
celery-worker-dummy-task:
	"$(ENV_BIN)/celery" --app meinberlin call dummy_task | awk '{print "celery-task-meta-"$$0}' | xargs redis-cli get | python3 -m json.tool

.PHONY: celery-beat
celery-beat:
	"$(ENV_BIN)/celery" --app meinberlin beat --loglevel INFO -S django

.PHONY: review
review:
	./scripts/coderabbit-review.sh branch

.PHONY: review-staged
review-staged:
	./scripts/coderabbit-review.sh staged

# allow positional arguments for other targets (e.g. `make watch 8017`)
%:
	@:
