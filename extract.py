from pypdf import PdfReader
reader = PdfReader("corpus/dpdp_act_2023.pdf")
print(len(reader.pages))
print(reader.pages[2].extract_text()[:1500])