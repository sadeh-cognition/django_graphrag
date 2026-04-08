from django_graphrag.schemas import IndexRequest, IndexResponse


def index_document(request_data: IndexRequest) -> IndexResponse:
    return IndexResponse(
        status="accepted",
        message="Placeholder indexing implementation.",
        document_id=request_data.document_id,
    )
