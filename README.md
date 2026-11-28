-----------------------

# School API I

By the end of this assignment you will have a fully serviceable CRUD API with user authentication capabilities that will allow School staff to easily manage students and schollastic equipment.

## Student Model

In this assignment we will create a Student Django Model with the following fields

| field              | required | type          | example data         |
| ------------------ | -------- | ------------- | -------------------- |
| name               | True     | string        | John W. Watson       |
| student_email      | True     | string(email) | johnnyBoy@school.com |
| personal_email     | False    | string(email) | johnnyBoy@gmail.com  |
| locker_number      | True     | int           | 137                  |
| locker_combination | True     | string        | 37-68-98             |
| good_student       | True     | boolean       | True                 |

## Django Set Up

This project runs as **two containers** (Django and PostgreSQL) managed by Docker Compose, following the setup from the _Intro to Django_ lesson.

### 1. Project structure

Create the following structure at the root of this repository:

```bash
django-school-api/
├── db/
│   └── Dockerfile
├── server/
│   ├── Dockerfile
│   └── .dockerignore
└── docker-compose.yml
```

```bash
mkdir -p db server
touch db/Dockerfile server/Dockerfile server/.dockerignore docker-compose.yml
```

`db/Dockerfile`

```Dockerfile
FROM postgres:15

ENV POSTGRES_USER=cp_user
ENV POSTGRES_PASSWORD=password
ENV POSTGRES_DB=school_db

EXPOSE 5432

CMD ["postgres"]
```

`server/Dockerfile`

```Dockerfile
FROM python:3.15.2-slim-trixie

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

`server/.dockerignore`

```
.venv/
__pycache__/
db.sqlite3
```

`docker-compose.yml`

```yml
services:
  db:
    build: ./db
    ports:
      - "5433:5432"
    volumes:
      - school_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U cp_user -d school_db"]
      interval: 5s
      timeout: 5s
      retries: 10

  backend:
    build: ./server
    ports:
      - "8000:8000"
    volumes:
      - ./server:/app
    depends_on:
      db:
        condition: service_healthy

volumes:
  school_data:
```

### 2. Virtual environment and Django project

Everything Python related lives inside `server`. Create and activate a virtual environment there:

```bash
cd server

#creating and activating venv
python3 -m venv .venv && source .venv/bin/activate
```

Install Django and psycopg (the driver Django uses to speak with PostgreSQL), then record your dependencies:

```bash
pip install django "psycopg[binary]"
pip freeze > requirements.txt
```

Create the project and the student app. **Don't forget the period!**

```bash
django-admin startproject school_proj .
python manage.py startapp student_app
```

### 3. Configure `settings.py`

- Add `student_app` under `INSTALLED_APPS`.
- Set `ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']`
- Replace SQLite with the PostgreSQL service:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'school_db',
        'USER': 'cp_user',
        'PASSWORD': 'password',
        'HOST': 'db',
        'PORT': '5432',
    }
}
```

`HOST` is `db` because that is the **service name** in `docker-compose.yml`, and `PORT` is `5432` because Django talks to PostgreSQL container-to-container.

### 4. Start the containers

From the root of the repository (where `docker-compose.yml` lives):

```bash
docker compose up -d --build
```

Django commands must run **inside** the `backend` container:

```bash
docker compose exec backend bash
```

Once the Student Model is completed, makemigrations and migrate to the school_db (inside the container)

```bash
python manage.py makemigrations
python manage.py migrate
```

When you are done for the day, run `docker compose down` (add `-v` only if you want to delete the database).

> Whenever you `pip install` a new package, run `pip freeze > requirements.txt` in `server/` and then `docker compose up -d --build`.

## Running Tests

Replace the `test.py` file inside your app with the `test.py` file already attached to this repository.

Now you can run the test suite by typing the following **inside the `backend` container**

```bash
  python manage.py test
