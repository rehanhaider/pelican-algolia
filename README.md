Algolia Search: A Plugin for Pelican
====================================================

[![Build Status](https://img.shields.io/github/actions/workflow/status/rehanhaider/pelican-algolia/main.yml?branch=main)](https://github.com/rehanhaider/pelican-algolia/actions)
[![PyPI Version](https://img.shields.io/pypi/v/pelican-algolia)](https://pypi.org/project/pelican-algolia/)
![License](https://img.shields.io/pypi/l/pelican-algolia?color=blue)
![PyPI - Downloads](https://img.shields.io/pypi/dm/pelican-algolia)

Installation
------------

This plugin can be installed via:

    python -m pip install pelican-algolia

Version 3.0.0 and later need:

* Python 3.11 or later
* Pelican 4.7 or later
* the Algolia Python client `algoliasearch` 4.x, which pip installs with the plugin

### Upgrading from 2.x

Version 2.2.0 was written for `algoliasearch` 2.x but allowed any newer version. A fresh install of 2.2.0 now gets `algoliasearch` 4.x and fails with `ModuleNotFoundError: No module named 'algoliasearch.search_client'`. Upgrade to 3.0.0:

    python -m pip install --upgrade pelican-algolia

No configuration changes are needed. Records keep the same fields and the same `objectID`, so existing records are updated in place.

Prerequisites
-------------
1. Create an [Algolia](https://www.algolia.com/) account and a new application
2. Create an index in that application. Its name will be your `ALGOLIA_INDEX_NAME`
3. Open the [API Keys](https://dashboard.algolia.com/account/api-keys) page in the Algolia dashboard and copy your:
    * **Application ID**, this will be `ALGOLIA_APP_ID`
    * **Search API key** (search-only), this will be `ALGOLIA_SEARCH_API_KEY`
    * **Write API key**, this will be `ALGOLIA_ADMIN_API_KEY`

The setting is called `ALGOLIA_ADMIN_API_KEY`, but the plugin only adds and updates records, so it does not need your Admin API key. Use the Write API key, or an API key with the `addObject` permission. The Admin API key works too, but it can do far more than the plugin needs.

Usage
-----
**Step 1**: Enable the plugin. Pelican loads every plugin installed under `pelican.plugins` automatically, as long as you have not set `PLUGINS`. If your `pelicanconf.py` already has a `PLUGINS` list, add the plugin to it:
```python
PLUGINS = [
    # ...your other plugins
    "pelican_algolia",
]
```

**Step 2**: Set the following configuration in `pelicanconf.py`
```python
# Algolia Publish Data
ALGOLIA_APP_ID = "<Your Algolia App ID>"
ALGOLIA_SEARCH_API_KEY = "<Your Search-only API Key>"
ALGOLIA_INDEX_NAME = "<Your Algolia index name>"
```
The plugin itself does not read `ALGOLIA_SEARCH_API_KEY`. Your templates use it to build the search box below. The search-only key is meant to be public, so it is fine for it to end up in your HTML.

**Step 3**: Set `ALGOLIA_ADMIN_API_KEY` as an environment variable, and read it in your `publishconf.py` (or `pelicanconf.py` if you're not using `publishconf.py` for publish settings)
```python
import os
ALGOLIA_ADMIN_API_KEY = os.environ.get("ALGOLIA_ADMIN_API_KEY")
```
A write or admin API key can change and delete your Algolia records. **Never hard-code it or commit it to your repository.**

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

Building a search box
---------------------
The plugin only sends records to Algolia. To search them on your site, add a search box to your theme. The example below uses the search-only "lite" client from [algoliasearch v5][] and [Autocomplete v1][] (`@algolia/autocomplete-js`), loaded from jsDelivr with Subresource Integrity hashes. It is described in more detail [here][], and the [Algolia documentation][Algolia] covers other kinds of search UI.

**1. Search box container.** Autocomplete creates the search input itself, so your page only needs an empty container where the search box should appear, e.g. in the navigation bar of your `base.html` template:
```html
<div id="algolia-search"></div>
```

**2. Stylesheet (optional).** Autocomplete's default look comes from its classic theme. Add it to the `<head>` of your `base.html`, or leave it out and style the `aa-*` classes yourself:
```html
<link
    rel="stylesheet"
    href="https://cdn.jsdelivr.net/npm/@algolia/autocomplete-theme-classic@1.19.15/dist/theme.min.css"
    integrity="sha256-JvuLSy2zojwzTjrmj82oyE0NftOBr1ew3X8QECTmbu8="
    crossorigin="anonymous"
/>
```

**3. JavaScript.** Place this at the bottom of your `base.html` template, just before the closing `</body>` tag. If you used a different `id` for the container, change `container: "#algolia-search"` to match it. The `{{ ... }}` placeholders are Jinja: Pelican passes your settings to the templates, so the values are filled in when the site is generated.
```html
<!-- Include the Algolia search-only client (v5) and Autocomplete (v1) -->
<script
    src="https://cdn.jsdelivr.net/npm/algoliasearch@5.68.0/dist/lite/builds/browser.umd.js"
    integrity="sha256-Icve1tDbVqFcH/wwZJ+YdK7hiZRdozIP3h5Wc9WpbYE="
    crossorigin="anonymous"
></script>
<script
    src="https://cdn.jsdelivr.net/npm/@algolia/autocomplete-js@1.19.15/dist/umd/index.production.js"
    integrity="sha256-wCUzltc89hnVE6J520uf9PGJ6LYg1iH9UN9O/E9UYEw="
    crossorigin="anonymous"
></script>
<!-- Initialize the autocomplete search box -->
<script>
    const { liteClient: algoliasearch } = window["algoliasearch/lite"];
    const { autocomplete, getAlgoliaResults } = window["@algolia/autocomplete-js"];

    const searchClient = algoliasearch("{{ ALGOLIA_APP_ID }}", "{{ ALGOLIA_SEARCH_API_KEY }}");

    // The plugin stores each article's URL relative to the site
    const articleUrl = (item) => "{{ SITEURL }}/" + item.url.replace(/^\/+/, "");

    autocomplete({
        // must match the id of the container
        container: "#algolia-search",
        placeholder: "Search ...",
        getSources({ query }) {
            return [
                {
                    sourceId: "articles",
                    getItems() {
                        return getAlgoliaResults({
                            searchClient,
                            queries: [
                                {
                                    indexName: "{{ ALGOLIA_INDEX_NAME }}",
                                    params: { query, hitsPerPage: 10 },
                                },
                            ],
                        });
                    },
                    // lets the Enter key open the selected article
                    getItemUrl({ item }) {
                        return articleUrl(item);
                    },
                    templates: {
                        item({ item, components, html }) {
                            return html`<a class="aa-ItemLink" href="${articleUrl(item)}">
                                <div class="aa-ItemContent">
                                    <div class="aa-ItemTitle">${components.Highlight({ hit: item, attribute: "title" })}</div>
                                </div>
                            </a>`;
                        },
                        noResults() {
                            return "No results found.";
                        },
                    },
                },
            ];
        },
    });
</script>
```

Regenerate your site and type in the search box. You should see the titles of matching articles, with the matched words highlighted, and clicking one (or selecting it and pressing Enter) opens the article.

[Algolia]: https://www.algolia.com/doc/guides/building-search-ui/getting-started/js/
[algoliasearch v5]: https://www.algolia.com/doc/libraries/sdk/install
[Autocomplete v1]: https://www.algolia.com/doc/ui-libraries/autocomplete/introduction/what-is-autocomplete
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
