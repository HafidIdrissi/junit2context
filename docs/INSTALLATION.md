# Installation troubleshooting

Use an **editable virtual environment** to develop from a checkout: edits to the
source take effect without reinstalling. Use **pipx** if you just want the
`junit2context` command: pipx installs the app in its own environment and exposes
the command on your shell's `PATH`. There is no PyPI release yet; use the
[Git installation instructions](../README.md#try-it).

## `externally-managed-environment`

Your package manager protects the system Python. Use an isolated environment
instead of overriding that protection. For an editable install, run these from
the root of your clone:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/python -m junit2context --version
```

On Windows (PowerShell), use the same environment's interpreter under
`Scripts`. Neither set of commands requires activation.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m junit2context --version
```

If your OS Python cannot create a virtual environment, check your OS's Python
installation instructions for its venv support. If you only need the app, use
[pipx](https://pipx.pypa.io/stable/how-to/install-pipx.html) instead.

## `command not found` or PowerShell's “not recognized”

- **Editable install:** From your clone, use the virtual environment's
  `python -m junit2context` command above. A bare `junit2context` may not be on
  your `PATH`.
- **pipx:** Run `pipx list` and look for the `junit2context` app. If it is
  listed but the command is missing, run `pipx ensurepath`, then open a new
  terminal and try `junit2context --version`. If it is not listed, use the
  Git install command in the README.

To repair a pipx installation from Git, run the following. The `show` command
inspects the package inside pipx's environment. Reinstall uses the saved Git
source; for an unpinned install, that can pick up newer code.

```text
pipx runpip junit2context show junit2context
pipx reinstall junit2context
junit2context --version
```

## `No module named junit2context`

Run the following with the same Python you used to invoke the module. It shows
the interpreter's path and whether the package is installed there.

```text
python -c "import sys; print(sys.executable)"
python -m pip show junit2context
```

For an editable install, replace `python` with the virtual environment's
interpreter shown above. If `pip show` still cannot find the package, rerun the
editable install using that interpreter. A pipx install does **not** make the
module importable from your regular Python; use the `junit2context` command.