```

- `.` means a test passed
- `E` means an unhandled error populated on a test
- `F` means a test completely failed to run

---

---

# School API II

By the end of this assignment you will have a fully serviceable CRUD API with user authentication capabilities that will allow School staff to easily manage students and scholastic equipment.

## Student Model

In this assignment we will extend the application of the Student Models fields by specifying which fields should or should not be unique and assigning default values.

| field              | required | type    | example data         | unique | default    |
| ------------------ | -------- | ------- | -------------------- | ------ | ---------- |
| name               | True     | string  | John W. Watson       | False  | None       |
| student_email      | True     | string  | johnnyBoy@school.com | True   | None       |
| personal_email     | False    | string  | johnnyBoy@gmail.com  | True   | None       |
| locker_number      | True     | int     | 137                  | True   | 110        |
| locker_combination | True     | string  | 37-68-98             | False  | "12-12-12" |
| good_student       | True     | boolean | True                 | False  | True       |

## Student Model Methods

Now that we've added some more details to our student table we can begin adding some methods to this model class:

- str\_\_ Method: Returns student name, student email, and locker number as such "John W. Watson - johnnyBoy@school.com - 137"
- locker_reassignment method: Takes in an int representing the new locker number and will change a students "locker_number" property to said value
- student_status method: Takes in a bool representing if a student is a good student and changes a students "good_student" property to said value

## Running Tests

Replace the `test.py` file inside your app with the `test.py` file already attached to this repository.

Now you can run the test suite by typing the following

```bash
  python manage.py test
```

- `.` means a test passed
- `E` means an unhandled error populated on a test
- `F` means a test completely failed to run

## Running with Docker Compose

This project runs as two containers, **Django** (`server/`) and **PostgreSQL** (`db/`), started together with Docker Compose. Run every command below from the root of this repository (where `docker-compose.yml` lives).

```bash
# build the images and start both containers in the background
docker compose up -d --build

# open a shell inside the Django container
docker compose exec backend bash
```

Django commands must run **inside** the `backend` container, because `settings.py` reaches the database through the host name `db`:

```bash
# DOCKER CONTAINER TERMINAL
python manage.py migrate
python manage.py test
```

The API is served at [http://localhost:8000](http://localhost:8000). Useful commands:

| Command                          | What it does                                                   |
| -------------------------------- | -------------------------------------------------------------- |
| `docker compose ps`              | Lists the containers and their status                          |
| `docker compose logs -f backend` | Follows Django's output                                        |
| `docker compose down`            | Stops and removes the containers (the database volume is kept) |
| `docker compose down -v`         | Same, but also **deletes** the database volume                 |

> Whenever you `pip install` a new package, run `pip freeze > requirements.txt` inside `server/` (with your virtual environment active) and then `docker compose up -d --build` so the image gets the new package.

---

# School API III

By the end of this assignment you will have a fully serviceable CRUD API with user authentication capabilities that will allow School staff to easily manage students and scholastic equipment.

## Student Model

In this assignment we will extend the application of the Student Models fields by validating data entry to either custom or built in validators.

| field              | required | type    | example data         | unique | default    | validator/s                          |
| ------------------ | -------- | ------- | -------------------- | ------ | ---------- | ------------------------------------ |
| name               | True     | string  | John W. Watson       | False  | None       | custom regex format                  |
| student_email      | True     | string  | johnnyBoy@school.com | True   | None       | custom regex to end in '@school.com' |
| personal_email     | False    | string  | johnnyBoy@gmail.com  | True   | None       | None                                 |
| locker_number      | True     | int     | 137                  | True   | 110        | MinVal = 1 and MaxVal = 200          |
| locker_combination | True     | string  | 37-68-98             | False  | "12-12-12" | custom regex format                  |
| good_student       | True     | boolean | True                 | False  | True       | None                                 |

- Custom Validators
  - validate_name_format: Only accepts string in the following format "First M. Last"
    - Validation Error: 'Name must be in the format "First Middle Initial. Last"'
  - validate_school_email: Only accepts string ending with "@school.com"
    - Validation Error: 'Invalid school email format. Please use an email ending with "@school.com".'
  - validate_combination_format: Only accepts string in the following format "12-12-12" (Ensures there are numbers only)
    - Validation Error: 'Combination must be in the format "12-12-12"'

## Running Tests

Replace the `test.py` file inside your app with the `test.py` file already attached to this repository.

Now you can run the test suite by typing the following

```bash
  python manage.py test
