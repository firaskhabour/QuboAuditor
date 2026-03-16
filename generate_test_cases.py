import numpy as np
import os

def generate_samples():
    print("Generating QUBO test instances...")
    
    # Ensure a data directory exists
    os.makedirs('benchmarks', exist_ok=True)
    
    # 1. STABLE INSTANCE (Low Roughness)
    # A simple Max-Cut style matrix with uniform weights
    N = 100
    stable_q = np.random.uniform(-1, 1, (N, N))
    stable_q = (stable_q + stable_q.T) / 2
    np.save('benchmarks/stable_sample.npy', stable_q)
    print("[v] Created: benchmarks/stable_sample.npy (Target: STABLE)")

    # 2. TRANSITION INSTANCE (Medium Roughness)
    # Introducing some weight disparity and negative curvature
    transition_q = np.random.uniform(-1, 1, (N, N))
    transition_q[np.diag_indices(N)] *= 1000  # Stronger diagonal
    transition_q = (transition_q + transition_q.T) / 2
    np.save('benchmarks/transition_sample.npy', transition_q)
    print("[v] Created: benchmarks/transition_sample.npy (Target: TRANSITION)")

    # 3. RUGGED INSTANCE (High Roughness)
    # Mimics an over-penalized Insurance QUBO
    rugged_q = np.random.uniform(-1, 1, (N, N))
    # One massive penalty creates extreme anisotropy
    rugged_q[0, 0] = 1e10 
    # High connectivity (Dense)
    rugged_q = (rugged_q + rugged_q.T) / 2
    np.save('benchmarks/rugged_sample.npy', rugged_q)
    print("[v] Created: benchmarks/rugged_sample.npy (Target: RUGGED)")

    print("\nGeneration complete. You can now run the auditor on these files:")
    print("Example: python src/qubo_audit.py --file benchmarks/rugged_sample.npy")

if __name__ == "__main__":
    generate_samples()