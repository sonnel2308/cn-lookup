from pydantic import BaseModel
from enum import Enum

class PartsOfSpeech(str, Enum):
    NOUN = "NOUN"
    ADJECTIVE = "ADJECTIVE"
    VERB = "VERB"
    PRONOUN = "PRONOUN"
    ARTICLE = "ARTICLE"
    ADVERB = "ADVERB"
    PREPOSITION = "PREPOSITION"
    CONJUNCTION = "CONJUNCTION"
    INTERJECTION = "INTERJECTION"


class DefinitionEntry(BaseModel):
    definition: str
    slang: bool
    # pos: PartsOfSpeech


class LookupEntry(BaseModel):
    traditional: str
    simplified: str
    pinyin: str
    english: list[DefinitionEntry]
