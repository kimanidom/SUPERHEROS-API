#  Superheroes API

## Author
Dominic Kimani

## Description
A Flask REST API for tracking heroes and their superpowers using SQLAlchemy ORM.
Supports full CRUD operations and many-to-many relationships.

## Features
- Heroes & Powers management
- Many-to-many relationships
- Validations
- JSON serialization
- RESTful routing

## Setup Instructions

1. Clone the repository
2. Create a virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Run migrations:
   flask db init
   flask db migrate
   flask db upgrade
5. Seed the database:
   python app/seed.py
6. Start server:
   python run.py

## API Endpoints
- GET /heroes
- GET /heroes/:id
- GET /powers
- GET /powers/:id
- PATCH /powers/:id
- POST /hero_powers

## License
MIT
