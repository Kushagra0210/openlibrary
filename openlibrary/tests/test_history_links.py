from datetime import datetime

import pytest
import web

from openlibrary.i18n import ungettext


@pytest.mark.parametrize("key", ["/volunteer.en", "/volunteer.es"])
def test_history_links_use_rendered_translation(render_template, request_context_fixture, monkeypatch, key):
    request_context_fixture(lang=key.split(".")[-1])
    monkeypatch.setitem(web.ctx, "path", "/volunteer")
    monkeypatch.setitem(web.ctx, "user", None)
    monkeypatch.setitem(web.template.Template.globals, "ungettext", ungettext)
    revision = web.storage(key=key, revision=1, created=datetime(2024, 1, 1), author=None, ip=None, comment="")
    page = web.storage(key=key, url=None, get_history_preview=lambda: web.storage(recent=[], initial=[revision]))

    html = render_template("lib/history", page)

    assert f'href="{key}?m=history"' in html
    assert f'href="{key}?v=1"' in html
