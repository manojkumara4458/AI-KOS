import json

from services.llm_client import get_llm


def extract_relationships(filename, chunks):

    text = "\n".join(chunks)

    prompt = f"""
You are an information extraction AI.

Document:
{filename}

Text:
{text}

Extract relationships.

Return ONLY valid JSON.

Example:

{{
    "nodes":[
        {{
            "name":"MongoDB",
            "type":"technology"
        }},
        {{
            "name":"ProgrammingBooks",
            "type":"collection"
        }}
    ],

    "edges":[
        {{
            "source":"MongoDB",
            "relation":"contains",
            "target":"ProgrammingBooks"
        }}
    ]
}}
"""

    model = get_llm()

    response = model.generate_content(prompt)

    try:
        return json.loads(response.text)
    except Exception:

        return {
            "nodes": [],
            "edges": []
        }