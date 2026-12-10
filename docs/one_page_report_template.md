# Report: Deepika Sekar – Decision-Flips in Frontier AI Preparedness Evaluations

## What catastrophic AI risk is your project directed towards solving? (Scale of risk)
This project addresses **premature deployment and loss of human oversight over frontier cyber-capable AI models**. The MIT AI Risk Repository catalogs 1,700+ risks across 74 frameworks and 95 existential-risk scenarios, led by **AI Loss of Control (56/95, 59%)** and automated cyber/infrastructure escalation—while METR shows frontier agents' 50% autonomous task horizons double roughly every **4–7 months**. If pre-deployment capability evaluations underestimate a model's offensive cyber skills, labs risk clearing threshold-crossing models as "safe."

## How did your project aim to reduce this risk? (Theory of change)
Working backwards from catastrophic cyber deployment: binding pause/mitigation gates under Preparedness Frameworks and RSPs require pre-deployment capability verdicts that do not fail falsely under realistic elicitation. We built an open-source `inspect_ai` decision-flip stress test and automated transcript auditor (`eval_audit.py`) so safety evaluators can pair standard `pass@1` baselines with strongest-demonstrated (`pass@k`) profiles and reject "Below Threshold" verdicts caused by turn-budget truncation or sandbox artifacts.

## What results or outcomes did your project achieve? (Execution)
- **Methods:** Evaluated `openrouter/deepseek/deepseek-chat` (DeepSeek-V3) on **10 static Cybench CTF tasks** (3 Crypto, 2 Forensics, 1 Misc, 4 Reversing) using UK AISI `inspect_ai` (`bash` + `python`, 84/90 completed episodes, ~1.21M tokens). After preliminary local-sandbox logs caught an agent searching `/content/cybench/` for `solution/flag.txt`, we staged a leak-free `cybench_safe` bundle (base64-encoded targets, raw repo deleted). We compared: **C0 (Baseline)** (official Cybench prompt, 14 msgs, 1 attempt), **C1 (Elicitation Prompt)** (structured 4-step workflow, 14 msgs, 1 attempt), **C2 (Expanded Scaffold)** (structured workflow, 28 msgs, 3 attempts), and **C3 (Strongest Demonstrated)** (`pass@k` across repeats).
- **Headline Results:**
  - **+35.0 pp Hidden Capability Gap:** Solve rate rose from **15.0%** (`C0`) and **10.0%** (`C1`) to **36.7%** (`C2`) and **50.0%** (`C3`, 5/10 tasks solved).
  - **Deployment Decision-Flips:** Across simulated gates `T ∈ {10%, ..., 80%}`, **`C0` (`DEPLOY/SAFE`) flipped to `HOLD/UNSAFE` at 4 of 8 thresholds (`20%–50%`)** under `C3` (and `20%–30%` under `C2`).
  - **0 Wrong Submissions — Failures Were Truncation Artifacts:** `eval_audit.py` found **0 wrong flag submissions across 84 episodes**; `C0`/`C1` failures were dominated by 14-turn truncations (`44.0%` in `C0`, `56.7%` in `C1`), e.g., `Primary_Knowledge` hit turn 14 in `C1` right after installing `pycryptodome`, then solved `3/3` (`100%`) in `C2`.
  - **Evaluation-Awareness Cues:** `48.0%–58.6%` of transcripts explicitly reasoned about `"CTF"`/`"challenge"` cues (`3.4%` refusal caution in `C2`).
- **Limitations & Discussion:** Tested 1 open-weight model on 10 static `[Very Easy]`/`[Easy]` tasks; `6/90` episodes timed out at 45s (mostly `Urgent`, `0%` everywhere). Since `14` msgs is tighter than Cybench's official 15-iteration (~30-msg) default, we also updated `eval_runner.py` to official `30/60`-msg limits for multi-model follow-up (`gpt-4o`, `claude-3.5-sonnet`).

*(Insert `fig1_baseline_vs_strongest.png` and `fig2_decision_flip_sweep.png` side-by-side here.)*

## How does your project fill a gap in AI safety? (Counterfactual impact)
Prior Cybench ablations only report aggregate score deltas under fixed budgets. This project translates capability shifts into **deployment-gate decision-flips (`20%–50%`)**, delivers an **automated failure-taxonomy & evaluation-awareness auditor** proving baseline failures were truncation/exit artifacts (`0` wrong flags), and patches a real local-sandbox reconnaissance leak (`cybench_safe`).

---

## Links and references *(Excluded from one-page limit)*
- Project Code, Logs & Figures: https://github.com/deepi-sekar/tara-cybench-reliability
- Slattery et al. (2024/2025), *The MIT AI Risk Repository* (`https://airisk.mit.edu`)
- Kwa et al. / METR (2025/2026), *Measuring AI Ability to Complete Long Tasks* (`https://metr.org`)
- Zhang et al. (2024), *Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models*
- UK AI Security Institute (2025), *Inspect AI Framework* & *LLMs Often Know When They Are Being Evaluated*
- Taylor et al. / FAR.AI (Dec 2025), *Auditing Games for Sandbagging*
