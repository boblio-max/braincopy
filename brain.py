from myelencephalon import Myelencephalon
from metencephalon import Metencephalon
from mesencephalon import Mesencephalon
from diencephalon import Diencephalon
from telencephalon import Telencephalon

class Brain:
    """
    The Brain acts as the overarching framework, connecting all 5 regions together.
    """
    def __init__(self):
        print("Initializing Brain Components...")
        self.myelencephalon = Myelencephalon()
        self.metencephalon = Metencephalon()
        self.mesencephalon = Mesencephalon()
        self.diencephalon = Diencephalon()
        self.telencephalon = Telencephalon()

    def wake_up(self):
        """
        Starts the brain's autonomic functions.
        """
        print("\n--- Brain is waking up ---")
        self.myelencephalon.start_autonomic_functions()

    def sleep(self):
        """
        Shuts down the brain's autonomic functions safely.
        """
        print("\n--- Brain is going to sleep ---")
        self.myelencephalon.stop_autonomic_functions()

    def process_input(self, raw_input, data_type="text"):
        """
        Simulates the flow of information through the 5 parts of the brain.
        """
        # 1. Update internal state (Autonomic -> Endocrine)
        vitals = self.myelencephalon.get_vital_signs()
        self.diencephalon.update_state(vitals)
        
        # 2. Mesencephalon processes raw input (Sensory pathway)
        processed_sensory = self.mesencephalon.process_sensory_input(raw_input, data_type)
        
        # 3. Metencephalon balances input (Subconscious reflexes)
        balanced_sensory = self.metencephalon.balance_sensory_input(processed_sensory)
        
        # 4. Diencephalon relays to Cerebrum (Relay center)
        relayed_message = self.diencephalon.relay_sensory_to_cerebrum(balanced_sensory)
        
        # 5. Telencephalon thinks and decides (Conscious thought)
        conscious_decision = self.telencephalon.process_thought(relayed_message)
        
        # 6. Diencephalon relays motor command down
        motor_command = self.diencephalon.relay_motor_to_rest(conscious_decision)
        
        # 7. Metencephalon coordinates fine motor skills for the final output
        final_output = self.metencephalon.coordinate_movement(motor_command)
        
        return final_output
