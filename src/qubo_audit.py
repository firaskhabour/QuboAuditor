import numpy as np
import scipy.linalg as la
import argparse
import os

class QUBOAuditor:
    def __init__(self, Q, seeds=10):
        if not np.allclose(Q, Q.T, atol=1e-8):
            self.Q = (Q + Q.T) / 2.0
        else:
            self.Q = Q
        self.N = self.Q.shape[0]
        self.seeds = seeds 
        self._audit_results = {}

    def run_audit(self):
        # 1. Spectral Analysis
        evs = la.eigvalsh(self.Q)
        eig_min, eig_max = np.min(evs), np.max(evs)
        n_neg = np.sum(evs < -1e-10)
        kappa = abs(eig_max) / max(1e-12, abs(eig_min))
        rq = kappa * np.sqrt(n_neg + 1)
        
        # 2. Forensic Prediction Logic
        log_rq = np.log10(max(1, rq))
        reliability = max(0, min(1, 1.4 - (log_rq / 10)))

        # 3. Structural Analysis
        diag_abs = np.abs(np.diag(self.Q))
        mask = ~np.eye(self.N, dtype=bool)
        off_diag = np.abs(self.Q[mask])
        pdr = np.mean(diag_abs) / (np.mean(off_diag[off_diag != 0]) + 1e-9)
        density = np.count_nonzero(self.Q) / self.Q.size
        
        # Predicted Improvement if PDR is fixed
        gain = 0.15 if pdr > 1e4 else 0.05

        self._audit_results = {
            "rq": rq, "log_rq": log_rq, "pdr": pdr, 
            "reliability": reliability, "gain": gain,
            "status": self._get_status(rq), "density": density, 
            "seeds": self.seeds
        }
        return self._audit_results

    def _get_status(self, rq):
        if rq < 1e5: return "STABLE"
        if rq < 1e8: return "TRANSITION"
        return "RUGGED"

    def print_report(self):
        res = self._audit_results
        
        # --- Gauge Calculation ---
        # Map log_rq (0-14) to 30 spaces
        gauge_pos = int(min(30, (res['log_rq'] / 14) * 30))
        gauge = ["-"] * 31
        gauge[gauge_pos] = "▲"
        gauge_str = "".join(gauge)
        
        print(f"\n{'='*55}")
        print(f"         QUBO SPECTRAL AUDIT DASHBOARD")
        print(f"{'='*55}")
        print(f"Forensic Prediction:  {res['reliability']:.1%} Reliability")
        print(f"Protocol Context:     {res['seeds']} Seeds (Standard)")
        print(f"Landscape Status:     [{res['status']}]")
        
        print(f"\nComplexity Gauge:")
        print(f"LOW [ {gauge_str} ] HIGH")
        print(f"      Stable        Transition       Rugged")
        
        print(f"\n--- Forensic Insights ---")
        print(f"Roughness Index r(Q): {res['rq']:.2e}")
        print(f"Penalty Dominance:    {res['pdr']:.2e}")
        print(f"Matrix Density:       {res['density']:.2%}")

        print(f"\n--- Optimization Strategy ---")
        if res['pdr'] > 1e4:
            print(f"▶ POTENTIAL: Reducing PDR could improve search by +{res['gain']*100:.1f}%")
            print(f"▶ ADVICE:    Your penalties are too high. Lower your lambda weights.")
        elif res['status'] == "RUGGED":
            print(f"▶ ADVICE:    Landscape is naturally rugged. Use ECHO continuation.")
        else:
            print(f"▶ ADVICE:    Landscape is healthy. Standard SA/Tabu will work.")
        
        print(f"{'='*55}\nF.K. (2026)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=str, required=True)
    args = parser.parse_args()
    if os.path.exists(args.file):
        matrix = np.load(args.file)
        auditor = QUBOAuditor(matrix)
        auditor.run_audit()
        auditor.print_report()