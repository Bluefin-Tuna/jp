from dataclasses import dataclass, field

import arxiv

from jplus.preferences import build_arxiv_query


@dataclass(frozen=True)
class ClientConfig:
    page_size: int = 100
    delay_seconds: float = 3.0
    num_retries: int = 3


@dataclass(frozen=True)
class SearchConfig:
    query: str = field(default_factory=build_arxiv_query)
    max_results: int = 50
    sort_by: arxiv.SortCriterion = field(
        default=arxiv.SortCriterion.SubmittedDate
    )


def create_client(config: ClientConfig = ClientConfig()) -> arxiv.Client:
    return arxiv.Client(
        page_size=config.page_size,
        delay_seconds=config.delay_seconds,
        num_retries=config.num_retries,
    )


def create_search(config: SearchConfig = SearchConfig()) -> arxiv.Search:
    return arxiv.Search(
        query=config.query,
        max_results=config.max_results,
        sort_by=config.sort_by,
    )


def scrape(
    client_config: ClientConfig = ClientConfig(),
    search_config: SearchConfig = SearchConfig(),
) -> list[arxiv.Result]:
    client = create_client(client_config)
    search = create_search(search_config)
    return list(client.results(search))
