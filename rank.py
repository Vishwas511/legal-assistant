import json, sys
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")
sections = json.load(open("corpus/dpdp_sections.json"))
vectors = np.load("corpus/section_vectors.npy")

query = " ".join(sys.argv[1:])
qv = model.encode([query])[0]

vs = np.dot(vectors, qv) / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(qv))

words = query.lower().split()
ks = []
for s in sections:
    t = s["text"].lower()
    ks.append(sum(1 for w in words if w in t) / len(words))

final = vs + np.array(ks)
best = final.argmax()
if final[best] < 0.7:
    print("I don't have enough information in the Acts to answer that.")
    sys.exit()
for i in final.argsort()[::-1][:5]:
    print(round(float(final[i]), 2), "| Section", sections[i]["section"], "|", sections[i]["text"][:70])
