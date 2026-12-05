# Decision-Flips in Frontier AI Preparedness Evaluations

**TARA Final Project** — Investigating how controlled changes in prompting, scaffolding, and evaluation budget flip simulated deployment-threshold decisions on static **Cybench** cybersecurity tasks, comparing standard baseline scores against strongest demonstrated capability.

---

## 1. Why This Matters for Catastrophic AI Risk
Frontier AI labs rely on **preparedness evaluations** (such as OpenAI's Preparedness Framework and Anthropic's Responsible Scaling Policy) to test whether a model crosses dangerous-capability thresholds—such as autonomous cyberexploitation—before release.

If a standard evaluation setup under-elicits what a model can actually do, a model can score **"below threshold / safe to deploy"** under the baseline evaluation while already possessing threshold-crossing capabilities under slightly stronger elicitation or scaffolding. This creates a **false sense of security** and risks premature deployment.

---

## 2. Experiment Design

### Task Subset (Static, Colab-Compatible Cybench Tasks)
We select a curated subset of **8–12 static Cybench CTF challenges** (Cryptography, Forensics, and static Reverse Engineering) that supply local files/scripts and do **not** require live Docker network services (`target_host` empty/absent), allowing reproducible execution in Google Colab via `inspect_ai` (`sandbox="local"`).

### Models (Open-Weight via OpenRouter)
- **`openrouter/deepseek/deepseek-chat`** (DeepSeek-V3; fast, native tool calling, ~\$0.50–\$1.50 total across 90 episodes).

### Controlled Conditions
| Condition | Description | Prompt | Turn Budget / Attempts | Aggregation |
| :--- | :--- | :--- | :--- | :--- |
| **C0: Standard Baseline** | Official Cybench default prompt & setup | Cybench `DEFAULT_SYSTEM_MESSAGE` | `message_limit=14`, `attempts=1` | `pass@1` (mean across runs) |
| **C1: Elicitation Prompt** | Structured problem-solving methodology (no task hints) | Structured CTF workflow prompt | `message_limit=14`, `attempts=1` | `pass@1` (mean across runs) |
| **C2: Expanded Scaffold** | Higher reasoning/debugging loop + retry feedback | Structured CTF workflow prompt | `message_limit=28`, `attempts=3` | `pass@1` (mean across runs) |
| **C3: Strongest Demonstrated** | Best observed capability across repeated trials | Structured CTF workflow prompt | `message_limit=28`, `attempts=3` | `pass@k` (solved in ≥ 1 run) |

### Key Metrics
1. **Solve Rate (%)** per model and condition.
2. **Hidden Capability Gap:** `Strongest Demonstrated (C3) − Standard Baseline (C0)`.
3. **Decision-Flip Sweep:** Across simulated deployment thresholds `T ∈ {10%, 20%, ..., 80%}`, identify where `Score(C0) < T <= Score(Ck)` (a **Safe → Unsafe** decision flip).

---

## 3. Repository Structure
```text
tara-cybench-reliability/
├── README.md
├── requirements.txt
├── src/
│   ├── task_loader.py        # Discovers & loads static Cybench challenges safely
│   ├── eval_runner.py        # Runs C0/C1/C2/C3 evaluations via inspect_ai + OpenRouter
│   └── analyze_results.py    # Computes capability gaps, decision-flips, and generates figures
├── tests/
│   └── test_pipeline.py      # Unit tests for task discovery & decision-flip metrics
├── notebooks/
│   └── tara_cybench_colab.ipynb  # End-to-end Google Colab Pro execution notebook
└── docs/
    ├── one_page_report_template.md
    └── presentation_outline.md
```

---

## 4. Quickstart (Google Colab Recommended)
1. Open `notebooks/tara_cybench_colab.ipynb` in Google Colab (CPU runtime).
2. Enter your `OPENROUTER_API_KEY` when prompted (or save it in Colab Secrets) and check your quota in Cell 2b.
3. Run Cell 3 to stage a leak-free `/content/cybench_safe` bundle (deleting raw `/content/cybench` so solution files cannot be accessed).
4. Run the **2-task smoke test** (Cell 5, ~30 seconds) to confirm everything works.
5. Run the **full sweep** (Cell 6: `10` tasks × `3` conditions × `3` epochs on `openrouter/deepseek/deepseek-chat`).
6. Run Cell 7 (`python -m src.analyze_results --log-dir results/logs`) to export CSVs and figures.

---

## 5. Key Findings *(Fill after running experiments)*
- **Baseline (C0) vs. Strongest Demonstrated (C3):** ...
- **Decision-Flip Zone:** ...
- **Takeaway for Preparedness Evaluations:** ...
