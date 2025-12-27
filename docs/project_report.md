# Technical Report: Distributed gRPC Course Microservice

**Project Title:** Course Management Microservice (Distributed Systems)  
**Presented by:** [Your Name/Team]  
**Technologies:** Python, Django, gRPC, MySQL (XAMPP), Django REST Framework  

---

## 1. Introduction
This project implements a **Course Management Microservice** as part of a distributed system. The microservice serves two primary roles: enabling administrators to manage a catalogue of courses (Free and Paid) and allowing clients to browse and access these courses. It features a dual-protocol backend supporting both **gRPC** for high-performance internal communication and **REST** for frontend/mobile integration.

## 2. System Architecture
The microservice is built using a decoupled architecture, ensuring scalability and interoperability within a larger system of 5 personas/services.

### 2.1 Microservice Components
- **Core backend:** Django 5.2.4 with MySQL (XAMPP).
- **gRPC Interface:** High-speed binary protocol for service-to-service communication.
- **REST Interface:** JSON-based API for frontend and external testing (Postman).
- **Database:** Relational storage using MySQL to persist course metadata and URLs.

### 2.2 Functional Flow
- **Admin Role:** Can Create, Read, Update, and Delete (CRUD) courses via gRPC or the Django Admin Dashboard.
- **Client Role:** Can list all courses. 
    - **Free Courses:** Provide a direct `download_url`.
    - **Paid Courses:** Return a `payment_redirect_url` pointing to a dedicated Payment Server.

---

## 3. Implementation Details

### 3.1 Data Model (MySQL)
The `Course` entity consists of the following attributes:
- `title` (String): Name of the course.
- `description` (Text): Detailed summary.
- `is_free` (Boolean): Flag to differentiate payment types.
- `price` (Decimal): Cost of the course (defaults to 0 for free ones).
- `download_url` (URL): Direct link for free content.

### 3.2 gRPC Service Definition (`courses.proto`)
The service definition defines binary contracts for the following operations:
- `AddCourse`: Creation of new content.
- `ListCourses`: Retrieval of the full catalogue.
- `GetCourse`: Specific lookup by ID.
- `UpdateCourse`: Content modification.
- `DeleteCourse`: Removal of content.

### 3.3 REST API Layer
Exposes endpoints under `/api/courses/` using **Django REST Framework**.
- **Serializers:** Custom logic handles the conditional exposure of URLs based on the `is_free` status.
- **Interoperability:** Allows standard HTTP clients (Browser, Postman) to interact with the microservice.

---

## 4. Administrative Features
Administration is handled through two channels:
1. **Django Admin Interface:** A user-friendly web interface located at `http://localhost:8000/admin/`.
2. **Programmatic CRUD:** Fully implemented gRPC methods (`UpdateCourse`, `DeleteCourse`) allowing external admin services to control the data.

---

## 5. Verification and Testing
A dedicated test suite (`test_client.py`) was executed to validate the system integrity.

### 5.1 Test Results
The test client successfully performed the following cycle:
1. **Creation:** Successfully injected a free gRPC course and a paid Microservices course.
2. **Verification:** Confirmed that the database persisted the records in MySQL.
3. **Logic Check:** Verified that the "Payment Redirect" logic accurately triggered for paid content while providing direct links for free content.

### 5.2 Sample Output
```text
--- Adding Free Course ---
Added: Introduction to gRPC (Free) (ID: 1)

--- Adding Paid Course ---
Added: Advanced Microservices (Paid) (ID: 2)

--- Listing All Courses ---
- Introduction to gRPC (Free) [Free] -> URL: example.com/download
- Advanced Microservices (Paid) [Paid] -> Redirect to: localhost:50052/pay
```

---

## 6. How to Run
1. **Database:** Ensure MySQL is active on XAMPP and `sara_courses_db` is created.
2. **Migrations:** Run `python manage.py migrate`.
3. **Servers:**
    - Run REST/Admin: `python manage.py runserver`
    - Run gRPC: `python grpc_server.py`
4. **Client Testing:** Execute `python test_client.py`.

---
*Note: This document is formatted for A4 PDF conversion.*
