import g4f
from neuroplasticity import NeuralGraph

class Telencephalon:
    """
    The Telencephalon (Cerebrum) is responsible for higher-level functioning.
    It interprets senses, regulates conscious thought, memory, reasoning.
    Here we use g4f (GPT4Free) to simulate higher-level thought and decision making.
    """
    def __init__(self):
        self.memory = [] # Simple history buffer for memory
        self.neural_graph = NeuralGraph() # Dynamic neural connections

    def process_thought(self, sensory_message):
        """
        Receives relayed message from Diencephalon, "thinks" using an LLM, and generates an output.
        """
        data = sensory_message.get("sensory_data", {})
        state = sensory_message.get("physiological_state", {})
        
        # Formulate internal prompt based on senses and internal state
        context = (
            f"You are the Cerebrum of an AI brain. "
            f"Your current physiological state is: {state}. "
            f"You received sensory input: {data['content']}. "
            f"Please reason about this input and decide on a response or action. Keep it brief."
        )
        
        self.memory.append({"role": "user", "content": context})
        
        print("[Telencephalon] Consciously processing information using g4f...")
        try:
            # Using g4f client to generate a response
            response = g4f.ChatCompletion.create(
                model=g4f.models.gpt_35_turbo, # default model
                messages=self.memory
            )
            
            # Store memory
            self.memory.append({"role": "assistant", "content": response})
            
            # Trigger neuroplasticity: fire and wire neurons based on input and thought
            input_text = data.get('content', '')
            self.neural_graph.fire_and_wire(input_text, response)
            
            return response
        except Exception as e:
            error_resp = f"Conscious thought interrupted due to error: {e}"
            print(f"[Telencephalon] {error_resp}")
            return "I am unable to form a coherent thought at the moment due to an error."
