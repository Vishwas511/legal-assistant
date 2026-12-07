from pypdf import PdfReader
reader = PdfReader("corpus/dpdp_act_2023.pdf")
text = "\n".join(p.extract_text()for p in reader.pages)
open("corpus/dpdp.txt","w").write(text)