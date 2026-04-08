from django_graphrag.models import Context


def dump_context_json(context: dict) -> Context:
    return Context.create(context)


def update_context_json(row: Context, context: dict):
    row.update(context)
