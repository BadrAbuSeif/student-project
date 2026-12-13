# Student Management API

A CRUD API for managing students, built with FastAPI, MySQL and Docker.

## Run

1. Clone the repository:

```bash
git clone https://github.com/BadrAbuSeif/student-project.git
cd student-project
```

2. Create a `.env` file in the project root:

```env
MYSQL_ROOT_PASSWORD=change_me_root
MYSQL_DATABASE=student_db
MYSQL_USER=student_user
MYSQL_PASSWORD=change_me
DATABASE_URL=mysql+pymysql://student_user:change_me@db:3306/student_db
```

3. Start the containers:

```bash
docker compose up --build
```

4. Open http://localhost:8000/docs

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/students` | List all students |
| GET | `/students/{student_id}` | Get one student |
| POST | `/students` | Add a student |
| PATCH | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |
