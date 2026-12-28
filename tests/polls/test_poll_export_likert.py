import io

import openpyxl
import pytest
from django.urls import reverse
from django.utils import translation

from adhocracy4.polls.phases import VotingPhase
from adhocracy4.test.factories import polls as poll_factories
from adhocracy4.test.helpers import setup_phase
from meinberlin.apps.polls.exports import PollExportView

LIKERT_LABELS = [
    "Stimme überhaupt nicht zu",
    "Stimme eher nicht zu",
    "Weder noch",
    "Stimme eher zu",
    "Stimme voll und ganz zu",
]


@pytest.mark.django_db
def test_poll_export_is_human_readable_and_includes_likert_summary(user_factory):
    poll = poll_factories.PollFactory()
    question = poll_factories.LikertQuestionFactory(
        poll=poll, label="Ich mag diese Umfrage"
    )
    choices = [
        poll_factories.LikertChoiceFactory(question=question, label=label, weight=index)
        for index, label in enumerate(LIKERT_LABELS)
    ]
    no_answer = poll_factories.LikertNoAnswerChoiceFactory(
        question=question, label="Keine Angabe", weight=5
    )

    for _ in range(3):
        poll_factories.VoteFactory(choice=choices[0], creator=user_factory())
    for _ in range(2):
        poll_factories.VoteFactory(choice=choices[3], creator=user_factory())
    poll_factories.VoteFactory(choice=no_answer, creator=user_factory())

    export_view = PollExportView(kwargs={"module": poll.module})
    export_view._init_export_data()

    with translation.override("en"):
        assert export_view.get_header() == ["Respondent", "Ich mag diese Umfrage"]

        rows = list(export_view.export_rows())
        values = [row[1] for row in rows]
        assert values.count(1) == 3
        assert values.count(4) == 2
        assert values.count("No answer") == 1

        summary = export_view.get_likert_summary_rows()
    assert summary[0] == ["Ich mag diese Umfrage", "", "", ""]
    assert summary[1] == [
        "Scale point",
        "Count",
        "Share of scale answers",
        "Share of all answers",
    ]
    assert summary[2] == [1, 3, "60.0 %", ""]
    assert summary[3] == [2, 0, "0.0 %", ""]
    assert summary[4] == [3, 0, "0.0 %", ""]
    assert summary[5] == [4, 2, "40.0 %", ""]
    assert summary[6] == [5, 0, "0.0 %", ""]
    assert summary[7] == ["No answer", 1, "", "16.7 %"]
    assert summary[8] == ["Answered", 6, "", ""]


@pytest.mark.django_db
def test_poll_export_response_contains_likert_summary_sheet(
    client,
    phase_factory,
    poll_factory,
    user_factory,
):
    phase, module, project, poll = setup_phase(phase_factory, poll_factory, VotingPhase)
    question = poll_factories.LikertQuestionFactory(
        poll=poll, label="Ich mag diese Umfrage"
    )
    choices = [
        poll_factories.LikertChoiceFactory(question=question, label=label, weight=index)
        for index, label in enumerate(LIKERT_LABELS)
    ]
    no_answer = poll_factories.LikertNoAnswerChoiceFactory(
        question=question, label="Keine Angabe", weight=5
    )

    for _ in range(3):
        poll_factories.VoteFactory(choice=choices[0], creator=user_factory())
    for _ in range(2):
        poll_factories.VoteFactory(choice=choices[3], creator=user_factory())
    poll_factories.VoteFactory(choice=no_answer, creator=user_factory())

    initiator = user_factory()
    project.organisation.initiators.add(initiator)
    client.login(username=initiator, password="password")

    url = reverse("a4dashboard:poll-export", kwargs={"module_slug": module.slug})
    with translation.override("en"):
        response = client.get(url)

        assert response.status_code == 200
        workbook = openpyxl.load_workbook(io.BytesIO(response.content), data_only=True)
        assert "Likert summary" in workbook.sheetnames

        worksheet = workbook["Likert summary"]
        assert worksheet["A1"].value == "Ich mag diese Umfrage"
        assert [
            worksheet["A2"].value,
            worksheet["B2"].value,
            worksheet["C2"].value,
            worksheet["D2"].value,
        ] == [
            "Scale point",
            "Count",
            "Share of scale answers",
            "Share of all answers",
        ]
        assert [
            worksheet["A3"].value,
            worksheet["B3"].value,
            worksheet["C3"].value,
        ] == [
            1,
            3,
            "60.0 %",
        ]
        assert [
            worksheet["A6"].value,
            worksheet["B6"].value,
            worksheet["C6"].value,
        ] == [
            4,
            2,
            "40.0 %",
        ]
        assert [
            worksheet["A8"].value,
            worksheet["B8"].value,
            worksheet["D8"].value,
        ] == [
            "No answer",
            1,
            "16.7 %",
        ]
        assert [worksheet["A9"].value, worksheet["B9"].value] == ["Answered", 6]
