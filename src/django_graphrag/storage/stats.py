from django_graphrag.models import Stats


def dump_stats_json(stats: dict) -> Stats:
    return Stats.create(stats)


def update_stats_json(row: Stats, stats: dict):
    row.update(stats)
