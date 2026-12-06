NGINX 3 SERVICES + SECURITY + CRUD HOMEWORK
===========================================

WHAT IS INCLUDED
---------------
1. Nginx reverse proxy
2. Service 1: Python Flask CRUD API with SQLite database
3. Service 2: sample web page
4. Service 3: sample web page
5. Basic Authentication security for Service 1
6. Docker Compose

SECURITY
--------
Service 1 is protected by Nginx HTTP Basic Authentication.
For this classroom demo:
  Username: student
  Password: student123

The password file is security/.htpasswd.
Do not use these demo credentials for a real application. Use HTTPS and stronger
credentials for real deployments.

START THE PROJECT
-----------------
1. Install Docker Desktop and start it.
2. Extract the ZIP.
3. Open the folder containing docker-compose.yml in VS Code.
4. Open terminal and run:

   docker compose up --build -d

5. Open:
   Main page: http://localhost:8080/
   Service 1 (login prompt): http://localhost:8080/service1/
   Service 2: http://localhost:8080/service2/
   Service 3: http://localhost:8080/service3/

CRUD OPERATIONS
--------------
All CRUD requests use:
  http://localhost:8080/service1/api/items

GET - Read all items:
  curl -u student:student123 http://localhost:8080/service1/api/items

POST - Create:
  curl -u student:student123 -X POST http://localhost:8080/service1/api/items ^
    -H "Content-Type: application/json" ^
    -d "{\"name\":\"Notebook\",\"description\":\"College item\"}"

PUT - Update item with ID 1:
  curl -u student:student123 -X PUT http://localhost:8080/service1/api/items/1 ^
    -H "Content-Type: application/json" ^
    -d "{\"name\":\"Updated Notebook\",\"description\":\"Updated description\"}"

DELETE - Delete item with ID 1:
  curl -u student:student123 -X DELETE http://localhost:8080/service1/api/items/1

These curl examples use Windows CMD line continuation (^).
For PowerShell, run each command on one line or use its backtick continuation.

CHECK AND STOP
--------------
Check containers:
  docker compose ps

View logs:
  docker compose logs

Stop containers:
  docker compose down

Stop and delete database volume (this deletes saved CRUD records):
  docker compose down -v

HOW IT WORKS
------------
Browser/curl -> Nginx port 8080
                    |
                    +-- /service1/ -> authentication -> Flask CRUD -> SQLite
                    +-- /service2/ -> Service 2
                    +-- /service3/ -> Service 3

CRUD means:
  Create = POST
  Read   = GET
  Update = PUT
  Delete = DELETE
