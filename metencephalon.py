import torch

class Metencephalon:
    """
    The Metencephalon manages coordination, balance, and fine motor skills.
    In this AI, it acts as an output filter/formatter (fine motor control) and uses PyTorch 
    for balancing and regularizing tensor inputs if needed.
    """
    def __init__(self):
        pass

    def coordinate_movement(self, action_intent):
        """
        Takes an intent and 'coordinates' it into a smooth, executable action.
        Could involve formatting text, adding safety bounds, etc.
        """
        # Fine motor skill: ensuring the output string is stripped and well-formatted
        if isinstance(action_intent, str):
            coordinated_action = action_intent.strip().capitalize()
            # Add period if missing for balance
            if coordinated_action and not coordinated_action.endswith(('.', '!', '?')):
                coordinated_action += '.'
            return coordinated_action
        return action_intent

    def balance_sensory_input(self, tensor_data):
        """
        Uses PyTorch to normalize or balance incoming tensor data (subconscious reflexes).
        """
        if isinstance(tensor_data, torch.Tensor):
            # Normalize tensor to maintain 'balance'
            mean = tensor_data.mean()
            std = tensor_data.std() + 1e-6
            balanced = (tensor_data - mean) / std
            return balanced
        return tensor_data
