import json
import numpy as np
from sentence_transformers import SentenceTransformer


model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")


with open("corpus/dpdp_sections.json")as f:
	sections = json.load(f)


texts = ["Section " + s["section"] + ": " + s["text"] for s in sections]
vectors = model.encode(texts)


np.save("corpus/section_vectors.npy", vectors)
print("Embedded", len(sections), "sections")
