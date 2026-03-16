================================================================================
            QUBO AUDITOR: SPECTRAL ROUGHNESS DIAGNOSTIC TOOL
================================================================================
Version: 2.0 | Author: Firas F. Khabour (2026) | License: MIT
--------------------------------------------------------------------------------

[ SAMPLE DASHBOARD OUTPUT ]
=======================================================
         QUBO SPECTRAL AUDIT DASHBOARD
=======================================================
Forensic Prediction:  40.7% Reliability
Protocol Context:     10 Seeds (Standard)
Landscape Status:     [RUGGED]

Complexity Gauge:
LOW [ -----------------------------▲ ] HIGH
      Stable        Transition       Rugged

--- Forensic Insights ---
Roughness Index r(Q): 8.52e+09
Penalty Dominance:    2.99e+08
Matrix Density:       100.00%

--- Optimization Strategy ---
▶ POTENTIAL: Reducing PDR could improve search by +15.0%
▶ ADVICE:    Your penalties are too high. Lower your lambda weights.
=======================================================

1. OVERVIEW
-----------
QUBO Auditor is a spectral forensic tool designed to evaluate the 
"searchability" of Quadratic Unconstrained Binary Optimization (QUBO) 
landscapes. It identifies if a problem's difficulty is inherent to its 
combinatorial structure or driven by spectral instability and penalty 
imbalance.

2. CORE METRICS
---------------
* FORENSIC PREDICTION: 
  The statistical reliability of finding the global minimum across a 
  stochastic sample.

* ROUGHNESS INDEX [r(Q)]: 
  A measure of the "jaggedness" of the energy landscape. High roughness 
  indicates a high density of local minima traps.

* PENALTY DOMINANCE RATIO (PDR): 
  Measures if penalty weights are "drowning out" the objective costs. 
  PDR > 1e4 typically indicates a formulation bottleneck.

3. THE DIAGNOSTIC DASHBOARD
---------------------------
The tool provides a visual Complexity Gauge in your terminal:

LOW [ ▲----------------------------- ] HIGH
      Stable        Transition        Rugged

STATUS DEFINITIONS:
- STABLE:     Smooth landscape. Standard heuristics (SA, Tabu) are efficient.
- TRANSITION: Moderate roughness. Increased annealing/seeds recommended.
- RUGGED:     Fractured landscape. Advanced continuation (ECHO) is required.

4. REPRODUCIBILITY PROTOCOL (10-SEED DEFAULT)
---------------------------------------------
As per the research protocol established by F.K. (2026), all performance 
benchmarks are conducted using a 10-SEED DEFAULT. While the spectral 
index is deterministic, searchability is stochastic; 10 seeds provide the 
statistical significance required for academic validation.

5. USAGE
--------
CLI MODE:
    > python qubo_audit.py --file your_matrix.npy

LIBRARY MODE:
    from qubo_audit import QUBOAuditor
    auditor = QUBOAuditor(matrix)
    auditor.run_audit()
    auditor.print_report()

6. API REFERENCE (Library Mode)
-------------------------------
The run_audit() method returns a Python dictionary with the following keys:

- ['rq']:          (float) Raw Spectral Roughness Index.
- ['pdr']:         (float) Penalty Dominance Ratio.
- ['reliability']: (float) Forensic Prediction (0.0 to 1.0).
- ['potential']:   (float) Projected reliability after PDR tuning.
- ['status']:      (str)   Landscape classification (STABLE/TRANSITION/RUGGED).
- ['density']:     (float) Matrix fill-rate percentage.
- ['seeds']:       (int)   Reproducibility baseline (Default: 10).

Example Integration:
    results = auditor.run_audit()
    if results['reliability'] < 0.5:
        print("Landscape rugged; increasing solver time.")

7. CITATION & DOI
-----------------
If you use this framework in your research, please cite:

Khabour, F. F. (2026). The F.K. QUBO Auditor: Spectral Forensic Data 
and Reproducibility Framework. Figshare. 
https://doi.org/10.6084/m9.figshare.31744210

================================================================================
                           "Audit before you solve."
================================================================================