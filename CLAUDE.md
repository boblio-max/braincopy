# Braincopy

Braincopy maps the five biological regions of the human brain onto a Python AI framework: telencephalon (reasoning via `g4f` + neuroplasticity graph), diencephalon (relay + physiological state), mesencephalon (sensory via PyTorch), metencephalon (motor coordination), and myelencephalon (autonomic via `psutil`). It is a single-process interactive console that takes text sensory input and optionally inspects the neuron graph.

## Build / Test / Lint Commands

- Install: `pip install -r requirements.txt`
- Build: not applicable (interpreted Python)
- Test: no tests are defined — run interactively
- Lint: not configured
- Dev / run: `python main.py` (then type input, `inspect neurons`, or `sleep`)

## Code Style Rules

- Language/version: Python 3.10+
- Paradigm: class-based modules that mirror brain regions; top-level `main.py` orchestrates
- Types: light type hints, mostly untyped
- Formatting: PEP 8 (no formatter configured)
- Imports / module style: flat module layout — each brain region is a top-level `.py` file
- Dependencies: `g4f`, `torch`, `torchvision`, `psutil` (see `requirements.txt`)

## Verification Criteria

Before claiming any task done, Claude MUST:
1. Run `python -c "import brain, diencephalon, mesencephalon, metencephalon, myelencephalon, neuroplasticity"` to confirm all modules import without errors.
2. Confirm `pip install -r requirements.txt` succeeds in a clean virtualenv.
3. Smoke-run `python main.py` non-interactively (or under `timeout 2 python main.py </dev/null`) to confirm it boots without an unhandled exception.
4. Report the exact commands run and their outcomes in the final message.

## GitHub account rule (AGENCY-ACCOUNT-RULE)
This folder is a PERSONAL project of boblio-max. For ANY GitHub operation
(gh commands, git push/pull, releases), the active account MUST be
`boblio-max` — NEVER the Storefront Web agency account.
Check first: `gh auth status`. If another account is active, run
`gh auth switch --user boblio-max` before proceeding.
