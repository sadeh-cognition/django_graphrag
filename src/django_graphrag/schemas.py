from ninja import Schema


class IndexRequest(Schema):
    document_id: str
    content: str


class IndexResponse(Schema):
    status: str
    message: str
    document_id: str
