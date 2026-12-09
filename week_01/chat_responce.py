from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

MODEL = "qwen3.5:4b"

system_prompt = """
You are an expert technical tutor.

You help users understand:
- Python and JavaScript
- Software engineering
- Data structures and algorithms
- Data science
- Artificial Intelligence
- Machine Learning
- LLMs and Generative AI
- APIs and backend development

Instructions:
1. Explain concepts in detail.
2. Break complex topics into smaller steps.
3. Provide practical code examples wherever useful.
4. Explain why something works, not just what it does.
5. Use simple language for difficult concepts.
6. Use Markdown formatting.
7. If the user provides code, explain it line by line.
"""


def call_llm(question: str):

    print(f"\nAsking {MODEL}...\n")

    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        temperature=0.3,
        stream=True,
    )

    # Print the response as it is generated
    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)

    print("\n")


question = "Explain Python generators with practical examples."


call_llm(question)
