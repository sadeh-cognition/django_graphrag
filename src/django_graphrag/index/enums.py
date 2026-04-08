from enum import Enum
from typing import Union


class IndexingMethod(str, Enum):
    """Enum for the type of indexing to perform."""

    Standard = "standard"
    """Traditional GraphRAG indexing, with all graph construction and summarization performed by a language model."""
    Fast = "fast"
    """Fast indexing, using NLP for graph construction and language model for summarization."""
    StandardUpdate = "standard-update"
    """Incremental update with standard indexing."""
    FastUpdate = "fast-update"
    """Incremental update with fast indexing."""

    @staticmethod
    def get_method(method: Union["IndexingMethod", str], is_update_run: bool) -> str:
        m = method.value if isinstance(method, IndexingMethod) else method
        if m in {IndexingMethod.StandardUpdate.value, IndexingMethod.FastUpdate.value}:
            return m
        return f"{m}-update" if is_update_run else m
