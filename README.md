# Productivity API

## Description
Flask API with JWT authentication and user-owned notes.

## Setup
pipenv install
pipenv shell

flask db init
flask db migrate -m "init"
flask db upgrade

python seed.py

## Run
python run.py

## Endpoints

POST /signup  
POST /login  
GET /me  

POST /notes  
GET /notes?page=1  
PATCH /notes/<id>  
DELETE /notes/<id>  

## Features
- JWT Auth
- Protected routes
- CRUD notes
- Pagination