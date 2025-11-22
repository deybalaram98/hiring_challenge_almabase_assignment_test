# Spam Contacts
This project demonstrates a secure and scalable REST API for a Global Phone Directory.
It includes features such as user management, contact storage, spam reporting, and powerful search APIs.
This backend serves as the foundation for spam identification systems or global phone lookup services.
# Tech Stack
Django 5
Django REST Framework
SQLite (default for local development)
JWT Authentication (SimpleJWT)
Python 3.10+

# Project Structure
hiring-challenge/
│
├── app/
│   ├── api/
│   │   ├── router/
│   │   │   ├── contact.py
│   │   │   ├── scam.py
│   │   │   ├── search.py
│   │   │   └── user.py
│   │   │
│   │   ├── viewsets/
│   │   │   ├── contact.py
│   │   │   ├── scam.py
│   │   │   ├── search.py
│   │   │   └── user.py
│   │
│   ├── management/
│   │   └── __init__.py
│   │
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_remove_contact_name_...py
│   │   └── __init__.py
│   │
│   ├── models/
│   │   ├── contact.py
│   │   ├── scam.py
│   │   └── user.py
│   │
│   ├── serializers/
│   │   ├── input/
│   │   │   ├── contact.py
│   │   │   ├── scam.py
│   │   │   └── user.py
│   │   │
│   │   ├── output/
│   │   │   ├── contact.py
│   │   │   ├── scam.py
│   │   │   ├── search.py
│   │   │   └── user.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── asgi.py
│   ├── mixins.py
│   ├── settings.py
│   ├── urls.py
│   ├── utils.py
│   ├── wsgi.py
│
├── db.sqlite3
├── manage.py
├── requirements.txt
├── .gitignore
├── .gitattributes
└── README.md


# How to build project?

Create virtual environment

```shell (Need to do during setup only)
python -m venv venv
```

Active virtual environment

```shell
source venv/bin/activate
```

Install packages

```shell (Need to do during setup only)
pip install -r app/requirements.txt
```

Setup database (Need to do during setup only)

```shell
python manage.py makemigrations
python manage.py migrate
```

Run dev backend server

```shell
python manage.py runserver
```

The django app will run on http://localhost:8000

[Optional] Populate Database with test data

```shell
python manage.py populate
```

# Authentication
This project uses JWT (JSON Web Token) for secure authentication.
After login/signup, pass the token in headers:

API Endpoints
Signup

    POST /api/user/signup
Login

    POST /api/user/login
Contacts API

    POST /api/contact
Spam Reporting API

    POST /api/spam/
Search APIs

    Global Search (phone number/name)
    GET /api/search?q=<query>

    Search Details
    GET /api/search/detail/<uuid:id>/


# API Testing
# Test 1: User Signup

python manage.py shell -c "
from django.test import Client; import json;
c = Client();
r = c.post(
    '/api/user/signup',
    json.dumps({
        'first_name': 'Arjun',
        'last_name': 'Singh',
        'phone_number': '9000000001',
        'password': 'Test@123'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"

Output includes access_token and refresh_token


# Test 2: User Sign in

python manage.py shell -c "
from django.test import Client; import json;
c = Client();
r = c.post(
    '/api/user/login',
    json.dumps({
        'phone_number': '9000000001',
        'password': 'Test@123'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"


# Test 3: Create Contact

python manage.py shell -c "
from django.test import Client; import json;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.post(
    '/api/contact',
    json.dumps({
        'first_name': 'Rahul',
        'last_name': 'Sharma',
        'phone_number': '9990001111',
        'email': 'rahul@test.com'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"


# Test 4: Report Spam

python manage.py shell -c "
from django.test import Client; import json;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.post(
    '/api/spam/',
    json.dumps({
        'phone_number': '9990001111',
        'description': 'Spammer – fraud calls'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"

# Test 5: Global Search (Name / Phone)

  Search by phone number

python manage.py shell -c "
from django.test import Client;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.get('/api/search/?q=9990001111')
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"

  Search by name

python manage.py shell -c "
from django.test import Client;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.get('/api/search/?q=Rah')
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"



# Test 6: Search Details

python manage.py shell -c "
from django.test import Client;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.get('/api/search/detail/<UUID>/')
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"


# Test 7: Test Duplicate Spam Report

python manage.py shell -c "
from django.test import Client; import json;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.post(
    '/api/spam/',
    json.dumps({
        'phone_number': '9990001111',
        'description': 'Second spam report attempt'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"


# Test 8: Test Duplicate Contact Creation

python manage.py shell -c "
from django.test import Client; import json;
c = Client()
c.defaults['HTTP_AUTHORIZATION'] = 'Bearer <ACCESS_TOKEN>'

r = c.post(
    '/api/contact',
    json.dumps({
        'first_name': 'Rahul',
        'last_name': 'Sharma',
        'phone_number': '9990001111'
    }),
    content_type='application/json'
)
print('STATUS:', r.status_code)
print('RESPONSE:', r.content.decode())
"

# Features Implemented

1. Custom User Model

Authentication using phone_number

Password hashing

JWT token generation

2. Contacts Module

Save contacts under logged-in user

Prevent duplicate contacts

Output includes spam count

3. Spam Reporting

Any number can be marked as spam

One report per user per number

4. Search System

Search by phone number → exact match

Search by name → prefix + contains

Distinguishes between registered users and contacts

Shows spam score everywhere


# Submitted by
Balaram Dey

M.Tech CSE NIT Jamshedpur

2024pgcscs12






