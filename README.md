# Termi

An experimental, Typer- and prompt-toolkit–based CLI playground for building an advanced terminal UI. The app currently provides a REPL-style interface with basic slash-command completion and a status toolbar.

## Prerequisites
- Python 3.12+
- uv (recommended) — a fast Python package manager that manages your virtualenv and installs using the `uv.lock` lockfile.
  - Install instructions: https://docs.astral.sh/uv/

## Why uv?
This project uses a PEP 621 `pyproject.toml` and commits a `uv.lock` file for reproducible installs. We define runtime dependencies under `[project.dependencies]` and development tools under `[dependency-groups.dev]`. Using `uv` ensures both runtime and dev dependencies are installed exactly as locked, with one command.

Key files:
- `pyproject.toml`: project metadata, Python version (>=3.12), dependencies, and console script entry point
- `uv.lock`: fully resolved, pinned dependencies for reproducible installs
- `src/`: source code (src-layout)

## Quick start (recommended with uv)
```bash
# 1) Create and activate a dedicated virtual environment
uv venv
. .venv/bin/activate  # Windows: .venv\\Scripts\\activate

# 2) Install all dependencies (runtime + dev) according to uv.lock
uv sync --all-groups

# 3) Run the CLI (installed as a console script)
termi --help
termi run
```

Notes:
- The console command `termi` is exposed via `[project.scripts]` in `pyproject.toml`:
  ```toml
  [project.scripts]
  termi = "main:main"
  ```
  The target callable `main` is defined in `src/main.py` and initializes the Typer app.
- If you prefer not to install the console script, you can run directly via Python:
  ```bash
  python src/main.py --help
  python src/main.py run
  ```

## Terminal libraries used
- Typer — command-line application framework used to declare commands and options and to auto-generate `--help`.
  - Docs: https://typer.tiangolo.com/
- prompt-toolkit — interactive terminal UI toolkit used for the REPL experience:
  - We use `PromptSession`, a custom `Completer` for slash commands, a dynamic bottom toolbar, and the alternate screen buffer via `create_output()`.
  - We render formatted output via `print_formatted_text` with `HTML` fragments.
  - Docs: https://python-prompt-toolkit.readthedocs.io/

Note: Typer builds on Click under the hood; you’ll see Click installed transitively via the lockfile.

## Project layout
```
termi/
├─ src/
│  └─ main.py            # Typer app entrypoint (invoked by console script)
├─ pyproject.toml        # PEP 621 config, dependencies, scripts
├─ uv.lock               # Reproducible dependency lockfile
├─ README.md
└─ TODO.md
```

## Development workflow
After activating the uv-managed virtualenv and running `uv sync --all-groups`:

- Run the app during development:
  ```bash
  termi run
  # or
  python src/main.py run
  ```

- Run tests (pytest is included in the `dev` dependency group):
  ```bash
  pytest -q
  ```

- Lint with flake8:
  ```bash
  flake8 .
  ```

### Dependency management
- Add or remove a dependency:
  ```bash
  # runtime dep
  uv add some-package

  # dev-only dep
  uv add --group dev some-dev-package

  # remove
  uv remove some-package
  ```
  Commit the updated `pyproject.toml` and `uv.lock` after changes.

### If you must use pip (not recommended)
`pip` does not understand dependency groups from `pyproject.toml`. If uv is unavailable:
```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .                # runtime deps only
pip install pytest pytest-mock flake8  # dev tools
```

## Troubleshooting
- Python version errors: Ensure your environment is Python 3.12+; uv will respect the constraint in `pyproject.toml`.
- Command not found: `termi`: Ensure you activated the virtualenv and ran `uv sync --all-groups` so the console script is installed into the venv.
- On Windows PowerShell, use `.venv\\Scripts\\Activate.ps1` to activate the environment.

## Repository
- GitHub: https://github.com/svetzal/termi