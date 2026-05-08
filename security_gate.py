import time

class SecurityGate:
    def __init__(self):
        # The 'Secret Phrase' used to identify the user
        self.secret_phrase = "security is paramount"
        # Stored 'profile' of the actual user (average time between keys in seconds)
        self.user_profile = [0.12, 0.15, 0.10, 0.18, 0.11] 
        self.threshold = 0.05 # How much the timing can vary

    def record_typing(self):
        print(f"\n--- ZERO-TRUST SECURITY GATE ---")
        print(f"Please type the phrase: '{self.secret_phrase}'")
        
        input("Press Enter when ready to type...")
        
        timings = []
        start_time = time.time()
        
        user_input = input("Type here: ")
        end_time = time.time()

        if user_input != self.secret_phrase:
            return None, "Phrase mismatch!"

        # Calculate average time per character for simplicity in this version
        total_time = end_time - start_time
        avg_time = total_time / len(self.secret_phrase)
        return avg_time, None

    def authenticate(self, current_avg):
        # Compare current average speed to the stored average speed
        stored_avg = sum(self.user_profile) / len(self.user_profile)
        difference = abs(current_avg - stored_avg)
        
        print(f"\nAnalyzing pattern...")
        print(f"User Speed: {current_avg:.3f}s | Stored Profile: {stored_avg:.3f}s")
        
        if difference <= self.threshold:
            print("ACCESS GRANTED: Behavioral Match Confirmed.")
            return True
        else:
            print("ACCESS DENIED: Pattern Mismatch (Potential Intruder).")
            return False

if __name__ == "__main__":
    gate = SecurityGate()
    avg_speed, error = gate.record_typing()
    
    if error:
        print(f"Error: {error}")
    else:
        gate.authenticate(avg_speed)