"""
F.K. (2026) - QUBO Auditor API Example
This script demonstrates how to integrate the Auditor into an automated 
optimization pipeline to self-correct penalty weights.
"""

import numpy as np
from qubo_audit import QUBOAuditor

def main():
    # 1. Simulate a "Rugged" QUBO matrix (e.g., from a constrained problem)
    N = 50
    raw_matrix = np.random.uniform(-1, 1, (N, N))
    # Artificially inflate the diagonal to simulate high penalty dominance
    np.fill_diagonal(raw_matrix, raw_matrix.diagonal() * 1000)

    print(f"--- Starting API-Driven Audit ---")

    # 2. Initialize the Auditor with the 10-seed protocol
    auditor = QUBOAuditor(raw_matrix, seeds=10)

    # 3. Run the audit and capture the dictionary outcome
    results = auditor.run_audit()

    # 4. Use the results for automated logic
    print(f"Status Identified: {results['status']}")
    print(f"Reliability Score: {results['reliability']:.2%}")

    if results['reliability'] < 0.6:
        print("\n[!] LOGIC TRIGGERED: Landscape is too rugged.")
        print(f"    Action: Suggested PDR reduction to unlock +{results['gain']*100}% potential.")
        
        # In a real pipeline, you would now trigger a re-formulation script
        # based on the results['pdr'] value.
    else:
        print("\n[✓] LOGIC TRIGGERED: Landscape is stable. Proceeding to solver.")

if __name__ == "__main__":
    main()