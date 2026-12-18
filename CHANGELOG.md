CHANGELOG
=========

3.0.1 - 2026-12-18
------------------

Documentation and packaging fixes. The plugin code is unchanged and there
are no configuration changes.

- README: the search box example now uses algoliasearch v5 and
  `@algolia/autocomplete-js` v1, loaded with Subresource Integrity hashes.
- README: the plugin needs the Write API key, or a key with the `addObject`
  permission, not the Admin API key.
- README: the minimum Pelican version is 4.7.
- Package metadata now requires Pelican 4.7 or later (`pelican>=4.7`).
  Pelican 4.5 and 4.6 fail to import on a fresh install with Python 3.11
  or later.
- CI now runs the tests and linters on Python 3.11 and 3.13.
- Updated the development tools.

3.0.0 - 2026-12-17
------------------

Breaking: ported the plugin to the current Algolia Python client.

- Requires `algoliasearch` 4.x (`>=4.4.0,<5.0`). Version 2.2.0 allowed any
  `algoliasearch>=2.6.0`, so a fresh install picked up 4.x, which no longer
  has `algoliasearch.search_client`, and the plugin failed to import.
- Requires Python 3.11 or later, the minimum supported by current Pelican.
- No configuration changes: the same settings, the same record fields and
  the same `objectID` (SHA-256 of the article slug).

2.2.0 - 2021-11-05
------------------

Added documentation on creating search bars

2.1.0 - 2021-11-04
------------------

A working prototype

1.0.0 - 2021-11-04
------------------

First Stable Release of Pelican Algolia Plugin

0.0.2 - 2021-11-04
------------------

First Release

0.0.1 - 2021-11-04
------------------

First Release

2.0.10 - 2021-11-04
-------------------

Add function to update version strings in multiple files.

2.0.9 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.8 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.7 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.6 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.5 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.4 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.3 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.2 - 2021-11-04
------------------

Add function to update version strings in multiple files.

2.0.1 - 2021-11-04
------------------

Still testing if this is working

2.0.0 - 2021-11-04
------------------

Plugin to use Algolia search with Pelican

