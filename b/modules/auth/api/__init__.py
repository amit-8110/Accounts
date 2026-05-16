DOCS = """
Authentication API Layer

Purpose:
    Defines HTTP endpoints for authentication.

Folders:
    - api/          -> HTTP endpoints
        - endpoints/
            - user.py
            
        - router.py -> redirection point
        - __init__.py


Responsibilities:
    - receive requests
    - validate schemas
    - call services
    - return responses

Rules:
    - Keep thin
    - No business logic
    - No direct SQL queries
"""