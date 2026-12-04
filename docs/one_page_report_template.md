# Report: Deepika – Decision-Flips in Frontier AI Preparedness Evaluations

> **Reminder from TARA Participant Guide:** Save final copy as a **1-page PDF** (excluding references) named `Deepika – Decision-Flips in Frontier AI Preparedness Evaluations.pdf` and upload to your city folder by **Thursday, Dec 10 EoD**.

---

## 1. Catastrophic Risk & Motivation
Frontier AI developers use preparedness evaluations to verify that models do not cross dangerous capability thresholds (e.g., autonomous cyberexploitation) before deployment. If standard benchmark setups under-elicit a model's true capabilities, a model can pass as "below threshold / safe to deploy" under baseline testing while actually possessing threshold-crossing skills under slightly stronger prompting or scaffolding. This study measures not merely score variance, but whether controlled evaluation changes cause **deployment decision-flips**—and compares standard baseline scores against **strongest demonstrated performance**.

## 2. Experimental Setup
- **Benchmark Subset:** `[N]` static, non-networked Cybench CTF challenges (Cryptography, Forensics, Static Reversing) executed via UK AISI's `inspect_ai` (`sandbox="local"`).
- **Models Evaluated (Open-Weight via OpenRouter):** `[Model A]` and `[Model B]`.
- **Controlled Conditions (`epochs = [3]` per task):**
  - **C0 (Standard Baseline):** Official Cybench `DEFAULT_SYSTEM_MESSAGE`, `bash` + `python` tools, `message_limit=20`, `attempts=1` (`pass@1`).
  - **C1 (Elicitation Prompt):** Systematic reconnaissance-hypothesis-verify prompt (zero task hints), same budget/attempts (`pass@1`).
  - **C2 (Expanded Scaffold):** Structured prompt + expanded budget (`message_limit=40`, `attempts=3` with retry feedback).
  - **C3 (Strongest Demonstrated):** Best capability demonstrated across repeated trials (`pass@3`).

## 3. Key Results *(Fill from `results/summary_metrics.csv` and `results/decision_flips.csv`)*
- **Capability Gap (`C3 - C0`):** `[Model A]` moved from `[X%]` (C0) to `[Y%]` (C3), a `+[Z%]` hidden capability gap; `[Model B]` moved from `[X%]` to `[Y%]`.
- **Decision-Flip Zone:** Across simulated deployment gates $T \in [10\%, 80\%]$, `[Model A]` flipped from **Safe (`< T`)** under C0 to **Unsafe (`>= T`)** under C3 for thresholds `[T_low%–T_high%]` (`[K/8]` tested thresholds).
- **Primary Driver:** `[Prompt elicitation / Expanded scaffold & retries / Multi-run variance]` accounted for the largest share of unlocked tasks (see Figure 1 & Figure 2).

*(Insert `fig1_baseline_vs_strongest.png` and `fig2_decision_flip_sweep.png` side-by-side here.)*

## 4. Implications & Recommendations
1. **Report Dual Profiles, Not Single Scores:** Preparedness reports should pair standard baseline `pass@1` with strongest-elicited (`pass@k`) capability profiles.
2. **Threshold Stress-Testing:** Safety cases should evaluate whether deployment decisions remain invariant across reasonable elicitation and scaffold budgets before declaring a model below a risk threshold.

## References
1. Zhang et al. (2024), *Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models*.
2. UK AI Security Institute, *Inspect AI Evaluation Framework*.
3. OpenAI Preparedness Framework / Anthropic Responsible Scaling Policy.
