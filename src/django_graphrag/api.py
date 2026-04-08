from ninja import NinjaAPI, Router

from django_graphrag.schemas import IndexRequest, IndexResponse
from django_graphrag.services import index_document

router = Router(tags=["index"])


@router.post("/index", response=IndexResponse)
def index_endpoint(request, payload: IndexRequest) -> IndexResponse:
    return index_document(payload)


def mount_index_routes(api: NinjaAPI, prefix: str = "") -> None:
    api.add_router(prefix, router)
