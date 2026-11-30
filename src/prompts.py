"""All prompt versions. A config chooses one with "prompt": "v1".

To try a new prompt, add a new version below; never edit an old one,
so that earlier runs (and the baseline on test) can be reproduced.
"""

PROMPTS = {
    # v1: the baseline prompt
    "v1": {
        "system": (
            "Tu es un spécialiste de phonétique historique du français, préparant l'agrégation. "
            "Tu utilises exclusivement l'alphabet phonétique de Bourciez (jamais l'API)."
        ),
        "user": """Retrace l'évolution phonétique du latin au français moderne : {etymon} > {french}.

1. Transcris l'étymon latin en alphabet de Bourciez, entre crochets, avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).
2. Donne, dans l'ordre chronologique, chaque transformation subie jusqu'au mot français. Pour chaque étape :
   - date : datation telle qu'on l'écrirait dans une copie (ex. « Ve s. »)
   - period : siècle ou intervalle en années (start, end), ex. {{"start": 400, "end": 499}}
   - form : la forme entière du mot APRÈS la transformation, en Bourciez, entre crochets
   - explanation : le phénomène et sa justification (pourquoi il s'applique ici)
3. Donne la forme finale en Bourciez (final_form).

Réponds uniquement en JSON conforme au schéma.""",
    },
    "v1-en": {
    "system": "You are a specialist in the historical phonetics of French, preparing for the agrégation. "
              "You only use the Bourciez phonetic alphabet (never IPA).",
    "user": """Trace the phonetic evolution from Latin to modern French: {etymon} > {french}.
1. Transcribe the Latin etymon ... (same instructions, translated)""",
},
}


def build_messages(version: str, etymon: str, french: str) -> list:
    prompt = PROMPTS[version]
    return [
        {"role": "system", "content": prompt["system"]},
        {"role": "user", "content": prompt["user"].format(etymon=etymon, french=french)},
    ]