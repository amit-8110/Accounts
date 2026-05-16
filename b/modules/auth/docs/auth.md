# Authentication Module

## Responsibilities
    - login
    - registration
    - sessions

## Main Files
    - api.py
    - service.py
    - repository.py

## Flows

### Login
    1. validate request
    2. fetch user
    3. verify password
    4. create session
    5. return token

## Dependencies
    - shared/hash.py
    - core/security.py