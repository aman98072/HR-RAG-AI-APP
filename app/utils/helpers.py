from PyPDF2 import PdfReader

def load_pdf(file_path):
    reader = PdfReader(file_path)   # PDF file read kar raha
    text = ""                       # Empty string banayi

    for page in reader.pages:       # Har page pe loop
        text += page.extract_text() # Page ka text add

    return text                     # Pura document ka text


def split_text(text, chunk_size=500, overlap=50):
    chunks = []              # Empty list
    start = 0                # Starting index

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])  # Text ka tukda
        start = end - overlap            # Thoda overlap

    return chunks