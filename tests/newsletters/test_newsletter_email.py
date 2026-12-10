from meinberlin.apps.newsletters.emails import NewsletterEmail
from meinberlin.apps.newsletters.models import Newsletter


def test_newsletter_reply_to_includes_sender_name():
    newsletter = Newsletter(sender_name="Jane Doe", sender="jane@example.org")
    email = NewsletterEmail()
    email.object = newsletter

    assert email.get_reply_to() == ["Jane Doe <jane@example.org>"]


def test_newsletter_reply_to_without_sender_name():
    newsletter = Newsletter(sender_name="", sender="jane@example.org")
    email = NewsletterEmail()
    email.object = newsletter

    assert email.get_reply_to() == ["jane@example.org"]


def test_newsletter_reply_to_without_sender():
    newsletter = Newsletter(sender_name="Jane Doe", sender="")
    email = NewsletterEmail()
    email.object = newsletter

    assert email.get_reply_to() == []


def test_newsletter_reply_to_strips_line_breaks_from_sender_name():
    newsletter = Newsletter(
        sender_name="Jane\r\nBcc: evil@example.org", sender="jane@example.org"
    )
    email = NewsletterEmail()
    email.object = newsletter

    reply_to = email.get_reply_to()
    assert reply_to == ['"Jane Bcc: evil@example.org" <jane@example.org>']
    assert not any("\r" in value or "\n" in value for value in reply_to)


def test_newsletter_reply_to_with_only_line_breaks_as_sender_name():
    newsletter = Newsletter(sender_name="\r\n", sender="jane@example.org")
    email = NewsletterEmail()
    email.object = newsletter

    assert email.get_reply_to() == ["jane@example.org"]


def test_newsletter_reply_to_converts_idn_domain_to_punycode():
    newsletter = Newsletter(sender_name="Jane Doe", sender="jane@bücher.de")
    email = NewsletterEmail()
    email.object = newsletter

    assert email.get_reply_to() == ["Jane Doe <jane@xn--bcher-kva.de>"]
