from django_graphrag.schemas import IndexRequest, IndexResponse


def test_stats_model_persists_json_and_timestamps(db) -> None:
    from django_graphrag.models import Stats

    stats = Stats.objects.create(data={"documents": 3, "status": "ready"})

    assert isinstance(stats.id, int)
    assert stats.data == {"documents": 3, "status": "ready"}
    assert stats.created_at is not None
    assert stats.updated_at is not None


def test_context_model_persists_json_and_timestamps(db) -> None:
    from django_graphrag.models import Context

    context = Context.objects.create(data={"session": "abc", "tokens": 42})

    assert isinstance(context.id, int)
    assert context.data == {"session": "abc", "tokens": 42}
    assert context.created_at is not None
    assert context.updated_at is not None


def test_post_index_returns_placeholder_response(api_client) -> None:
    payload = IndexRequest(document_id="doc-123", content="Example content")

    response = api_client.post("/index", json=payload.model_dump())

    assert response.status_code == 200

    parsed = IndexResponse.model_validate(response.json())
    assert parsed.status == "accepted"
    assert parsed.message == "Placeholder indexing implementation."
    assert parsed.document_id == payload.document_id
