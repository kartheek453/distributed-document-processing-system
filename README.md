# Distributed Document Processing System

A simple backend system built using Django for uploading and processing documents asynchronously.

# Project Structure

```text
docsystem/
│
├── documents/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   ├── utils.py
│   └── templates/
│
├── screenshots/
├── manage.py
├── db.sqlite3
└── README.md
```
---

# Features

- Upload documents or text content
- View all uploaded documents
- Get document by ID
- Background document processing
- Processing status tracking
- Keyword extraction
- Summary generation
- Basic metadata calculation
- Search documents by keyword

---

# Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- Python Threading

---

# Setup Steps

## 1. Clone Repository

```bash
git clone https://github.com/kartheek453/distributed-document-processing-system
cd docsystem
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

## 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```


## 4. Install Dependencies

```bash
pip install django djangorestframework
```

## 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Run Server

```bash
python manage.py runserver
```

---

# APIs

## Upload Document

```http
POST /api/documents/
```

Request:

```json
{
    "title": "Python Notes",
    "content": "Python is used for backend development"
}
```

---

## Get All Documents

```http
GET /api/documents/all/
```

---

## Get Document By ID

```http
GET /api/documents/<id>/
```

---

## Get Processing Status

```http
GET /api/documents/<id>/status/
```

---

## Search Documents

```http
GET /api/documents/search/?q=python
```

---

# Architecture Explanation

The system follows a simple backend processing architecture.

1. User uploads document
2. Document stored in SQLite database
3. Background thread starts processing
4. Summary, keywords, and metadata generated
5. Processing status updated

---

# Queue / Processing Flow

```text
User Upload
     ↓
Save Document
     ↓
Background Worker Thread
     ↓
Process Content
     ↓
Generate:
- Summary
- Keywords
- Metadata
     ↓
Update Status
```

---

# Metadata Calculated

- Word count
- Character count
- Sentence count

---

# Error Handling

Implemented basic error handling for:
- invalid document IDs
- empty inputs
- processing failures

Failed processing updates document status to:
```text
failed
```

---

# Assumptions Made

- Documents are text-based input only
- SQLite used for simplicity
- Python threading used instead of Redis/Celery for lightweight local execution
- Basic keyword extraction implemented using simple text splitting
- Search implemented using case-insensitive keyword matching

---

# Screenshots

## Home Page

![Home](screenshots/home.png)

## Document Detail

![Detail](screenshots/detail.png)

## API Response

![API](screenshots/api.png)
