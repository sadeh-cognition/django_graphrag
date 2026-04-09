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

    extracted_entities, extracted_relationships = extractor(
        text_units=text_units,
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


def extractor(
    text_units: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Extract a graph from a piece of text using a language model."""

    text = row[text_column]
    id = row[id_column]
    extractor = GraphExtractor()
    text = text.strip()

    entity_df, relationship_df = extractor(
        text,
        entity_types=entity_types,
        source_id=source_id,
    )

    entities = _merge_entities(entity_dfs)
    relationships = _merge_relationships(relationship_dfs)
    relationships = filter_orphan_relationships(relationships, entities)

    return (entities, relationships)
