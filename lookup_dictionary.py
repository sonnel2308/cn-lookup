import json
import os

from models import LookupEntry
from util import DictionaryIndex


class LookupDictionary:
    def __init__(self):
        dictionary_index = DictionaryIndex()
        self.lookup_dict: dict[str, LookupEntry] = dictionary_index.setup_lookup_dictionary()
        
    
    def _extract_phrases(self, sentence: str) -> list[LookupEntry]:
        """Return all possible phrase segments in `sentence` ordered by length."""
        phrases = []
        
        for i in range(len(sentence)):
            for j in range(i, len(sentence)):
                segment = sentence[i:j+1]
                res = self.lookup_dict.get(segment)
                if res:
                    phrases.append(res)
        
        phrases = sorted(phrases, key=lambda x: len(x[0].simplified), reverse=True)
        
        return phrases

    def lookup(self, query: str) -> tuple[list[LookupEntry], None]:
        phrases = self._extract_phrases(query)
        
        if not phrases:
            return None
        
        disjoint_phrases = dict()
        seen = set()
        for lookup_entries in phrases:
            phrase = lookup_entries[0].simplified
            if all(character not in seen for character in phrase):
                seen.update([character for character in phrase])
                disjoint_phrases[phrase] = lookup_entries
        
        lookup_results = []
        i, j = 0, 0
        while i < len(query):
            segment = query[i:j+1]
            if segment in disjoint_phrases:
                lookup_results.append(disjoint_phrases[segment])
                i = j + 1
            j += 1
        
        return lookup_results
