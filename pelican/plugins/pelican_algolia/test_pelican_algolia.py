import hashlib
import json
from types import SimpleNamespace

from pelican.settings import DEFAULT_CONFIG
from pelican.urlwrappers import Category, Tag

from .pelican_algolia import build_record


def make_article(**extra):
    return SimpleNamespace(
        title="Hello Algolia",
        slug="hello-algolia",
        url="hello-algolia.html",
        content="<p>Body</p>",
        category=Category("Python", DEFAULT_CONFIG),
        **extra,
    )


def test_build_record():
    article = make_article(
        tags=[Tag("pelican", DEFAULT_CONFIG), Tag("search", DEFAULT_CONFIG)]
    )

    record = build_record(article)

    assert record == {
        "title": "Hello Algolia",
        "slug": "hello-algolia",
        "url": "hello-algolia.html",
        "tags": ["pelican", "search"],
        "content": "<p>Body</p>",
        "category": "Python",
        "objectID": hashlib.sha256(b"hello-algolia").hexdigest(),
    }
    # The record is sent as JSON, so every value must be a JSON type.
    assert json.loads(json.dumps(record)) == record


def test_build_record_without_tags():
    assert build_record(make_article())["tags"] == []
