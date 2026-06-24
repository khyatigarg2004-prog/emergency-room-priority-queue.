
import heapq
import time

class Patient:
    def __init__(self, name, priority, condition):
        self.name = name
        self.priority = priority  # Lower number = Higher priority (e.g., 1 = Critical)
        self.condition = condition
        self.timestamp = time.time()  # Tie-breaker for patients with identical priority

    # Custom comparison operator so the heap knows how to sort Patient objects
    def __lt__(self, other):
        if self.priority == other.priority:
            return self.timestamp < other.timestamp
        return self.priority < other.priority

class EmergencyRoomSystem:
    def __init__(self):
        self.queue = []
        self.patient_lookup = {}  # Hash map for O(1) status check

    def admit_patient(self, name, priority, condition):
        """Adds a patient to the ER priority queue."""
        new_patient = Patient(name, priority, condition)
        heapq.heappush(self.queue, new_patient)
        self.patient_lookup[name] = new_patient
        print(f"[ADMITTED] Patient {name} ({condition}) added with Priority Level {priority}.")

    def treat_next_patient(self):
        """Extracts and removes the highest priority patient from the heap."""
        if not self.queue:
            print("[STATUS] No patients currently in the waiting room.")
            return None
        
        next_patient = heapq.heappop(self.queue)
        del self.patient_lookup[next_patient.name]  # Remove from quick lookup mapping
        print(f"\n---> [TREATING NOW] {next_patient.name} | Condition: {next_patient.condition} | Priority Level: {next_patient.priority}")
        return next_patient

    def check_patient_status(self, name):
        """Uses a Hash Map to look up patient triage status instantly in O(1) time."""
        if name in self.patient_lookup:
            patient = self.patient_lookup[name]
            print(f"[LOOKUP] {name} is waiting. Condition: {patient.condition} (Priority: {patient.priority})")
        else:
            print(f"[LOOKUP] Patient '{name}' is not currently in the waiting system.")

# --- Simulation Execution ---
if __name__ == "__main__":
    er = EmergencyRoomSystem()
    
    print("=== Emergency Room Priority Queue Simulation ===\n")
    # Simulating patient influx with varying severity levels
    er.admit_patient("Rahul", 3, "Sprained Ankle")
    er.admit_patient("Ananya", 1, "Acute Chest Pain")  # Most critical
    er.admit_patient("Vikram", 2, "High Fever & Dehydration")
    er.admit_patient("Sneha", 1, "Severe Head Trauma")  # Same priority as Ananya, arrives slightly later
    
    print("\n=== Real-time Triage Lookup ===")
    er.check_patient_status("Ananya")
    
    print("\n=== Processing Patients Based on Priority Rules ===")
    er.treat_next_patient()  # Should be Ananya (Priority 1, arrived first)
    er.treat_next_patient()  # Should be Sneha (Priority 1, arrived second)
    er.treat_next_patient()  # Should be Vikram (Priority 2)
    er.treat_next_patient()  # Should be Rahul (Priority 3)