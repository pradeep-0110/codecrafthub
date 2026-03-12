# CodeCraftHub 🚀

CodeCraftHub is a **simple REST API built with Python and Flask** that allows developers to track courses they want to learn.
The project is designed for **beginners learning REST APIs**, so it avoids databases and authentication and instead stores data in a **JSON file**.

---

# 📌 Features

* Flask REST API
* Full CRUD operations for courses
* JSON file storage (no database)
* Auto-generated course IDs
* Input validation
* Error handling for common mistakes
* Beginner-friendly code

Each course contains:

* `id`
* `name`
* `description`
* `target_date`
* `status`
* `created_at`

Valid status values:

```
Not Started
In Progress
Completed
```

---

# ⚙️ Installation

### 1. Clone or download the project

```
git clone <repository-url>
cd codecrafthub
```

or simply create a folder and add the project files.

---

### 2. Create a virtual environment

```
python -m venv .venv
```

Activate it:

**Windows**

```
.venv\Scripts\activate
```

**Mac/Linux**

```
source .venv/bin/activate
```

---

### 3. Install dependencies

The project uses a `requirements.txt` file:

```
Flask==3.0.0
Werkzeug==3.0.1
```

Install them with:

```
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the Flask server:

```
python app.py
```

You should see something similar to:

```
Running on http://127.0.0.1:5000
```

The API will now be available locally.

---

# 🌐 API Endpoints

Base URL:

```
http://localhost:5000
```

---

## Create Course

```
POST /api/courses
```

Example:

```
curl -X POST http://localhost:5000/api/courses \
-H "Content-Type: application/json" \
-d "{\"name\":\"Flask Basics\",\"description\":\"Learn Flask APIs\",\"target_date\":\"2026-04-01\",\"status\":\"Not Started\"}"
```

---

## Get All Courses

```
GET /api/courses
```

Example:

```
curl http://localhost:5000/api/courses
```

---

## Get Single Course

```
GET /api/courses/<id>
```

Example:

```
curl http://localhost:5000/api/courses/1
```

---

## Update Course

```
PUT /api/courses/<id>
```

Example:

```
curl -X PUT http://localhost:5000/api/courses/1 \
-H "Content-Type: application/json" \
-d "{\"name\":\"Flask Advanced\",\"description\":\"Advanced Flask\",\"target_date\":\"2026-04-10\",\"status\":\"In Progress\"}"
```

---

## Delete Course

```
DELETE /api/courses/<id>
```

Example:

```
curl -X DELETE http://localhost:5000/api/courses/1
```

---

# 🧪 Testing the API

Recommended testing order:

1. Create a course
2. Get all courses
3. Get a specific course
4. Update the course
5. Delete the course

You can test using:

* `curl`
* Postman
* Insomnia

---

# 🛠 Troubleshooting

### 1. "Not Found" error

Make sure you are using the correct endpoint:

```
http://localhost:5000/api/courses
```

Not just `/`.

---

### 2. Flask not installed

Run:

```
pip install -r requirements.txt
```

---

### 3. Port already in use

Change the port in `app.py`:

```
app.run(debug=True, port=5001)
```

---

### 4. courses.json missing

The application automatically creates `courses.json` if it does not exist.

---

# 📁 Project Structure

```
codecrafthub/
│
├── app.py
├── courses.json
├── requirements.txt
├── README.md
└── .venv/
```

**app.py**
Contains the Flask REST API.

**courses.json**
Stores course data.

**requirements.txt**
Lists Python dependencies.

**.venv**
Virtual environment for the project.

---

# 🎓 Learning Goals

This project helps beginners understand:

* REST API basics
* Flask routing
* HTTP methods (GET, POST, PUT, DELETE)
* JSON request and response handling
* Simple data persistence
* API testing with curl
