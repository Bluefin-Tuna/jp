import arxiv
from neomodel import db, get_config

from jplus.models import Author, Category, Paper, paper_dict_from_result

DEFAULT_URL = "bolt://neo4j:password@localhost:7687"


class GraphStore:
    def __init__(self, database_url: str = DEFAULT_URL) -> None:
        config = get_config()
        if config.database_url != database_url:
            config.update(database_url=database_url)

    def upsert(self, results: list[arxiv.Result]) -> tuple[int, int]:
        """Upsert papers and their authors/categories. Returns (new_count, updated_count)."""
        if not results:
            return 0, 0

        ids = [r.get_short_id() for r in results]
        existing = {
            p.arxiv_id
            for p in Paper.nodes.filter(arxiv_id__in=ids)
        }
        new_count = sum(1 for i in ids if i not in existing)

        with db.transaction:
            for result in results:
                data = paper_dict_from_result(result)
                papers = Paper.create_or_update(data, merge_by={"keys": ["arxiv_id"]})
                paper = papers[0]

                paper.authors.disconnect_all()
                paper.categories_rel.disconnect_all()

                for author_name in (a.name for a in result.authors):
                    authors = Author.create_or_update({"name": author_name})
                    paper.authors.connect(authors[0])

                for cat in result.categories:
                    categories = Category.create_or_update({"name": cat})
                    paper.categories_rel.connect(
                        categories[0],
                        {"is_primary": cat == result.primary_category},
                    )

        return new_count, len(results) - new_count


def create_store(database_url: str = DEFAULT_URL) -> GraphStore:
    return GraphStore(database_url=database_url)
