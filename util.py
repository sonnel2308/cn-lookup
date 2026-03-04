import re
import json
import os

from models import LookupEntry, DefinitionEntry


class DictionaryIndex:
    def __init__(self):
        self.index_path = "index.json"
    
    def setup_lookup_dictionary(self):
        if os.path.exists(self.index_path):
            return self._load_index()
        else:
            return self._build_index()
    
    def _build_index(self):
        print("Building index from scratch...")
        lookup_dict = {}
        
        with open("data.json") as f:
            json_data = json.load(f)
            data = json_data["all"]
            
            for entry in data:
                traditional, simplified, pinyin, raw_definitions, _, _ = entry
                pinyin_formatted = " ".join([
                    (place_pinyin_accent(x) or x)
                    for x in pinyin.split()
                ])
                
                english = self._process_definitions(raw_definitions)

                lookup_entry = LookupEntry(
                    traditional=traditional,
                    simplified=simplified,
                    pinyin=pinyin_formatted,
                    english=english
                )
                if simplified in lookup_dict:
                    lookup_dict[simplified].append(lookup_entry)
                else:
                    lookup_dict[simplified] = [lookup_entry]

            with open(self.index_path, "w") as f:
                serialised_lookup_dict = self._serialise_lookup_dict(lookup_dict)
                json.dump(serialised_lookup_dict, f, indent=2)
                print("Index built successfully and saved in index.json")
            
            return lookup_dict
    
    def _load_index(self):
        try:
            with open(self.index_path, "r") as f:
                serialised_lookup_dict = json.load(f)
                lookup_dict = self._deserialise_lookup_dict(serialised_lookup_dict)
                
                print("Loaded dictionary from index.json")
                
                return lookup_dict
        except Exception:
            print("Failed to load from index.json, rebuilding...")
            
            return self._build_index()

    def _serialise_lookup_dict(self, lookup_dict: dict[str, LookupEntry]) -> dict[str, dict]:
        serialised = {
            key: [entry.model_dump() for entry in lookup_entries]
            for key, lookup_entries in lookup_dict.items()
        }

        return serialised

    def _deserialise_lookup_dict(self, lookup_dict: dict[str, dict]) -> dict[str, LookupEntry]:
        deserialised = {
            key: [LookupEntry(**entry) for entry in lookup_entries]
            for key, lookup_entries in lookup_dict.items()
        }
        
        return deserialised

    def _process_definitions(self, raw_definitions: str | list[str]) -> list[DefinitionEntry]:
        if isinstance(raw_definitions, str):
            raw_definitions = [raw_definitions]

        result = []
        for raw_definition in raw_definitions:
            slang = "slang" in raw_definition
            
            english = DefinitionEntry(
                definition=raw_definition,
                slang=slang
            )
            
            result.append(english)
        
        return result



def place_pinyin_accent(pinyin: str) -> str:
    pinyin = pinyin.strip()
    pinyin = pinyin.replace("u:", "ü")

    m_tone = re.search('[a-zü]+:?([1-5])$', pinyin)
    m_vowels = re.findall('([aeiouü])', pinyin)

    if not m_tone or not m_vowels:
        return None
    
    tone = int(m_tone.group(1)) - 1

    # prioritise a -> e -> o -> second vowel
    if len(m_vowels) == 1:
        vowel_to_accent = m_vowels[0]
    elif "a" in m_vowels:
        vowel_to_accent = "a"
    elif "e" in m_vowels:
        vowel_to_accent = "e"
    elif "o" in m_vowels:
        vowel_to_accent = "o"
    else:
        vowel_to_accent = m_vowels[1]
    
    pinyin_accents = {
        "a": ["ā", "á", "ǎ", "à", "a"],
        "i": ["ī", "í", "ǐ", "ì", "i"],
        "u": ["ū", "ú", "ǔ", "ù", "u"],
        "e": ["ē", "é", "ě", "è", "e"],
        "o": ["ō", "ó", "ǒ", "ò", "o"],
        "ü": ["ǖ", "ǘ", "ǚ", "ǜ", "ü"],
    }
    
    accented_vowel = pinyin_accents[vowel_to_accent][tone]
    accented_pinyin = pinyin.replace(vowel_to_accent, accented_vowel)[:-1]
    
    return accented_pinyin

