from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class StepMetrics:
    """Metrics collected for a single indexing step."""

    overall: float
    """Wall-clock time in seconds."""

    peak_memory_bytes: int
    """Peak memory usage during workflow execution (tracemalloc)."""

    memory_delta_bytes: int
    """Net memory change after workflow completion (tracemalloc)."""

    tracemalloc_overhead_bytes: int
    """Memory used by tracemalloc itself for tracking allocations."""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class PipelineRunStats:
    """Indexing run stats."""

    total_runtime: float = field(default=0)
    """Float representing the total runtime."""

    num_documents: int = field(default=0)
    """Number of documents."""
    update_documents: int = field(default=0)
    """Number of update documents."""

    input_load_time: float = field(default=0)
    """Float representing the input load time."""

    steps: dict[str, StepMetrics] = field(default_factory=dict)
    """Metrics for each indexing step."""

    def to_dict(self) -> dict:
        return asdict(self)


PipelineState = dict[Any, Any]


@dataclass
class PipelineRunContext:
    """Provides the context for the current pipeline run."""

    stats: PipelineRunStats
    state: PipelineState
    "Arbitrary property bag for runtime state, persistent pre-computes, or experimental features."

    def to_dict(self) -> dict:
        return asdict(self)
