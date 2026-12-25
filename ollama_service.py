import ollama
from prompt_service import (
    get_system_prompt,
    build_prompt
)

MODEL_NAME = "gemma4"

def generate_response(
    category,
    question,
    temperature=1.0,
    top_p=0.95,
    top_k=64,
    num_predict=500,
    num_ctx=4096
):
    prompt = build_prompt(category, question)
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": get_system_prompt()
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "num_predict": num_predict,
            "num_ctx": num_ctx
        },
        stream=False
    )
    return response.message.content


def generate_stream(
    category,
    question,
    temperature=1.0,
    top_p=0.95,
    top_k=64,
    num_predict=500,
    num_ctx=4096
):
    prompt = build_prompt(category, question)
    stream = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": get_system_prompt()
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "num_predict": num_predict,
            "num_ctx": num_ctx
        },
        stream=True
    )
    for chunk in stream:
        content = chunk.message.content
        if content:
            yield content
