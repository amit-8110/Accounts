app/
│
├── config/                  # Projects Configs (Hyperparameters)
│   │
│   ├── app.json
│   │
│   ├── config.py
│   │
│   └── __init__.py
│
│
├── data/
│
│
├── modules/
│   │
│   └── auth/
│       │
│       ├── api/
│       │
│       ├── config/
│       │
│       ├── integrations/
│       │
│       ├── models/
│       │
│       ├── repository/
│       │
│       ├── schemas/
│       │
│       ├── service/
│       │
│       └── __init__.py
│
│
│
├── core/
│   │
│   ├── user.py
│   │
│   ├── security.py      # JWT, hashing
│   │
│   └── dependencies.py  # common FastAPI deps
│
│
├── shared/ # = reusable code; used by many modules.
│   │
│   ├── database.py
│   │
│   ├── security.py
│   │
│   ├── utils.py
│   │
│   └── dependencies.py
│
│
├── integrations/ # = connection to external systems. eg: payment, KYC
│
│
├── tests/
│
│
├── docs/                     # Documentation
│   │
│   ├── ARCHITECTURE.md       # Architecture Flow
│   │
│   ├── decisions/          # Key Decisions
│   │
│   ├── ROADMAP.md            # Future roadmap
│   │
│   ├── USAGE.md              # Key Decisions
│   │
│   └── VERSIONS.md           # Version history & features
│
│
├── scripts/                  # Build, deployment scripts
│
│
├── main.py # entry point
│
│
├── __init__.py
│
│
├── .env
│
│
├── .gitignore
│
│
├── requirements.txt           # Dependencies of projects
│
│
└── README.md                 # Project overview

