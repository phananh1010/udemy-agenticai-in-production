# will require node js

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from openai import OpenAI

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def instant():
    #comment out these code to prevent llm keep being call, which cost money. Uncommnent when want to test AI capabilities
    #client = OpenAI()
    #message = """You are on a website that have been deployed to production for the first time. Make an enthusiastic annoucement to welcome visitors. Limit you response to no more than 2 sentences."""
    #messages = [{"role": "user", "content": message}]
    #response = client.chat.completions.create(model="gpt-5-nano", messages=messages)
    #reply = response.choices[0].message.content.replace("\n", "<br/>")
    reply = "hello! welcome to my first production page! <br/>"
    html = f"<html><head><title>Live in an Instant!</title></head><body><p>{reply}</p></body></html>"
    return html