import json
sections = json.load(open("corpus/dpdp_sections.json"))
q = input("Ask: ").lower()
for s in sections:
    if q in s["text"].lower():
        print(s["act"],"Section", s["section"])