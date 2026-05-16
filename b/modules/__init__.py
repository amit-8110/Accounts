DOCS = """
Feature Modules Layer

Purpose:
    Contains all independent business modules.

Each module should contain:
    - api/          -> HTTP endpoints
        - endpoints/
            - user.py
            
        - router.py
        - __init__.py
        
    - config/
    - service/      -> business logic
        - api/
        
    - repository.py   -> database operations
    - models/       -> database tables
    - schemas/      -> request/response types
        - api/
        - db/
        
    - integrations/ -> external service connections
    - docs/
        - auth.md # about this module
        - dependency.txt -> all dependency on external things to fully micro-service
        

Architecture Rule:
    API -> Service -> Repository -> Database

Modules should remain:
    - isolated
    - loosely coupled
    - independently understandable
"""