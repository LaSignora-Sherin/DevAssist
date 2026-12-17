
import os

from dotenv import load_dotenv
from groq import Groq


def generate_answer(question, context):

    # Load API key
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found in .env file"
        )

    client = Groq(api_key=api_key)

    # Generate answer using retrieved context
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are DevAssist, a technical documentation assistant. "
                    "Answer using only the provided context. "
                    "If the answer is not available in the context, "
                    "say: Information not found in the available documents. "
                    "Mention the source document used."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Question: {question}\n\n"
                    f"Retrieved context:\n{context}"
                )
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
