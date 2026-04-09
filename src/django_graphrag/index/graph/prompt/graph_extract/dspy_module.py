from dspy import (
    Signature,
    InputField,
    OutputField,
    Example,
    Predict,
)
from pydantic import BaseModel


class Entity(BaseModel):
    name: str
    type: str
    description: str


class Relationship(BaseModel):
    source_entity_name: str
    target_entity_name: str
    relationship_strength: int
    relationship_description: str


examples = [
    Example(
        input_text="The Verdantis's Central Institution is scheduled to meet on Monday and Thursday, with the institution planning to release its latest policy decision on Thursday at 1:30 p.m. PDT, followed by a press conference where Central Institution Chair Martin Smith will take questions. Investors expect the Market Strategy Committee to hold its benchmark interest rate steady in a range of 3.5%-3.75%.",
        entities=[
            Entity(
                name="Central Institution",
                type="Organization",
                description="The Central Institution is the Federal Reserve of Verdantis, which is setting interest rates on Monday and Thursday)",
            ),
            Entity(
                name="Martin Smith",
                type="Person",
                description="Martin Smith is the chair of the Central Institution",
            ),
            Entity(
                name="Market Strategy",
                type="Organization",
                description="The Central Institution committee makes key decisions about interest rates and the growth of Verdantis's money supply",
            ),
        ],
        relationships=[
            Relationship(
                source_entity_name="Martin Smith",
                target_entity_name="Central Institution",
                relationship_description="Martin Smith is the Chair of the Central Institution and will answer questions at a press conference",
                relationship_strength=9,
            )
        ],
    ).with_inputs("input_text"),
    Example(
        input_text="TechGlobal's (TG) stock skyrocketed in its opening day on the Global Exchange Thursday. But IPO experts warn that the semiconductor corporation's debut on the public markets isn't indicative of how other newly listed companies may perform.\n\nTechGlobal, a formerly public company, was taken private by Vision Holdings in 2014. The well-established chip designer says it powers 85% of premium smartphones.",
        entities=[
            Entity(
                name="TechGlobal",
                type="Organization",
                description="TechGlobal is a stock now listed on the Global Exchange which powers 85% of premium smartphones",
            ),
            Entity(
                name="Vision Holdings",
                type="Organization",
                description="Vision Holdings is a firm that previously owned TechGlobal",
            ),
        ],
        relationships=[
            Relationship(
                source_entity_name="TechGlobal",
                target_entity_name="Vision Holdings",
                relationship_description="Vision Holdings formerly owned TechGlobal from 2014 until present",
                relationship_strength=5,
            ),
        ],
    ).with_inputs("input_text"),
    Example(
        input_text="Five Aurelians jailed for 8 years in Firuzabad and widely regarded as hostages are on their way home to Aurelia.\n\nThe swap orchestrated by Quintara was finalized when $8bn of Firuzi funds were transferred to financial institutions in Krohaara, the capital of Quintara.\n\nThe exchange initiated in Firuzabad's capital, Tiruzia, led to the four men and one woman, who are also Firuzi nationals, boarding a chartered flight to Krohaara.\n\nThey were welcomed by senior Aurelian officials and are now on their way to Aurelia's capital, Cashion.\n\nThe Aurelians include 39-year-old businessman Samuel Namara, who has been held in Tiruzia's Alhamia Prison, as well as journalist Durke Bataglani, 59, and environmentalist Meggie Tazbah, 53, who also holds Bratinas nationality.",
        entities=[
            Entity(
                name="Firuzabad",
                type="Geo",
                description="Firuzabad held Aurelians as hostages",
            ),
            Entity(
                name="Aurelia",
                type="Geo",
                description="Country seeking to release hostages",
            ),
            Entity(
                name="Quintara",
                type="Geo",
                description="Country that negotiated a swap of money in exchange for hostages",
            ),
            Entity(
                name="Tiruzia",
                type="Geo",
                description="Capital of Firuzabad where the Aurelians were being held",
            ),
            Entity(
                name="Krohaara",
                type="Geo",
                description="Capital city in Quintara",
            ),
            Entity(
                name="Cashion",
                type="Geo",
                description="Capital city in Aurelia",
            ),
            Entity(
                name="Samuel Namara",
                type="Person",
                description="Aurelian who spent time in Tiruzia's Alhamia Prison",
            ),
            Entity(
                name="Alhamia Prison",
                type="Geo",
                description="Prison in Tiruzia",
            ),
            Entity(
                name="Durke Bataglani",
                type="Person",
                description="Aurelian journalist who was held hostage",
            ),
            Entity(
                name="Meggie Tazbah",
                type="Person",
                description="Bratinas national and environmentalist who was held hostage",
            ),
        ],
        relationships=[
            Relationship(
                source_entity_name="Firuzabad",
                target_entity_name="Aurelia",
                relationship_description="Firuzabad negotiated a hostage exchange with Aurelia",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Quintara",
                target_entity_name="Aurelia",
                relationship_description="Quintara brokered the hostage exchange between Firuzabad and Aurelia",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Quintara",
                target_entity_name="Firuzabad",
                relationship_description="Quintara brokered the hostage exchange between Firuzabad and Aurelia",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Samuel Namara",
                target_entity_name="Alhamia Prison",
                relationship_description="Samuel Namara was a prisoner at Alhamia prison",
                relationship_strength=8,
            ),
            Relationship(
                source_entity_name="Samuel Namara",
                target_entity_name="Meggie Tazbah",
                relationship_description="Samuel Namara and Meggie Tazbah were exchanged in the same hostage release",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Samuel Namara",
                target_entity_name="Durke Bataglani",
                relationship_description="Samuel Namara and Durke Bataglani were exchanged in the same hostage release",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Meggie Tazbah",
                target_entity_name="Durke Bataglani",
                relationship_description="Meggie Tazbah and Durke Bataglani were exchanged in the same hostage release",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Samuel Namara",
                target_entity_name="Firuzabad",
                relationship_description="Samuel Namara was a hostage in Firuzabad",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Meggie Tazbah",
                target_entity_name="Firuzabad",
                relationship_description="Meggie Tazbah was a hostage in Firuzabad",
                relationship_strength=2,
            ),
            Relationship(
                source_entity_name="Durke Bataglani",
                target_entity_name="Firuzabad",
                relationship_description="Durke Bataglani was a hostage in Firuzabad",
                relationship_strength=2,
            ),
        ],
    ).with_inputs("input_text"),
]


class GraphExtractionSignature(Signature):
    """
    -Goal-
    Given a text document that is potentially relevant to this activity and a list of entity types, identify all entities of those types from the text and all relationships among the identified entities.

    -Steps-
    1. Identify all entities. For each identified entity, extract the following information:
    - name: Name of the entity
    - type: Type of entity
    - description: Comprehensive description of the entity's attributes and activities

    2. From the entities identified in step 1, identify all pairs of (source_entity, target_entity) that are *clearly related* to each other.
    For each pair of related entities, extract the following information:
    - source_entity_name: name of the source entity, as identified in step 1
    - target_entity_name: name of the target entity, as identified in step 1
    - relationship_description: explanation as to why you think the source entity and the target entity are related to each other
    - relationship_strength: a numeric score indicating strength of the relationship between the source entity and target entity

    3. Return output in English.
    """

    input_text: str = InputField()
    entities: list[Entity] = OutputField()
    relationships: list[Relationship] = OutputField()


graph_extraction_module = Predict(GraphExtractionSignature)
graph_extraction_module.load("./optimized_graph_extraction.json")
