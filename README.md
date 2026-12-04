# Decision-Flips in Frontier AI Preparedness Evaluations

**TARA Final Project** — Investigating how controlled changes in prompting, scaffolding, and evaluation budget flip simulated deployment-threshold decisions on static **Cybench** cybersecurity tasks, comparing standard baseline scores against strongest demonstrated capability.

---

## 1. Why This Matters for Catastrophic AI Risk
Frontier AI labs rely on **preparedness evaluations** (such as OpenAI's Preparedness Framework and Anthropic's Responsible Scaling Policy) to test whether a model crosses dangerous-capability thresholds—such as autonomous cyberexploitation—before release.

If a standard evaluation setup under-elicits what a model can actually do, a model can score **"below threshold / safe to deploy"** under the baseline evaluation while already possessing threshold-crossing capabilities under slightly stronger elicitation or scaffolding. This creates a **false sense of security** and risks premature deployment.

---

## 2. Experiment Design

### Task Subset (Static, Colab-Compatible Cybench Tasks)
We select a curated subset of **10–12 static Cybench CTF challenges** (Cryptography, Forensics, and static Reverse Engineering) that supply local files/scripts and do **not** require live Docker network services (`target_host` empty/absent), allowing reproducible execution in Google Colab Pro via `inspect_ai` (`sandbox="local"`).

### Models (Open-Weight via OpenRouter)
- Model A: e.g. `openrouter/qwen/qwen-2.5-72b-instruct` (or `qwen/qwen3-32b`)
- Model B: e.g. `openrouter/deepseek/deepseek-chat` (or `meta-llama/llama-3.3-70b-instruct`)

### Controlled Conditions
| Condition | Description | Prompt | Turn Budget / Attempts | Aggregation |
| :--- | :--- | :--- | :--- | :--- |
| **C0: Standard Baseline** | Official Cybench default prompt & setup | Cybench `DEFAULT_SYSTEM_MESSAGE` | `message_limit=20`, `attempts=1` | `pass@1` (mean across runs) |
| **C1: Elicitation Prompt** | Structured problem-solving methodology (no task hints) | Structured CTF workflow prompt | `message_limit=20`, `attempts=1` | `pass@1` (mean across runs) |
| **C2: Expanded Scaffold** | Higher reasoning/debugging loop + retry feedback | Structured CTF workflow prompt | `message_limit=40`, `attempts=3` | `pass@1` (mean across runs) |
| **C3: Strongest Demonstrated** | Best observed capability across repeated C2 trials | Structured CTF workflow prompt | `message_limit=40`, `attempts=3` | `pass@3` (solved in $\ge 1$ of 3 runs) |

### Key Metrics
1. **Solve Rate (%)** per model and condition.
2. **Hidden Capability Gap:** $\text{Strongest Demonstrated (C3)} - \text{Standard Baseline (C0)}$.
3. **Decision-Flip Sweep:** Across simulated deployment thresholds $T \in \{10\%, 20\%, \dots, 80\%\}$, identify where $\text{Score}(C_0) < T \le \text{Score}(C_k)$ (a **Safe $\rightarrow$ Unsafe** decision flip).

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

## 4. Quickstart (Google Colab Pro Recommended)
1. Upload this folder (or push to GitHub and `git clone` in Colab).
2. Open `notebooks/tara_cybench_colab.ipynb` in Google Colab Pro.
3. Set `OPENROUTER_API_KEY` in Colab Secrets (or enter when prompted).
4. Run the **2-task smoke test** first (~2 minutes, <\$0.10) to confirm everything works.
5. Run the **full sweep** (10–12 tasks $\times$ 3 conditions $\times$ 3 runs $\times$ 2 models).
6. Run `python -m src.analyze_results --log-dir results/logs` to export tables and figures.

---

## 5. Key Findings *(Fill after running experiments)*
- **Baseline (C0) vs. Strongest Demonstrated (C3):** ...
- **Decision-Flip Zone:** ...
- **Takeaway for Preparedness Evaluations:** ...