```

- `.` means a test passed
- `E` means an unhandled error populated on a test
- `F` means a test completely failed to run

## Running with Docker Compose

This project runs as two containers, **Django** (`server/`) and **PostgreSQL** (`db/`), started together with Docker Compose. Run every command below from the root of this repository (where `docker-compose.yml` lives).

```bash
# build the images and start both containers in the background
docker compose up -d --build

# open a shell inside the Django container
docker compose exec backend bash
```

Django commands must run **inside** the `backend` container, because `settings.py` reaches the database through the host name `db`:

```bash
# DOCKER CONTAINER TERMINAL
python manage.py migrate
python manage.py test
```

The API is served at [http://localhost:8000](http://localhost:8000). Useful commands:

| Command                          | What it does                                                   |
| -------------------------------- | -------------------------------------------------------------- |
| `docker compose ps`              | Lists the containers and their status                          |
| `docker compose logs -f backend` | Follows Django's output                                        |
| `docker compose down`            | Stops and removes the containers (the database volume is kept) |
| `docker compose down -v`         | Same, but also **deletes** the database volume                 |

> Whenever you `pip install` a new package, run `pip freeze > requirements.txt` inside `server/` (with your virtual environment active) and then `docker compose up -d --build` so the image gets the new package.

---

# School API IV

By the end of this assignment you will have a fully serviceable CRUD API with user authentication capabilities that will allow School staff to easily manage students and scholastic equipment.

## Student Model

In this assignment we will write the following Django Serializers that will return the following example response for a single Student instance:

- StudentSerializer

```json
{
  "name": "John W. Watson",
  "student_email": "thisIsAnEmail@school.com",
  "locker_number": 13
}
```

- StudentAllSerializer

```json
{
  "name": "John W. Watson",
  "student_email": "thisIsAnEmail@school.com",
  "personal_email": "thisIsAnEmail@gmail.com",
  "locker_number": 13,
  "locker_combination": "12-33-44",
  "good_student": true
}
```

## Running Tests

Replace the `test.py` file inside your app with the `test.py` file already attached to this repository.

Now you can run the test suite by typing the following

```bash
  python manage.py test
```

- `.` means a test passed
- `E` means an unhandled error populated on a test
- `F` means a test completely failed to run

## Running with Docker Compose

This project runs as two containers, **Django** (`server/`) and **PostgreSQL** (`db/`), started together with Docker Compose. Run every command below from the root of this repository (where `docker-compose.yml` lives).

```bash
# build the images and start both containers in the background
docker compose up -d --build

# open a shell inside the Django container
docker compose exec backend bash
```

Django commands must run **inside** the `backend` container, because `settings.py` reaches the database through the host name `db`:

```bash
# DOCKER CONTAINER TERMINAL
python manage.py migrate
python manage.py test
```

The API is served at [http://localhost:8000](http://localhost:8000). Useful commands:

| Command                          | What it does                                                   |
| -------------------------------- | -------------------------------------------------------------- |
| `docker compose ps`              | Lists the containers and their status                          |
| `docker compose logs -f backend` | Follows Django's output                                        |
| `docker compose down`            | Stops and removes the containers (the database volume is kept) |
| `docker compose down -v`         | Same, but also **deletes** the database volume                 |

> Whenever you `pip install` a new package, run `pip freeze > requirements.txt` inside `server/` (with your virtual environment active) and then `docker compose up -d --build` so the image gets the new package.

---
