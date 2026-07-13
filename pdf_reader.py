from PyPDF2 import PdfReader

def extract_text_from_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)
    print("Total Pages:", len(reader.pages))
    text = ""

    for i, page in enumerate(reader.pages):
        print(f"Reading Page {i+1}")

        page_text = page.extract_text()

        if page_text:
            print(f"Characters: {len(page_text)}")
            text += page_text + "\n"
        else:
            print("No text found!")

    return text
