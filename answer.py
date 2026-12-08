import json, sys, os, re
import numpy as np
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

load_dotenv()
model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")
sections = json.load(open("corpus/dpdp_sections.json"))
vectors = np.load("corpus/section_vectors.npy")
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

query = " ".join(sys.argv[1:])
qv = model.encode([query])[0]
vs = np.dot(vectors, qv) / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(qv))
words = query.lower().split()
ks = []
for s in sections:
    t = s["text"].lower()
    ks.append(sum(1 for w in words if w in t) / len(words))
final = vs + np.array(ks)
if final.max() < 0.7:
    print("I don't have enough information in the Acts to answer that.")
    sys.exit()

top = final.argsort()[::-1][:4]
context = ""
for i in top:
    context += "Section " + str(sections[i]["section"]) + ": " + sections[i]["text"] + "\n\n"

prompt = "You are a legal assistant. Answer the question using only the sections below. Cite the section you use like [Section 4]. Do not use any other knowledge.\n\n" + context + "Question: " + query
resp = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
answer = resp.text

valid = {str(s["section"]) for s in sections}
cited = re.findall(r"\[Section (\w+)\]", answer)
fake = [c for c in cited if c not in valid]
print(answer)
if fake:
    print("\nWarning: the model cited sections not in the Acts:", ", ".join(fake))
else:
    print("\nAll citations verified against the Acts.")
