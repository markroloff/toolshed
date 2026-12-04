# toolshed

To run:
- Open the project in VS Code
  - Note: Docker Desktop and the Dev Containers extension must be installed
- Open the command palette (Ctrl+Shift+P) and run Dev Containers: Reopen in Container
- `cp .env.example .env` and update `TOOLSHED_OWNER` with your name
- To run without environment variables: `uv run toolshed`
- To run with environment variables: `uv run --env-file .env toolshed`
