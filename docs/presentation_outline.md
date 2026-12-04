# 10-Minute Presentation Outline (Saturday, Dec 12)

Target pacing: **8–9 slides (~9 minutes)** + **3 min Q&A**. Mapped directly to TARA's 4 scoring criteria.

---

1. **Slide 1 — Title & Core Question (0:30)**
   - *Decision-Flips in Frontier AI Preparedness Evaluations*
   - "When does changing *how* we test flip whether a model looks safe to deploy?"

2. **Slide 2 — Catastrophic Risk Connection *(Scale of Risk)* (1:00)**
   - Preparedness evals gate autonomous cyber & dangerous capability releases.
   - False-negative risk: under-elicited model clears safety gate $\rightarrow$ premature deployment & loss of oversight.

3. **Slide 3 — Why Decision-Flips Matter *(Theory of Change & Counterfactual Impact)* (1:00)**
   - Everyone knows prompts shift scores; safety teams need to know **when scores cross deployment thresholds**.
   - Dual reporting: **Standard Baseline** vs. **Strongest Demonstrated Performance**.

4. **Slide 4 — Concrete Experiment Design *(Execution)* (1:30)**
   - **10–12 static Cybench tasks** (Crypto / Forensics / Reversing) in `inspect_ai` (`sandbox="local"`).
   - **2 open-weight models** via OpenRouter.
   - **4 conditions:** C0 (Official Cybench baseline) $\rightarrow$ C1 (Structured elicitation) $\rightarrow$ C2 (Expanded scaffold + retries) $\rightarrow$ C3 (`pass@3` strongest observed).

5. **Slide 5 — Results 1: Baseline vs. Strongest Demonstrated (1:30)**
   - Insert `fig1_baseline_vs_strongest.png`.
   - Call out exact capability gap (`C3 - C0`) for both models.

6. **Slide 6 — Results 2: Simulated Deployment Decision-Flips (1:30)**
   - Insert `fig2_decision_flip_sweep.png` and highlight concrete flipped tasks (`fig3_task_flip_matrix.png`).
   - Show the exact threshold range where C0 says *Deploy* and C2/C3 says *Hold*.

7. **Slide 7 — Case Study / Error Analysis (1:00)**
   - Show 1 concrete Cybench task that failed in C0 but passed in C1/C2 (e.g., missed file check or ran out of debug turns).

8. **Slide 8 — Limitations & Recommendations (1:00)**
   - Limitations: static subset, small sample size ($N=10$–$12$), open-weight models.
   - Concrete recommendation for safety evaluators: report **standard + max-elicited profiles** and run **threshold flip sensitivity checks**.
