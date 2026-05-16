DOCS = """
Authentication Module

Responsibilities:
    - login
    - registration
    - sessions
    - token handling
    - password verification
    - authentication workflows

Internal Flow:
    api/
        -> receives request

    service.py
        -> handles business logic and api functions

    repository.py
        -> handles DB operations

    integrations.py
        -> handles external auth services

Rules:
    - API layer stays thin
    - Business logic belongs in service
    - Repository only handles database access
"""