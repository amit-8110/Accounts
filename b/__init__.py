DOCS = '''
Project Root

    Main backend application container.

Architecture Style:
    - Modular Monolith
    - Feature-Based Structure
    - Service + Repository Pattern

Flow:
Client
    -> API Layer
    -> Service Layer
    -> Repository Layer
    -> Database

Main Parts:
    - modules/      = feature modules
    - core/         = app-wide business engine
    - shared/       = reusable infrastructure
    - integrations/ = external systems
    - config/       = configuration management

Goal:
    Keep modules isolated, maintainable, and scalable.
'''
