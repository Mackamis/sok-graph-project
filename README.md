
# Graph Explorer

Graph Explorer is a modular platform for working with graphs, featuring search, filtering, and an extensible plugin system for data sources and visualization.

## Team 5

- Lazar Jorgaćević – SV16/2024
- David Bekčić – SV10/2024
- Uroš Milovanović – SV78/2024
- Dmitrij Nikoljski – SV51/2024

## Installation

Requires Python 3.12+.

```bash
git clone https://github.com/Mackamis/sok-graph-project.git
cd sok-graph-project
python -m venv .venv
```

Activate the virtual environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows Git Bash: `source .venv/Scripts/activate`
- Linux/macOS: `source .venv/bin/activate`

Then install all components:

```bash
python -m pip install -r requirements.txt
```

## Tests

```bash
python -m pytest -v
```
