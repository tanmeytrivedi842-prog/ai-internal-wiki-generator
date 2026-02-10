import openai
from config import OPENAI_API_KEY, MODEL_NAME
from prompt_templates import WIKI_PROMPT

openai.api_key = OPENAI_API_KEY

def generate_wiki(files_data):
    formatted = ""

    for f in files_data:
        formatted += f"\n\nFILE: {f['path']}\n{f['content']}"

    prompt = WIKI_PROMPT.format(files=formatted)

    response = openai.ChatCompletion.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You create clean internal documentation."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
