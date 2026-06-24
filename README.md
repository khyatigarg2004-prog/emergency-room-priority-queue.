# Dynamic Hospital Emergency Room Queue Manager

An algorithmic backend engine built in Python to simulate real-world medical emergency room triage prioritization. 

## Technical Overview
- **Data Structures Used:** Min-Priority Queue Binary Heap (`heapq`), Hash Mapping (`dict`), and Timestamp tracking for deterministic tie-breaking logic.
- **Complexity Analysis:** Achieves $O(\log N)$ time complexity for insertions and priority extractions, and optimized $O(1)$ runtime for patient status lookups.
