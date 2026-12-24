from csp.constants import NONCE
from csp.constants import UNSAFE_INLINE

from meinberlin.config.settings.base import add_csp_nonce_to_policies


def test_csp_nonce_skips_directives_with_unsafe_inline():
    settings_globals = {
        "CONTENT_SECURITY_POLICY": {
            "DIRECTIVES": {
                "script-src-elem": ["'self'", UNSAFE_INLINE],
                "style-src-elem": ["'self'", UNSAFE_INLINE],
            }
        }
    }

    add_csp_nonce_to_policies(settings_globals)

    directives = settings_globals["CONTENT_SECURITY_POLICY"]["DIRECTIVES"]
    assert directives["script-src-elem"] == ["'self'", UNSAFE_INLINE]
    assert directives["style-src-elem"] == ["'self'", UNSAFE_INLINE]


def test_csp_nonce_is_added_to_style_src_elem_without_unsafe_inline():
    settings_globals = {
        "CONTENT_SECURITY_POLICY": {
            "DIRECTIVES": {
                "style-src-elem": ["'self'"],
            }
        }
    }

    add_csp_nonce_to_policies(settings_globals)

    directives = settings_globals["CONTENT_SECURITY_POLICY"]["DIRECTIVES"]
    assert NONCE in directives["style-src-elem"]
    assert NONCE in directives["script-src-elem"]


def test_missing_elem_directives_inherit_base_directive():
    settings_globals = {
        "CONTENT_SECURITY_POLICY": {
            "DIRECTIVES": {
                "script-src": ["'self'", "https://stats.liqd.net"],
                "style-src": ["'self'", UNSAFE_INLINE, "https://berlin.de"],
            }
        }
    }

    add_csp_nonce_to_policies(settings_globals)

    directives = settings_globals["CONTENT_SECURITY_POLICY"]["DIRECTIVES"]
    assert directives["script-src-elem"] == [
        "'self'",
        "https://stats.liqd.net",
        NONCE,
    ]
    assert directives["style-src-elem"] == [
        "'self'",
        UNSAFE_INLINE,
        "https://berlin.de",
    ]


def test_missing_elem_directives_fall_back_to_default_src():
    settings_globals = {
        "CONTENT_SECURITY_POLICY": {
            "DIRECTIVES": {
                "default-src": ["'self'", "https://cdn.example.org"],
            }
        }
    }

    add_csp_nonce_to_policies(settings_globals)

    directives = settings_globals["CONTENT_SECURITY_POLICY"]["DIRECTIVES"]
    assert directives["script-src-elem"] == [
        "'self'",
        "https://cdn.example.org",
        NONCE,
    ]
    assert directives["style-src-elem"] == [
        "'self'",
        "https://cdn.example.org",
        NONCE,
    ]


def test_string_directive_is_normalized_and_helper_is_idempotent():
    settings_globals = {
        "CONTENT_SECURITY_POLICY_REPORT_ONLY": {
            "DIRECTIVES": {
                "style-src-elem": "'self' https://berlin.de",
            }
        }
    }

    add_csp_nonce_to_policies(settings_globals)
    add_csp_nonce_to_policies(settings_globals)

    directives = settings_globals["CONTENT_SECURITY_POLICY_REPORT_ONLY"]["DIRECTIVES"]
    assert directives["style-src-elem"] == [
        "'self' https://berlin.de",
        NONCE,
    ]
    assert directives["script-src-elem"].count(NONCE) == 1
