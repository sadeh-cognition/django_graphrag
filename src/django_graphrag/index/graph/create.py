from django_graphrag.context.context import PipelineRunContext, PipelineRunStats

from loguru import logger

from .extract import GraphExtractor
from .prompt.graph_extract import GRAPH_EXTRACTION_PROMPT
from .prompt.summarize import SUMMARIZE_PROMPT


def run_workflow(
    context: PipelineRunContext,
):
    """All the steps to create the base entity graph."""
    logger.info("Workflow started: extract_graph")

    entities, relationships, raw_entities, raw_relationships = extract_graph(
        text_units=text_units,
        extraction_prompt=GRAPH_EXTRACTION_PROMPT,
        entity_types=config.extract_graph.entity_types,
        max_gleanings=config.extract_graph.max_gleanings,
        max_summary_length=config.summarize_descriptions.max_length,
        max_input_tokens=config.summarize_descriptions.max_input_tokens,
        summarization_prompt=SUMMARIZE_PROMPT,
    )

    context.output_table_provider.write_dataframe("entities", entities)
    context.output_table_provider.write_dataframe("relationships", relationships)

    if config.snapshots.raw_graph:
        context.output_table_provider.write_dataframe("raw_entities", raw_entities)
        context.output_table_provider.write_dataframe(
            "raw_relationships", raw_relationships
        )

    logger.info("Workflow completed: extract_graph")
    return WorkflowFunctionOutput(
        result={
            "entities": entities,
            "relationships": relationships,
        }
    )


def extract_graph(
    text_units: pd.DataFrame,
    extraction_prompt: str,
    entity_types: list[str],
    max_gleanings: int,
    max_summary_length: int,
    max_input_tokens: int,
    summarization_prompt: str,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """All the steps to create the base entity graph."""
    # this returns a graph for each text unit, to be merged later
    extracted_entities, extracted_relationships = extractor(
        text_units=text_units,
        text_column="text",
        id_column="id",
        prompt=extraction_prompt,
        entity_types=entity_types,
        max_gleanings=max_gleanings,
    )

    if len(extracted_entities) == 0:
        error_msg = "Graph Extraction failed. No entities detected during extraction."
        logger.error(error_msg)
        raise ValueError(error_msg)

    if len(extracted_relationships) == 0:
        error_msg = (
            "Graph Extraction failed. No relationships detected during extraction."
        )
        logger.error(error_msg)
        raise ValueError(error_msg)

    # copy these as is before any summarization
    raw_entities = extracted_entities.copy()
    raw_relationships = extracted_relationships.copy()

    entities, relationships = get_summarized_entities_relationships(
        extracted_entities=extracted_entities,
        extracted_relationships=extracted_relationships,
        callbacks=callbacks,
        model=summarization_model,
        max_summary_length=max_summary_length,
        max_input_tokens=max_input_tokens,
        summarization_prompt=summarization_prompt,
        num_threads=summarization_num_threads,
    )

    return (entities, relationships, raw_entities, raw_relationships)


def extractor(
    text_units: pd.DataFrame,
    prompt: str,
    entity_types: list[str],
    max_gleanings: int,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Extract a graph from a piece of text using a language model."""
    num_started = 0

    def run_strategy(row):
        nonlocal num_started
        text = row[text_column]
        id = row[id_column]
        result = _run_extract_graph(
            text=text,
            source_id=id,
            entity_types=entity_types,
            model=model,
            prompt=prompt,
            max_gleanings=max_gleanings,
        )
        num_started += 1
        return result

    results = derive_from_rows(
        text_units,
        run_strategy,
    )

    entity_dfs = []
    relationship_dfs = []
    for result in results:
        if result:
            entity_dfs.append(result[0])
            relationship_dfs.append(result[1])

    entities = _merge_entities(entity_dfs)
    relationships = _merge_relationships(relationship_dfs)
    relationships = filter_orphan_relationships(relationships, entities)

    return (entities, relationships)


def _run_extract_graph(
    text: str,
    source_id: str,
    entity_types: list[str],
    prompt: str,
    max_gleanings: int,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Run the graph intelligence entity extraction strategy."""
    extractor = GraphExtractor(
        prompt=prompt,
        max_gleanings=max_gleanings,
    )
    text = text.strip()

    entities_df, relationships_df = extractor(
        text,
        entity_types=entity_types,
        source_id=source_id,
    )

    return (entities_df, relationships_df)
