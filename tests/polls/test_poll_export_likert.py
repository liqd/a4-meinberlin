import pytest
from django.utils import translation

from adhocracy4.test.factories import polls as poll_factories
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
        assert sorted(values) == [0, 1, 1, 1, 4, 4]

        summary = export_view.get_likert_summary_rows()
    assert summary[0] == ["Ich mag diese Umfrage", "", "", ""]
    assert summary[1] == ["Scale point", "Count", "Share", ""]
    assert summary[2] == [1, 3, "60.0 %", ""]
    assert summary[3] == [2, 0, "0.0 %", ""]
    assert summary[4] == [3, 0, "0.0 %", ""]
    assert summary[5] == [4, 2, "40.0 %", ""]
    assert summary[6] == [5, 0, "0.0 %", ""]
    assert summary[7] == [0, 1, "16.7 %", ""]
    assert summary[8] == ["Answered", 6, "", ""]
