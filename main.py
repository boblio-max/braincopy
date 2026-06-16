from brain import Brain
import time

def main():
    print("Welcome to Braincopy: AI Brain Architecture")
    my_brain = Brain()
    
    # Start autonomic functions
    my_brain.wake_up()
    
    time.sleep(1) # Let the myelencephalon gather initial vitals
    
    try:
        while True:
            user_input = input("\n[Environment] Provide sensory input to the brain (or 'sleep' to exit, 'inspect neurons' to see graph): ")
            
            if user_input.lower() == 'sleep':
                break
            elif user_input.lower() == 'inspect neurons':
                print(my_brain.telencephalon.neural_graph.get_connections())
                continue
                
            if user_input.strip():
                output = my_brain.process_input(user_input)
                print(f"\n[Brain Output]: {output}")
                
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        my_brain.sleep()

if __name__ == "__main__":
    main()
