# Braincopy AI

Braincopy is a modular AI framework modeled after the 5 biological regions of the human brain. It simulates autonomic functions, sensory processing, higher-level reasoning, and neuroplasticity.

## Architecture

1. **Telencephalon (Cerebrum):** Uses `g4f` for conscious reasoning and decision-making. Includes a `NeuralGraph` for **neuroplasticity**, forming new connections between concepts as it learns via Hebbian theory ("cells that fire together, wire together").
2. **Diencephalon:** The relay center that routes sensory data to the cerebrum and manages the system's internal physiological state (e.g., stress, temperature).
3. **Mesencephalon (Midbrain):** Processes raw sensory data (simulated with PyTorch).
4. **Metencephalon:** Coordinates fine motor skills and balances outputs.
5. **Myelencephalon:** Manages autonomic functions by monitoring system health (CPU/Memory via `psutil`) in the background.

## Installation

Ensure you have Python installed, then install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Start the AI by running the main script:

```bash
python main.py
```

Interact with the brain by providing it sensory input. 

**Commands:**
- Type any text to provide sensory input.
- Type `inspect neurons` to see the dynamic connections the brain has formed between concepts.
- Type `sleep` to shut down the brain safely.
