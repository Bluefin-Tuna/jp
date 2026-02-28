from datetime import datetime

import arxiv
from neomodel import (
    BooleanProperty,
    DateTimeProperty,
    RelationshipTo,
    StringProperty,
    StructuredNode,
    StructuredRel,
)


class InCategory(StructuredRel):
    is_primary = BooleanProperty(default=False)


class Paper(StructuredNode):
    arxiv_id = StringProperty(unique_index=True, required=True)
    entry_id = StringProperty(required=True)
    title = StringProperty(required=True)
    summary = StringProperty(required=True)
    published = DateTimeProperty(required=True)
    updated = DateTimeProperty(required=True)
    primary_category = StringProperty(required=True)
    comment = StringProperty()
    journal_ref = StringProperty()
    doi = StringProperty()
    pdf_url = StringProperty()

    authors = RelationshipTo("Author", "AUTHORED_BY")
    categories_rel = RelationshipTo("Category", "IN_CATEGORY", model=InCategory)


class Author(StructuredNode):
    name = StringProperty(unique_index=True, required=True)


class Category(StructuredNode):
    name = StringProperty(unique_index=True, required=True)


def paper_dict_from_result(result: arxiv.Result) -> dict:
    return {
        "arxiv_id": result.get_short_id(),
        "entry_id": result.entry_id,
        "title": result.title,
        "summary": result.summary,
        "published": result.published,
        "updated": result.updated,
        "primary_category": result.primary_category,
        "comment": result.comment or "",
        "journal_ref": result.journal_ref or "",
        "doi": result.doi or "",
        "pdf_url": result.pdf_url or "",
    }
