# Structured Data Extractor API

A FastAPI-based REST API that extracts structured information from invoice or receipt text using the Google Gemini API. The application identifies key fields, assigns confidence scores, and flags low-confidence extractions for manual review.

---

## Features

- REST API built with FastAPI
- Google Gemini 3.5 Flash integration
- Extracts structured invoice information
- Confidence score for each extracted field
- Automatic review flag for low-confidence values
- JSON response format
- Error handling for invalid or empty responses

---

## Extracted Fields

The API extracts the following information:

- Vendor Name
- Amount
- Currency
- Date
- Category
- Description
- Invoice ID

---

## Technologies Used

- Python 3.10+
- FastAPI
- Google Gemini API (Gemini 3.5 Flash)
- Uvicorn
- python-dotenv

---

## Project Structure

```text
Nikhitha_Nestack_Submission/
│
├── app/
│   ├── __init__.py
│   ├── extractor.py
│   └── main.py
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── test_gemini.py
└── check_key.py
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Nikhitha_Nestack_Submission.git
cd Nikhitha_Nestack_Submission
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` file

Add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### POST `/extract`

Extract structured data from invoice text.

### Request

```json
{
  "text": "Invoice #INV-2026-001\nVendor: Amazon\nDate: 2026-07-18\nAmount: USD 149.99\nDescription: Wireless Mouse\nCategory: Software"
}
```

### Sample Response

```json
{
  "review_required": false,
  "fields": {
    "vendor_name": {
      "value": "Amazon",
      "confidence": 1.0,
      "needs_review": false
    },
    "amount": {
      "value": 149.99,
      "confidence": 1.0,
      "needs_review": false
    },
    "currency": {
      "value": "USD",
      "confidence": 1.0,
      "needs_review": false
    },
    "date": {
      "value": "2026-07-18",
      "confidence": 1.0,
      "needs_review": false
    },
    "category": {
      "value": "software",
      "confidence": 1.0,
      "needs_review": false
    },
    "description": {
      "value": "Wireless Mouse",
      "confidence": 1.0,
      "needs_review": false
    },
    "invoice_id": {
      "value": "INV-2026-001",
      "confidence": 1.0,
      "needs_review": false
    }
  }
}
```

---

## Confidence-Based Review

The API evaluates the confidence score returned for each extracted field.

- Confidence **≥ 0.75** → `needs_review: false`
- Confidence **< 0.75** → `needs_review: true`

If one or more fields require review, the API sets:

```json
{
  "review_required": true
}
```

---

## Error Handling

The API handles common error scenarios, including:

- Invalid JSON returned by the AI model
- Empty responses
- API exceptions
- Missing environment variables

---

## Future Improvements

- OCR support for PDF and image invoices
- Batch invoice processing
- Database integration
- Authentication and authorization
- Docker deployment
- Unit and integration tests

---

## Author

**Kethavath Nikhitha**

Backend Developer | Python | FastAPI | SQL

GitHub: https://github.com/Nikhitha0102
