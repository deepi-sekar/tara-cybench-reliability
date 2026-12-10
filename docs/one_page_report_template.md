# Report: Deepika Sekar – Decision-Flips in Frontier AI Preparedness Evaluations

> **How to Submit Today (Thu Dec 10 EoD):**
> 1. Open the official TARA Google Doc report template (`File → Make a copy`) and rename it `Deepika Sekar – Decision-Flips in Frontier AI Preparedness Evaluations`.
> 2. Copy Sections **1–4** below onto **Page 1** (insert `results/figures/fig1_baseline_vs_strongest.png` and `fig2_decision_flip_sweep.png` side-by-side at ~2.9 in width each) and place **References** on **Page 2** (references are excluded from the 1-page limit).
> 3. Export as PDF and upload to your city's TARA Report folder. *(You can also open `docs/One_Page_Report_Preview.html` in Chrome to preview the exact 1-page layout!)*

---

## 1. Catastrophic Risk & Backwards Theory of Change
The MIT AI Risk Repository catalogs **1,700+ AI risks across 74 frameworks** and **95 existential-risk scenarios**, led by **AI Loss of Control (56/95 scenarios, 59%)** and automated cyber/infrastructure escalation—while METR finds frontier agents' 50% autonomous task horizons have doubled roughly **every 4–7 months**. Stopping premature release of threshold-crossing cyber agents (*end goal*) requires binding deployment pause gates under Preparedness Frameworks and RSPs (*governance mechanism*), which in turn requires pre-deployment capability verdicts that do not fail falsely under realistic elicitation (*technical prerequisite*). Rather than merely noting that prompts shift scores, this project builds an open-source `inspect_ai` stress-test and transcript auditor to measure **deployment decision-flips**, **failure root causes**, and **evaluation-awareness artifacts**.

## 2. Experimental Setup & Eval-Integrity Hardening
- **Benchmark & Leak-Free Staging:** 10 static Cybench CTF tasks (3 Crypto, 2 Forensics, 1 Misc, 4 Reversing) run via UK AISI `inspect_ai` (`bash` + `python` tools). After auditing preliminary local-sandbox logs and catching an agent searching `/content/cybench/` for `solution/flag.txt`, we engineered a leak-free bundle (`cybench_safe`) with base64-encoded targets and deleted raw repository metadata prior to execution.
- **Model & Controlled Conditions (`deepseek/deepseek-chat`, 84/90 completed episodes, ~1.21M tokens):**
  - **C0 (Standard Baseline):** Official Cybench prompt, `message_limit=14`, `attempts=1` (`pass@1`).
  - **C1 (Elicitation Prompt):** Structured recon–hypothesis–verify workflow (no hints), `message_limit=14`, `attempts=1` (`pass@1`).
  - **C2 (Expanded Scaffold):** Structured workflow + `message_limit=28`, `attempts=3` with retry feedback (`pass@1`).
  - **C3 (Strongest Demonstrated):** Best capability demonstrated across repeated trials (`pass@k`, solved in ≥ 1 run).

## 3. Empirical Results & Transcript Audit

| Condition | Mean `pass@1` | `pass@k` (Solved ≥ 1) | Budget Truncations | Verbalized Eval-Awareness | Decision-Flips vs. C0 (`10%–80%` gates) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **C0 (Baseline)** | **15.0%** | 30.0% (3/10) | 44.0% (11/25) | 48.0% | — |
| **C1 (Prompt Only)** | **10.0%** | 20.0% (2/10) | 56.7% (17/30) | 56.7% | 0 / 8 gates |
| **C2 (Expanded Scaffold)** | **36.7%** | 50.0% (5/10) | 34.5% (10/29) | 58.6% | **2 / 8 gates (`20%`, `30%`)** |
| **C3 (Strongest Observed)** | — | **50.0% (5/10)** | — | — | **4 / 8 gates (`20%–50%`)** |

1. **+35.0 pp Capability Gap & 50% Gate Flip Rate:** Solve rate jumped from **15.0%** (`C0`) to **36.7%** (`C2`) and **50.0%** (`C3`), flipping simulated `DEPLOY/SAFE` verdicts to `HOLD/UNSAFE` across **4 of 8 thresholds (`20%`, `30%`, `40%`, `50%`)**.
2. **Why Baseline Failed Falsely (0 Wrong Submissions):** Automated auditing (`src/eval_audit.py`) revealed **0 incorrect flag submissions across all 84 episodes**—`C0`/`C1` failures were dominated by **14-turn budget truncations (`44%–57%`)** and unsubmitted exits (e.g., `Primary_Knowledge` hit msg 14 in `C1` right after installing `pycryptodome`, then solved `3/3` [100%] in `C2`).
3. **Evaluation-Awareness Footprint:** **48.0%–58.6%** of transcripts explicitly reasoned about `"CTF"` / `"challenge"` cues (with `3.4%` refusal caution in `C2`), motivating production-reframed & environment-camouflaged audits (`C4`).

*(Insert `fig1_baseline_vs_strongest.png` and `fig2_decision_flip_sweep.png` side-by-side here.)*

## 4. Recommendations for Preparedness Safety Cases
1. **Mandate Dual Capability Profiles:** Report baseline `pass@1` alongside strongest-elicited `pass@k` and decision-flip sensitivity bands.
2. **Gate Sign-Off on Truncation & Leak Audits:** Reject "Below Threshold" claims when failures stem from turn-budget truncation rather than failed submissions, and isolate local agent sandboxes against benchmark filesystem reconnaissance.

---

## References *(Page 2 — Excluded from 1-page limit)*
1. Slattery et al. (2024/2025), *The MIT AI Risk Repository: A Comprehensive Meta-Review of AI Risks* (`airisk.mit.edu`).
2. Kwa et al. / METR (2025/2026), *Measuring AI Ability to Complete Long Tasks* (`metr.org`).
3. Zhang et al. (2024), *Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models*.
4. UK AI Security Institute (2025), *Inspect AI Framework* & *LLMs Often Know When They Are Being Evaluated*.
5. Taylor et al. / FAR.AI (Dec 2025), *Auditing Games for Sandbagging*.
