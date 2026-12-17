"""
# --*-- coding: utf-8 --*--
# Pelican Plugin to integrate Algolia and send data to it
"""

import hashlib
import logging

from algoliasearch.search.client import SearchClientSync

from pelican import signals

logger = logging.getLogger()


def build_record(article):
    """
    Build the Algolia record for an article
    """
    return {
        "title": article.title,
        "slug": article.slug,
        "url": article.url,
        "tags": [tag.name for tag in getattr(article, "tags", [])],
        "content": article.content,
        # algoliasearch 2.x sent the category as str(category). The 4.x client
        # only serializes JSON types, so convert it here to send the same value.
        "category": str(article.category),
        "objectID": hashlib.sha256(str(article.slug).encode("utf-8")).hexdigest(),
    }


def main(generator, writer):
    """
    Main function to configure and send data to Algolia
    """
    logger.debug("Searching for Algolia Credentials")
    ALGOLIA_INDEX_NAME = generator.settings.get("ALGOLIA_INDEX_NAME")
    ALGOLIA_APP_ID = generator.settings.get("ALGOLIA_APP_ID")
    ALGOLIA_ADMIN_API_KEY = generator.settings.get("ALGOLIA_ADMIN_API_KEY")

    if ALGOLIA_ADMIN_API_KEY and ALGOLIA_APP_ID and ALGOLIA_INDEX_NAME:
        logger.debug("Found Algolia credentials, proceeding to indexing...")
        with SearchClientSync(ALGOLIA_APP_ID, ALGOLIA_ADMIN_API_KEY) as client:
            for article in generator.articles:
                print(f"Indexing article: {article.title}")
                logger.debug("Adding Algolia object...")
                client.save_objects(
                    index_name=ALGOLIA_INDEX_NAME, objects=[build_record(article)]
                )
        logger.debug("Indexing complete...")
    else:
        logger.warning("No Algolia Configuration Found: Skipping Algolia update")


def register():
    """
    Register the plugin to Pelican
    """
    # WARNING: ALGOLIA PLUGIN needs to be run after writers finish,
    # Otherwise it conflicts with internal link rewrites.
    # Refer to bug https://github.com/getpelican/pelican-plugins/issues/314
    signals.article_writer_finalized.connect(main)
