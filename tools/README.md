# Tools

Python scripts for deterministic execution. Each tool handles a specific task: API calls, data transformations, file operations, database queries, etc.

## Guidelines

- One script per task
- Keep scripts focused and testable
- Load credentials from `.env` using `python-dotenv` or `os.environ`
- Include error handling and clear exit codes
- Document expected inputs/outputs in a docstring at the top of each script
