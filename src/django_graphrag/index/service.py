import time
from typing import Any

from loguru import logger

from .enums import IndexingMethod
from django_graphrag.storage.stats import dump_stats_json, update_stats_json
from django_graphrag.storage.context import dump_context_json, update_context_json
from django_graphrag.context.context import PipelineRunContext, PipelineRunStats


def build_index(
    input_text: str,
    method: IndexingMethod | str = IndexingMethod.Standard,
    is_update_run: bool = False,
    additional_context: dict[str, Any] | None = None,
):
    """Run the built-in indexing sequence with the given configuration.

    Returns
    -------
    list[PipelineRunResult]
        The list of indexing step results
    """

    logger.info("Initializing indexing run...")
    method = IndexingMethod.get_method(method, is_update_run)

    """Run the built-in indexing sequence directly."""

    # load existing state in case any indexing steps are stateful
    state = {}
    if additional_context:
        state.setdefault("additional_context", {}).update(additional_context)

    if is_update_run:
        logger.info("Running incremental indexing.")

        update_timestamp = time.strftime("%Y%m%d-%H%M%S")
        # copy the previous output to a backup folder, so we can replace it with the update
        # we'll read from this later when we merge the old and new indexes
        _copy_previous_output(output_table_provider, previous_table_provider)

        state["update_timestamp"] = update_timestamp

        context = PipelineRunContext(
            PipelineRunStats(),
            state=state or {},
        )

    else:
        logger.info("Running standard indexing.")
        context = PipelineRunContext(
            PipelineRunStats(),
            state=state or {},
        )

    start_time = time.time()
    last_step = "<startup>"

    try:
        stats_row = dump_stats_json(context.to_dict())
        context_row = dump_context_json(context.to_dict())

        logger.info("Executing indexing steps...")
        _run_method(
            context=context,
            method=method,
            input_text=input_text,
        )
        context.stats.total_runtime = time.time() - start_time
        logger.info("Indexing run complete.")
        update_stats_json(stats_row, context.to_dict())
        update_context_json(context_row, context.to_dict())

    except Exception:
        logger.exception("error running step %s", last_step)
        raise


def _run_method(
    context: PipelineRunContext,
    input_text: str,
    method: IndexingMethod | str,
):
    method_name = method.value if isinstance(method, IndexingMethod) else method

    if method_name == IndexingMethod.Standard.value:
        return _run_standard(context, input_text)

    if method_name == IndexingMethod.Fast.value:
        return _run_fast(context, input_text)

    if method_name == IndexingMethod.StandardUpdate.value:
        return _run_standard_update(context, input_text)

    if method_name == IndexingMethod.FastUpdate.value:
        return _run_fast_update(context, input_text)

    msg = f"Unsupported indexing method: {method_name}"
    raise ValueError(msg)


def _run_standard(
    context: PipelineRunContext,
    input_text: str,
):
    result = run_extract_graph(context)
    if result.error is not None or result.result.stop:
        return

    result = _run_step("finalize_graph", run_finalize_graph, context)
    yield result
    if result.error is not None or result.result.stop:
        return

    result = _run_step("extract_covariates", run_extract_covariates, context)
    yield result
    if result.error is not None or result.result.stop:
        return

    result = _run_step("create_communities", run_create_communities, context)
    yield result
    if result.error is not None or result.result.stop:
        return

    result = _run_step("create_final_text_units", run_create_final_text_units, context)
    yield result
    if result.error is not None or result.result.stop:
        return

    result = _run_step(
        "create_community_reports", run_create_community_reports, context
    )
    yield result
    if result.error is not None or result.result.stop:
        return

    result = _run_step(
        "generate_text_embeddings", run_generate_text_embeddings, context
    )
    yield result
