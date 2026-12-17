Algolia Search: A Plugin for Pelican
====================================================

[![Build Status](https://img.shields.io/github/workflow/status/rehanhaider/pelican-algolia/build)](https://github.com/rehanhaider/pelican-algolia/actions)
[![PyPI Version](https://img.shields.io/pypi/v/pelican-algolia)](https://pypi.org/project/pelican-algolia/)
![License](https://img.shields.io/pypi/l/pelican-algolia?color=blue)
![PyPI - Downloads](https://img.shields.io/pypi/dm/pelican-algolia)

Installation
------------

This plugin can be installed via:

    python -m pip install pelican-algolia

Version 3.0.0 and later need:

* Python 3.11 or later
* Pelican 4.5 or later
* the Algolia Python client `algoliasearch` 4.x, which pip installs with the plugin

### Upgrading from 2.x

Version 2.2.0 was written for `algoliasearch` 2.x but allowed any newer version. A fresh install of 2.2.0 now gets `algoliasearch` 4.x and fails with `ModuleNotFoundError: No module named 'algoliasearch.search_client'`. Upgrade to 3.0.0:

    python -m pip install --upgrade pelican-algolia

No configuration changes are needed. Records keep the same fields and the same `objectID`, so existing records are updated in place.

Prerequisites
-------------
1. Create an [Algolia](https://www.algolia.com/) account
2. On Algolia website, create a new application
3. Create a new Index (or Indices) in you Algolia app. This will be `ALGOLIA_INDEX_NAME`
4. Import you records, if asked select **Use the API** option
5. Go to Settings -> API Keys -> Your API Keys and copy your 
    * Application ID, this will be `ALGOLIA_APP_ID`
    * Admin API Key (**DO NOT HARD CODE THIS IN YOUR PROGRAM**). This will be `ALGOLIA_ADMIN_API_KEY`
    * Algolia Search-Only API Key. This will be `ALGOLIA_SEARCH_API_KEY`

Usage
-----
**Step 1**: Set the following configuration in `pelicanconf.py`
```python
# Algolia Publish Data
ALGOLIA_APP_ID = "<Your Algolia App ID>"
ALGOLIA_SEARCH_API_KEY = "<Your Search-only Api Key>"
ALGOLIA_INDEX_NAME = "<You Algolia App Index name>"
```
**Step 2**: Set the `ALGOLIA_ADMIN_API_KEY` as an environmatal variable on path

**Step 3**: Import `ALGOLIA_ADMIN_API_KEY` in your `publishconf.py` (or `pelicanconf.py` if you're not using `publishconf.py` for publish settings)
```python
import os
ALGOLIA_ADMIN_API_KEY = os.environ.get("ALGOLIA_ADMIN_API_KEY")
```

When `ALGOLIA_APP_ID`, `ALGOLIA_ADMIN_API_KEY` and `ALGOLIA_INDEX_NAME` are all set, the plugin sends one record per article to the index after Pelican writes the articles. If any of them is missing, it logs a warning and skips indexing.

Each record has these fields:

| Field      | Value                                   |
| ---------- | --------------------------------------- |
| `objectID` | SHA-256 hash of the article slug        |
| `title`    | article title                           |
| `slug`     | article slug                            |
| `url`      | article URL, relative to the site       |
| `content`  | article content as HTML                 |
| `category` | category name                           |
| `tags`     | list of tag names                       |

Building Search bars
---------------------
You can read through [Algolia] documentation on how to build InstaSearch experience, or use a legacy version of search bar (example below) described in detail [here].

[Algolia]: https://www.algolia.com/doc/guides/building-search-ui/getting-started/js/
[here]: https://cloudbytes.dev/snippets/launching-pelican-algolia-plugin-for-pelican

Contributing
------------

Contributions are welcome and much appreciated. Every little bit helps. You can contribute by improving the documentation, adding missing features, and fixing bugs. You can also help out by reviewing and commenting on [existing issues][].

To start contributing to this plugin, review the [Contributing to Pelican][] documentation, beginning with the **Contributing Code** section.

[existing issues]: https://github.com/rehanhaider/pelican-algolia/issues
[Contributing to Pelican]: https://docs.getpelican.com/en/latest/contribute.html

License
-------

This project is licensed under the AGPL-3.0 license.
