import json, os, re
import numpy as np
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sentence_transformers import SentenceTransformer
from google import genai

load_dotenv()
app = FastAPI()
model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")
sections = json.load(open("corpus/dpdp_sections.json"))
vectors = np.load("corpus/section_vectors.npy")
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
valid = {str(s["section"]) for s in sections}

def ask(query):
    qv = model.encode([query])[0]
    vs = np.dot(vectors, qv) / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(qv))
    words = query.lower().split()
    ks = [sum(1 for w in words if w in s["text"].lower()) / len(words) for s in sections]
    final = vs + np.array(ks)
    if final.max() < 0.7:
        return {"answer": "I don't have enough information in the Acts to answer that.", "fake": []}
    top = final.argsort()[::-1][:4]
    context = ""
    for i in top:
        context += "Section " + str(sections[i]["section"]) + ": " + sections[i]["text"] + "\n\n"
    prompt = "You are a legal assistant. Answer the question using only the sections below. Cite the section you use like [Section 4]. Do not use any other knowledge.\n\n" + context + "Question: " + query
    resp = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    cited = re.findall(r"\[Section (\w+)\]", resp.text)
    fake = [c for c in cited if c not in valid]
    return {"answer": resp.text, "fake": fake}

@app.get("/ask")
def ask_api(q: str):
    return ask(q)

@app.get("/", response_class=HTMLResponse)
def home():
    return open("index.html").read()
