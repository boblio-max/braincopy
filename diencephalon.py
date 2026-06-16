class Diencephalon:
    """
    The Diencephalon connects the cerebrum (Telencephalon) with the rest of the nervous system.
    It relays sensory signals and regulates the system's state (hunger, thirst, body temperature).
    """
    def __init__(self):
        # Internal state (like hormones/autonomic signals)
        self.state = {
            "stress": 0.0,
            "energy": 100.0,
            "temperature": 98.6
        }

    def update_state(self, vital_signs):
        """
        Takes autonomic signs from Myelencephalon and updates the endocrine/state levels.
        """
        cpu = vital_signs.get("cpu_percent", 0)
        # Higher CPU mapping to higher stress / temperature
        self.state["stress"] = min(100.0, cpu)
        self.state["temperature"] = 98.6 + (cpu * 0.05)
        
    def relay_sensory_to_cerebrum(self, processed_data):
        """
        Acts as the thalamus, relaying sensory data to the Telencephalon.
        """
        print("[Diencephalon] Relaying sensory data to Telencephalon...")
        # Attach the current emotional/physiological state to the sensory data
        message = {
            "sensory_data": processed_data,
            "physiological_state": self.state
        }
        return message
        
    def relay_motor_to_rest(self, cerebrum_output):
        """
        Relay the conscious action back down the brainstem.
        """
        print("[Diencephalon] Relaying motor command from Telencephalon...")
        return cerebrum_output
