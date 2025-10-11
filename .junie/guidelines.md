Project development guidelines (advanced, project-specific)

Scope and current state
- Language/runtime: Python >= 3.12
- Packaging: PEP 621 pyproject.toml managed with uv (uv.lock present), using src-layout
- CLI entry point: src/main.py (not yet exposed as an installed console script)
- Libraries declared: rich, typer (not yet used in main), dev tools: pytest, pytest-mock, flake8 under dependency-groups.dev
- Repo layout (short):
  - src/ — all source files
    - main.py — simple script printing a greeting
  - README.md — high-level intent
  - TODO.md — note to add a console command "termi" wired to main
  - pyproject.toml — dependencies, dev groups, and src-layout configuration
  - uv.lock — locked resolution for uv

Build and environment setup
Recommended: use uv to ensure dependency groups (including dev) resolve consistently with the lock file.
- Install uv if needed: see https://docs.astral.sh/uv/
- Create a virtual environment and sync all dependencies (including dev):
  uv venv
  . .venv/bin/activate  # or the platform-specific activation script
  uv sync --all-groups  # installs runtime + dev deps using uv.lock

Notes:
- The dev dependencies are defined under [dependency-groups]. pip does not understand dependency groups, so use uv for a one-shot install. If you must use pip:
  - Runtime only: pip install -e .
  - Dev tools: pip install pytest pytest-mock flake8
- Python version must be 3.12+ (enforced by pyproject).

Running the app
- Direct module execution (current state):
  python src/main.py
  # expected output:
  # Hello from termi!

- Future (recommended) console script: The TODO.md suggests a "termi" command. To implement with minimal churn later:
  1) Convert to a package layout:
     mkdir -p src/termi && git mv src/main.py src/termi/__main__.py
  2) Add an entry point in pyproject.toml:
     [project.scripts]
     termi = "termi.__main__:main"
  3) Install editable and run:
     uv sync --all-groups
     termi
  Keeping the current src-layout is fine for early prototyping; tests can still execute the script reliably (see Testing below).

Testing
Framework: pytest (already declared in dev group). The project currently has no committed tests; below are the conventions and a verified example.

Conventions
- Test discovery: files named test_*.py under tests/ by default.
- For script-style entry points (like src/main.py), prefer exercising them via runpy to simulate python src/main.py without import path coupling.

How to run all tests
- With uv-managed environment activated:
  pytest -q

How to add and run a new test (example)
- Create tests/test_main.py with the following content:
  def test_main_prints(capsys):
      import runpy
      # run the script as if executed via "python src/main.py"
      runpy.run_path("src/main.py", run_name="__main__")
      captured = capsys.readouterr()
      assert "Hello from termi!" in captured.out

- Then run:
  pytest -q

Verification performed
- The above example test was created locally, executed (1 passed), and subsequently removed in order to keep the repo clean per the issue instructions. You can recreate it verbatim to reproduce.

Adding more tests
- For functions moved into a package/module (recommended as the CLI evolves), you can import them directly in tests. Until then, use runpy for script-level behaviors.
- Use pytest-mock for monkeypatching IO, environment variables, or network boundaries.
- Capture stdout/stderr via capsys to assert CLI output.

Code style, linting, and quality gates
- Linting: flake8 is included in dev deps. Run it with:
  flake8 .
- Style: follow PEP 8 unless project-specific conventions are established. Prefer explicit typing in new code; enable mypy in the future if type checks become necessary.
- Logging & output:
  - Use rich for user-facing console output when you start building an interactive UI.
  - Keep print statements only in the script boundary; business logic should return values to ease testing.

Developer notes and tips
- Import paths during tests: Because main.py is at the repo root (no package), importing main in tests may fail depending on runner CWD. Using runpy.run_path("src/main.py", run_name="__main__") avoids sys.path fiddling.
- Transitioning to Typer: When you’re ready to build a multi-command CLI:
  import typer
  app = typer.Typer()
  @app.command()
  def run():
      ...
  if __name__ == "__main__":
      app()
  This pairs well with a [project.scripts] entry for a stable console command.
- Lockfile discipline: If you change dependencies, prefer uv add/remove and commit the updated uv.lock to keep reproducibility.

Troubleshooting
- ModuleNotFoundError: main during pytest: run tests from the repo root or use the runpy approach above.
- Different Python version: ensure the virtualenv is 3.12+; uv will respect the constraint.

Release/packaging (future)
- Once the package structure is in place, add a console script via [project.scripts], and consider semantic versioning with tags. Continuous testing can be wired via a simple CI matrix running uv sync --all-groups && pytest -q.
