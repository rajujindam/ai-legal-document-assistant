import requests
import time
from docx import Document

BASE_URL = "http://127.0.0.1:8000"

print("Creating dummy docx file")
doc = Document()
doc.add_paragraph("This Agreement is governed by the laws of India.")
doc.add_paragraph("Either party may terminate this Agreement by providing a written notice of 30 days.")
doc.add_paragraph("The payment amount of $50,000 shall be made in accordance with the agreement.")
doc.save("dummy.docx")

def test_ask_question():
    url = f"{BASE_URL}/ask-question"
    files = {'file': ('dummy.docx', open('dummy.docx', 'rb'), 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')}
    data = {'question': 'What is the termination notice?'}
    response = requests.post(url, files=files, data=data)
    print("Testing /ask-question:")
    print("Status:", response.status_code)
    try:
        print("JSON:", response.json())
    except Exception as e:
        print("Response Text:", response.text)
    print("-" * 50)

def test_generate_clause():
    url = f"{BASE_URL}/generate-clause"
    files = {'file': ('dummy.docx', open('dummy.docx', 'rb'), 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')}
    data = {'clause_type': 'termination'}
    response = requests.post(url, files=files, data=data)
    print("Testing /generate-clause:")
    print("Status:", response.status_code)
    try:
        print("JSON:", response.json())
    except Exception as e:
        print("Response Text:", response.text)
    print("-" * 50)

def test_analyze_risks():
    url = f"{BASE_URL}/analyze-risks"
    files = {'file': ('dummy.docx', open('dummy.docx', 'rb'), 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')}
    response = requests.post(url, files=files)
    print("Testing /analyze-risks:")
    print("Status:", response.status_code)
    try:
        print("JSON:", response.json())
    except Exception as e:
        print("Response Text:", response.text)
    print("-" * 50)

if __name__ == "__main__":
    time.sleep(1) # Give server time to boot
    test_ask_question()
    test_generate_clause()
    test_analyze_risks()
