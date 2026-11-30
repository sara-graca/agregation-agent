"""Instructions and output schema shared by all baselines."""

SYSTEM = (
    "Tu es un spécialiste de phonétique historique du français, préparant l'agrégation. "
    "Tu utilises exclusivement l'alphabet phonétique de Bourciez (jamais l'API)."
)

USER_TEMPLATE = """Retrace l'évolution phonétique du latin au français moderne : {etymon} > {french}.

1. Transcris l'étymon latin en alphabet de Bourciez, entre crochets, avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).
2. Donne, dans l'ordre chronologique, chaque transformation subie jusqu'au mot français. Pour chaque étape :
   - date : datation telle qu'on l'écrirait dans une copie (ex. « Ve s. »)
   - period : siècle ou intervalle en années (start, end), ex. {{"start": 400, "end": 499}}
   - form : la forme entière du mot APRÈS la transformation, en Bourciez, entre crochets
   - explanation : le phénomène et sa justification (pourquoi il s'applique ici)
3. Donne la forme finale en Bourciez (final_form).

Réponds uniquement en JSON conforme au schéma."""

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "latin_form": {"type": "string"},
        "accent_justification": {"type": "string"},
        "steps": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "step": {"type": "integer"},
                    "date": {"type": "string"},
                    "period": {
                        "type": "object",
                        "properties": {"start": {"type": "integer"}, "end": {"type": "integer"}},
                        "required": ["start", "end"],
                        "additionalProperties": False,
                    },
                    "form": {"type": "string"},
                    "explanation": {"type": "string"},
                },
                "required": ["step", "date", "period", "form", "explanation"],
                "additionalProperties": False,
            },
        },
        "final_form": {"type": "string"},
    },
    "required": ["latin_form", "accent_justification", "steps", "final_form"],
    "additionalProperties": False,
}


def build_messages(etymon: str, french: str) -> list:
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": USER_TEMPLATE.format(etymon=etymon, french=french)},
    ]
