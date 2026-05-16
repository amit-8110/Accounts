DOCS = """
External Integrations Layer

Purpose:
    Centralized integrations with external systems.

Examples:
    - payment gateways
    - KYC providers
    - Redis
    - AWS services
    - email providers

Difference:
    modules/*/integrations.py
        -> module-specific integrations

    integrations/
        -> reusable global integrations
"""