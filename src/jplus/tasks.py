import logging

from jplus.broker import broker
from jplus.relevance import filter_papers
from jplus.scraper import scrape
from jplus.storage import create_store

logger = logging.getLogger(__name__)

# Sun, Mon, Tue, Wed, Thu at 8 PM Eastern
CRON_EXPR = "0 20 * * 0,1,2,3,4"
CRON_TZ = "America/New_York"


@broker.task(schedule=[{"cron": CRON_EXPR, "cron_offset": CRON_TZ}])
async def scrape_arxiv() -> None:
    results = scrape()
    interesting = filter_papers(results)

    store = create_store()
    new_count, updated_count = store.upsert(interesting)

    logger.info(
        "arXiv sync: %d fetched, %d interesting (%d new, %d updated)",
        len(results),
        len(interesting),
        new_count,
        updated_count,
    )
    for r in interesting:
        logger.info("%s | %s", r.get_short_id(), r.title)
