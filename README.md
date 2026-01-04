# DocuReportAI

**Automates loan document processing for bank staff. Uses OCR to extract data from scanned files and generates structured reports to assist in loan approval decisions.**

## 🚀 Key Features
* **OCR Engine:** Extracts text from scanned images and loan documents.
* **Automated Reporting:** Compiles extracted data into a structured verification report.
* **FastAPI Backend:** High-performance server setup for handling requests.
* **Interactive Documentation:** Integrated Swagger UI for testing API endpoints easily.

## 🛠️ How to Run

1. **Install Dependencies**
   Run the following command to install the required packages:
   ```bash
   pip install -r requirements.txt

2. Start the Server Launch the application using Uvicorn:
    Bash

    ```bash
    uvicorn main:app --reload

3. Usage Open your web browser and navigate to the interactive API docs:
   http://127.0.0.1:8000/docs
