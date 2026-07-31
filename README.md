# Productivity Task Tracker API

## Project Description

The Productivity Task Tracker API is a RESTful backend application built with Flask that allows users to securely manage their personal tasks. It uses session-based authentication so users can only access and modify their own tasks.

The API supports:

- User registration
- User login and logout
- Session authentication
- Create, Read, Update and Delete (CRUD) operations for tasks
- Task pagination

---

## Technologies Used

- Python
- Flask
- Flask RESTful
- Flask SQLAlchemy
- Flask Migrate
- Flask Bcrypt
- SQLite
- Faker

---

# Installation Instructions

### 1. Clone the repository

```bash
git clone git@github.com:Amos-44/productivity-app-backend.git
cd productivity-app-backend
```

### 2. Install dependencies

```bash
pipenv install
```

### 3. Activate the virtual environment

```bash
pipenv shell
```

### 4. Initialize migrations

```bash
flask db init
```

### 5. Create the migration

```bash
flask db migrate -m "Initial migration"
```

### 6. Apply the migration

```bash
flask db upgrade
```

### 7. Seed the database

```bash
python seed.py
```

---

# Run Instructions

Start the Flask application by running:

```bash
python app.py
```

The server will start on:

```
http://127.0.0.1:5555
```

---

# Demo Login

After seeding the database you can log in using:

**Username**

```
demo_user
```

**Password**

```
password123
```

---

# API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/signup` | Register a new user and automatically log them in. |
| POST | `/login` | Log in an existing user. |
| DELETE | `/logout` | Log out the current user. |
| GET | `/check_session` | Check whether a user is currently logged in. |
| GET | `/tasks` | Retrieve all tasks belonging to the logged-in user with pagination. |
| POST | `/tasks` | Create a new task. |
| PATCH | `/tasks/<task_id>` | Update a task owned by the logged-in user. |
| DELETE | `/tasks/<task_id>` | Delete a task owned by the logged-in user. |

---

# Pagination

The **GET /tasks** endpoint accepts the following query parameters:

```
GET /tasks?page=1&per_page=10
```

Example response includes:

- tasks
- total
- page
- pages
- has_next
- has_prev

---

# Features

- Secure password hashing using Flask-Bcrypt
- Session-based authentication
- User authorization
- Full CRUD operations
- Pagination support
- SQLite database
- Flask-Migrate database migrations
- Faker-generated sample data

---

# Author

**Amos Kiplangat**
