import re
from collections import defaultdict

class NeuralGraph:
    """
    A dynamic graph representing neurons (concepts) and synapses (connections).
    Implements Hebbian learning: 'Cells that fire together, wire together'.
    """
    def __init__(self):
        # Maps a neuron to a dictionary of connected neurons and their synapse weights
        self.neurons = defaultdict(lambda: defaultdict(float))
        self.learning_rate = 0.5

    def _extract_concepts(self, text):
        """
        A very simple heuristic to extract concepts (neurons) from text.
        In a real AI, this could be an NLP entity extractor.
        """
        # Lowercase, remove punctuation, extract words > 3 chars
        words = re.findall(r'\b[a-z]{4,}\b', text.lower())
        # Remove common stop words
        stop_words = {'that', 'this', 'with', 'from', 'your', 'have', 'more', 'will', 'what', 'when', 'they', 'are', 'was', 'were'}
        return list(set([w for w in words if w not in stop_words]))

    def fire_and_wire(self, input_text, response_text):
        """
        Given input and response, extracts concepts and wires them together.
        """
        # Combine texts to see which concepts are firing in the same context
        combined_text = input_text + " " + response_text
        concepts = self._extract_concepts(combined_text)
        
        print(f"[Neuroplasticity] Fired neurons: {concepts}")
        
        # Wire all co-occurring concepts together
        for i in range(len(concepts)):
            for j in range(i + 1, len(concepts)):
                neuron_a = concepts[i]
                neuron_b = concepts[j]
                
                # Strengthen synapse (Hebbian learning)
                self.neurons[neuron_a][neuron_b] += self.learning_rate
                self.neurons[neuron_b][neuron_a] += self.learning_rate
                
    def get_connections(self):
        """
        Returns a summary of the current neural connections.
        """
        if not self.neurons:
            return "No neural connections formed yet."
            
        summary = "\n--- Current Neural Connections ---\n"
        for neuron, connections in self.neurons.items():
            if connections:
                # Sort by weight
                sorted_conn = sorted(connections.items(), key=lambda x: x[1], reverse=True)
                conn_str = ", ".join([f"{n}({w:.1f})" for n, w in sorted_conn])
                summary += f"[{neuron}] is connected to: {conn_str}\n"
        return summary
