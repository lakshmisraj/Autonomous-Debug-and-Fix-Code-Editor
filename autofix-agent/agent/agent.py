import json
from openai import OpenAI
from agent.prompts import SYSTEM_PROMPT

client = OpenAI()

def propose_fix(test_output, file_content):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Test output:
{test_output}

calculator.py:
{file_content}
"""
            }
        ]
    )

    return json.loads(response.choices[0].message.content)