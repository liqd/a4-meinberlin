#!/bin/bash

ENV_DIR="${UV_PROJECT_ENVIRONMENT:-${VIRTUAL_ENV:-.venv}}"
case "$ENV_DIR" in
    /*) ;;
    *) ENV_DIR="$(pwd)/$ENV_DIR" ;;
esac

if [ ! -x "$ENV_DIR/bin/python3" ]
then
    printf "no virtual env at %s, did you run make install?\n" "$ENV_DIR";
else
    "$ENV_DIR/bin/python3" manage.py dumpdata a4administrative_districts > fixtures/administrative_districts.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4categories > fixtures/categories.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4labels > fixtures/labels.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4maps > fixtures/maps.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4modules > fixtures/modules.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4phases > fixtures/phases.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4polls > fixtures/polls.json
    "$ENV_DIR/bin/python3" manage.py dumpdata a4projects > fixtures/projects.json
    "$ENV_DIR/bin/python3" manage.py dumpdata account > fixtures/accounts.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_documents > fixtures/documents.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_livequestions > fixtures/live_questions.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_maps > fixtures/mb_maps.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_maptopicprio > fixtures/maptopicprop.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_moderationtasks > fixtures/moderationtasks.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_organisations > fixtures/organisations.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_topicprio > fixtures/topicprio.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_users > fixtures/users.json
    "$ENV_DIR/bin/python3" manage.py dumpdata meinberlin_votes > fixtures/votes.json
fi
