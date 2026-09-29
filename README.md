# Braincopy AI

so I had this idea: what if you mapped the 5 biological regions of the human brain directly onto code modules and let them talk to each other? that's Braincopy. it's a single-process interactive console where you type sensory input and a little artificial brain responds — and you can crack it open live with `inspect neurons`.

## how it actually works

each brain region is a Python module (`main.py` + `brain.py` orchestrate):
- **telencephalon** — higher reasoning, runs through `g4f` with a `NeuralGraph` that does Hebbian updates ("fire together, wire together" — connections strengthen with use)
- **diencephalon** — relay + physiological state
- **mesencephalon** — sensory processing with PyTorch
- **metencephalon** — motor coordination
- **myelencephalon** — autonomic stuff, reads real system stats via `psutil` (CPU/memory as a "heartbeat", basically)
- **neuroplasticity** — the graph-rewiring layer underneath it all

## run it

```bash
pip install -r requirements.txt  # g4f, torch, torchvision, psutil
python main.py
# then type input, or: inspect neurons, or: sleep
```

full credit where it's due: I designed the architecture, an AI coding assistant generated most of the implementation. it's an experiment, not a product — treat the "AI" claims accordingly.

## stack

Python 3.10+, `g4f`, PyTorch, `psutil`. no tests, runs interactively.
