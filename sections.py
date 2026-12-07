import re,json
text = open("corpus/dpdp.txt").read()
parts = re.split(r"\n(?= ?[0-9]{1,2}\. )",text)
sections = []
for p in parts[1:]:
    num = p.strip().split(".")[0]
    sections.append({"act":"DPDP Act 2023","section": num, "text": p.strip()})
json.dump(sections, open("corpus/dpdp_sections.json", "w"), indent=2)
print(len(sections))