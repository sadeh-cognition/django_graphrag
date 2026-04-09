import os

import dspy
from dspy import BootstrapFewShot
from dspy.predict.chain_of_thought import ChainOfThought
from dspy.primitives import Module
from dspy.primitives.prediction import Prediction
from dspy.signatures import InputField, OutputField, Signature

from django_graphrag.index.graph.prompt.graph_extract.dspy_module import (
    graph_extraction_module,
    Entity,
    Relationship,
    examples,
)


class EntityDecompositionalSemanticRecallPrecision(Signature):
    """
    Compare a system's response to the ground truth to compute recall and precision of entities.
    You will first enumerate entities in each response, discuss their overlap, and then report recall and precision.
    """

    input_text: str = InputField()
    ground_truth_entities: list[Entity] = InputField()
    system_response_entities: list[Entity] = InputField()
    ground_truth_key_entities: list[str] = OutputField(
        desc="list of key ideas in the ground truth"
    )
    system_response_key_entities: list[str] = OutputField(
        desc="list of key ideas in the system response"
    )
    discussion: str = OutputField(
        desc="discussion of the overlap between ground truth and system response"
    )
    recall: float = OutputField(
        desc="fraction (out of 1.0) of ground truth covered by the system response"
    )
    precision: float = OutputField(
        desc="fraction (out of 1.0) of system response covered by the ground truth"
    )


class RelationshipDecompositionalSemanticRecallPrecision(Signature):
    """
    Compare a system's response to the ground truth to compute recall and precision of relationships.
    You will first enumerate relationships in each response, discuss their overlap, and then report recall and precision.
    """

    input_text: str = InputField()
    ground_truth_relationships: list[Relationship] = InputField()
    system_response_relationships: list[Relationship] = InputField()
    ground_truth_key_relationships: list[str] = OutputField(
        desc="list of key ideas in the ground truth"
    )
    system_response_key_relationships: list[str] = OutputField(
        desc="list of key ideas in the system response"
    )
    discussion: str = OutputField(
        desc="discussion of the overlap between ground truth and system response"
    )
    recall: float = OutputField(
        desc="fraction (out of 1.0) of ground truth covered by the system response"
    )
    precision: float = OutputField(
        desc="fraction (out of 1.0) of system response covered by the ground truth"
    )


def f1_score(precision, recall):
    """Compute the F1 score from precision and recall, clamping both to [0, 1]."""
    precision, recall = max(0.0, min(1.0, precision)), max(0.0, min(1.0, recall))
    return (
        0.0
        if precision + recall == 0
        else 2 * (precision * recall) / (precision + recall)
    )


class SemanticF1(Module):
    """Computes semantic F1 between a prediction and ground truth via LLM-based precision/recall.

    Args:
        threshold: Minimum F1 score to accept during optimization. Defaults to 0.66.
    """

    def __init__(self, threshold=0.66):
        self.threshold = threshold
        self.entities_module = ChainOfThought(
            EntityDecompositionalSemanticRecallPrecision
        )
        self.relationships_module = ChainOfThought(
            RelationshipDecompositionalSemanticRecallPrecision
        )

    def forward(self, example, pred, trace=None):
        entities_scores = self.entities_module(
            input_text=example.input_text,
            ground_truth_entities=example.entities,
            system_response_entities=pred.entities,
        )
        entities_scores = f1_score(entities_scores.precision, entities_scores.recall)

        relationships_scores = self.relationships_module(
            input_text=example.input_text,
            ground_truth_relationships=example.relationships,
            system_response_relationships=pred.relationships,
        )
        relationships_scores = f1_score(
            relationships_scores.precision, relationships_scores.recall
        )

        score = (entities_scores + relationships_scores) / 2

        return Prediction(score=score if trace is None else score >= self.threshold)


def optimize():
    api_key = os.environ["LLM_API_KEY"]
    lm = dspy.LM("groq/openai/gpt-oss-20b", api_key=api_key)
    dspy.configure(lm=lm)
    optimizer = BootstrapFewShot(
        metric=SemanticF1(), max_labeled_demos=2, max_bootstrapped_demos=5
    )
    optimized_program = optimizer.compile(graph_extraction_module, trainset=examples)
    optimized_program.save("./optimized_graph_extraction.json")


if __name__ == "__main__":
    optimize()
