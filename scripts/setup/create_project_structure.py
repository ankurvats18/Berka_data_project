from pathlib import Path

# Project folders
folders = [
    ".github/workflows",
    "config",
    "data/bronze",
    "data/silver",
    "data/gold",
    "data/reference",
    "data/archive",
    "data/exports",
    "docs/architecture",
    "docs/diagrams",
    "docs/notes",
    "logs/pipeline",
    "logs/spark",
    "logs/python",
    "logs/sql",
    "notebooks",
    "scripts/setup",
    "scripts/database",
    "scripts/utilities",
    "sql/schema",
    "sql/seed",
    "sql/ddl",
    "sql/dml",
    "sql/views",
    "sql/functions",
    "sql/procedures",
    "sql/interview",
    "sql/solutions",
    "src/common",
    "src/ingestion",
    "src/transformation",
    "src/analytics",
    "src/validation",
    "src/pipelines",
    "src/utilities",
    "tests/unit",
    "tests/integration",
    "tests/performance",
]

# Project files
files = [
    ".gitignore",
    "README.md",
    "requirements.txt",
    "LICENSE",
    "pyproject.toml",
    "config/dev.yaml",
    "config/test.yaml",
    "config/prod.yaml",
]

# Create folders
for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

# Create files
for file in files:
    Path(file).touch(exist_ok=True)

print("✅ Banking Data Engineering Lab structure created successfully!")