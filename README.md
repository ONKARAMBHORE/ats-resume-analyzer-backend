# ATS Resume Analyzer Backend

## 📌 Overview

ATS Resume Analyzer Backend is a Django REST Framework based backend application that analyzes resumes against job descriptions and calculates an ATS (Applicant Tracking System) score.

The system allows users to upload resumes, extract resume information, create job descriptions, compare resumes with jobs, identify matching and missing skills, calculate ATS scores, generate reports, and view analysis statistics through dashboard APIs.

This project currently uses a rule-based ATS analysis approach. AI integration can be added as a future enhancement.

---

## 🚀 Features

- User Registration and Login
- JWT Authentication
- Resume Upload
- PDF Resume Parsing
- DOCX Resume Parsing
- Resume Text Extraction
- Email Extraction
- Phone Number Extraction
- Skills Extraction
- Education Extraction
- Experience Extraction
- Project Extraction
- Certification Extraction
- Job Description Management
- Keyword Matching
- Skills Matching
- Missing Skills Detection
- Missing Keywords Detection
- ATS Match Percentage
- Resume Score
- Score Category
- Section-wise Scoring
- Analysis History
- PDF Report Generation
- Report History
- Dashboard APIs
- Swagger/OpenAPI Documentation
- API Testing

---

## 🛠️ Tech Stack

### Backend

- Python
- Django
- Django REST Framework

### Authentication

- JWT Authentication
- Simple JWT

### Database

- PostgreSQL / SQLite

### Resume Parsing

- pdfplumber
- python-docx

### PDF Reports

- ReportLab

### API Documentation

- Swagger/OpenAPI
- drf-spectacular

### Testing

- Django Test Framework
- Pytest
- pytest-django

### Development Tools

- Git
- GitHub
- Postman
- VS Code

---

