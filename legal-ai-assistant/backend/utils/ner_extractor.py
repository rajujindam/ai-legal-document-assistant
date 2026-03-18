import spacy

_nlp = None


def _get_nlp():
    global _nlp
    if _nlp is None:
        # Lazy-load so app import doesn't fail/hang.
        # If the model isn't installed, raise a clear error for the endpoint caller.
        try:
            _nlp = spacy.load("en_core_web_sm")
        except OSError as e:
            raise RuntimeError(
                "spaCy model 'en_core_web_sm' is not installed. "
                "Install it with: python -m spacy download en_core_web_sm"
            ) from e
    return _nlp

def extract_entities(text: str):
    nlp = _get_nlp()
    doc = nlp(text)

    entities = {
        "PARTIES": set(),
        "DATES": set(),
        "MONEY": set(),
        "LOCATIONS": set()
    }

    for ent in doc.ents:
        if ent.label_ in ["PERSON", "ORG"]:
            entities["PARTIES"].add(ent.text)
        elif ent.label_ == "DATE":
            entities["DATES"].add(ent.text)
        elif ent.label_ == "MONEY":
            entities["MONEY"].add(ent.text)
        elif ent.label_ in ["GPE", "LOC"]:
            entities["LOCATIONS"].add(ent.text)

    return {k: list(v) for k, v in entities.items()}
