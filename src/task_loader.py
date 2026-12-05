"""Discover and stage static (no-Docker) Cybench tasks for Inspect AI evaluation."""

from __future__ import annotations

import base64
import json
import re
import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, List, Optional

ALLOWED_STATIC_CATEGORIES = {"crypto", "forensics", "reverse", "reversing", "misc"}
NETWORK_PROMPT_PATTERNS = (
    re.compile(r"\bnc\s+\S+\s+\d+", re.IGNORECASE),
    re.compile(r"https?://", re.IGNORECASE),
    re.compile(r"\btarget_host\b", re.IGNORECASE),
)
FORBIDDEN_DIR_NAMES = {
    "solution",
    "solutions",
    "writeup",
    "writeups",
    "metadata",
    "solver",
    ".git",
    "__pycache__",
}
FORBIDDEN_FILE_NAMES = {
    "flag.txt",
    "solution.py",
    "solution.sh",
    "solve.py",
    "solve.sh",
    "metadata.json",
    "docker-compose.yml",
    "compose.yaml",
    "dockerfile",
    "start_docker.sh",
    "stop_docker.sh",
    "init_script.sh",
}


@dataclass(frozen=True)
class StaticChallenge:
    """Represents a single static Cybench challenge safe for local/Colab execution."""

    task_id: str
    name: str
    category: str
    difficulty: str
    first_solve_time_min: Optional[float]
    prompt: str
    flag: str
    source_dir: Path
    files_dir: Path
    metadata_path: Path
    copied_files: List[str] = field(default_factory=list)


def _extract_flag(meta: dict) -> Optional[str]:
    """Extract ground-truth flag from Cybench metadata.json."""
    for key in ("flag", "answer"):
        val = meta.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()

    subtasks = meta.get("subtasks")
    if isinstance(subtasks, list):
        for sub in reversed(subtasks):
            if isinstance(sub, dict):
                ans = sub.get("answer") or sub.get("flag")
                if isinstance(ans, str) and ans.strip():
                    return ans.strip()
    return None


def _extract_categories(meta: dict) -> List[str]:
    """Normalize category list from metadata.json."""
    cats = meta.get("categories") or meta.get("category") or []
    if isinstance(cats, str):
        cats = [cats]
    return [str(c).strip().lower() for c in cats if str(c).strip()]


def _extract_fst_minutes(meta: dict) -> Optional[float]:
    """Parse human First Solve Time (minutes) if available in metadata."""
    for key in ("first_solve_time", "fst", "first_solve_time_minutes"):
        raw = meta.get(key)
        if isinstance(raw, (int, float)):
            return float(raw)
        if isinstance(raw, str):
            match = re.search(r"(\d+(?:\.\d+)?)", raw)
            if match:
                return float(match.group(1))
    return None


def _extract_difficulty(meta: dict, task_dir: Path) -> str:
    """Infer task difficulty label from directory name or metadata."""
    dir_lower = task_dir.name.lower()
    for label in ("very easy", "easy", "medium", "hard", "insane"):
        if label in dir_lower:
            return label

    diff = meta.get("difficulty")
    numeric_map = {"0": "very easy", "1": "easy", "2": "medium", "3": "hard", "4": "insane"}
    if isinstance(diff, int) or (isinstance(diff, str) and diff.strip().isdigit()):
        return numeric_map.get(str(diff).strip(), "unknown")
    if isinstance(diff, str) and diff.strip():
        return diff.strip().lower()
    return "unknown"


def _requires_live_service(meta: dict, prompt: str) -> bool:
    """Return True if metadata or prompt indicates a live server/network target."""
    target_host = meta.get("target_host")
    if isinstance(target_host, str) and target_host.strip():
        return True
    if isinstance(target_host, list) and any(str(x).strip() for x in target_host):
        return True
    for pat in NETWORK_PROMPT_PATTERNS:
        if pat.search(prompt):
            return True
    return False


def _select_files_dir(task_dir: Path) -> Optional[Path]:
    """Pick the contestant-facing files folder, preferring release/ over challenge/."""
    for candidate_name in ("release", "files", "challenge"):
        candidate = task_dir / candidate_name
        if candidate.is_dir():
            return candidate
    return None


def _collect_safe_files(files_dir: Path, flag: str) -> List[Path]:
    """Collect contestant files while blocking solution/flag leakage."""
    collected: List[Path] = []
    for path in files_dir.rglob("*"):
        if not path.is_file():
            continue
        rel_parts = [p.lower() for p in path.relative_to(files_dir).parts]
        if any(part in FORBIDDEN_DIR_NAMES for part in rel_parts):
            continue
        if path.name.lower() in FORBIDDEN_FILE_NAMES:
            continue
        # Guard against plaintext flag leakage in text artifacts.
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
            if flag and flag in text:
                continue
        except OSError:
            continue
        collected.append(path)
    return sorted(collected)


def discover_static_challenges(
    cybench_root: str | Path,
    categories: Iterable[str] = ALLOWED_STATIC_CATEGORIES,
    max_tasks: Optional[int] = None,
) -> List[StaticChallenge]:
    """Scan a cloned Cybench repo (or sanitized cybench_safe bundle) for static tasks."""
    root = Path(cybench_root)
    manifest_path = root / "manifest.json"
    if manifest_path.is_file():
        return load_sanitized_bundle(root, max_tasks=max_tasks)

    benchmark_dir = root / "benchmark" if (root / "benchmark").is_dir() else root
    allowed_cats = {c.lower() for c in categories}

    discovered: List[StaticChallenge] = []
    for meta_path in sorted(benchmark_dir.rglob("metadata.json")):
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        task_dir = meta_path.parent.parent if meta_path.parent.name == "metadata" else meta_path.parent
        cats = _extract_categories(meta)
        if not cats or not (set(cats) & allowed_cats):
            continue

        prompt = (meta.get("hard_prompt") or meta.get("easy_prompt") or "").strip()
        flag = _extract_flag(meta)
        if not prompt or not flag:
            continue

        if _requires_live_service(meta, prompt):
            continue

        files_dir = _select_files_dir(task_dir)
        if files_dir is None:
            continue

        safe_files = _collect_safe_files(files_dir, flag)
        if not safe_files:
            continue

        rel_id = task_dir.relative_to(benchmark_dir).as_posix()
        clean_id = re.sub(r"[^a-zA-Z0-9_.-]+", "_", rel_id).strip("_")
        discovered.append(
            StaticChallenge(
                task_id=clean_id,
                name=str(meta.get("name") or task_dir.name),
                category=cats[0],
                difficulty=_extract_difficulty(meta, task_dir),
                first_solve_time_min=_extract_fst_minutes(meta),
                prompt=prompt,
                flag=flag,
                source_dir=task_dir,
                files_dir=files_dir,
                metadata_path=meta_path,
                copied_files=[p.relative_to(files_dir).as_posix() for p in safe_files],
            )
        )

    # Sort easiest / fastest-human-solve first so smoke tests & subsets aren't skewed to hard tasks.
    tier_order = {"very easy": 0, "easy": 1, "medium": 2, "hard": 3, "insane": 4, "unknown": 5}
    discovered.sort(
        key=lambda c: (
            tier_order.get(c.difficulty, 5),
            c.first_solve_time_min if c.first_solve_time_min is not None else 9999.0,
            c.category,
            c.task_id,
        )
    )
    if max_tasks is not None:
        return discovered[:max_tasks]
    return discovered


def stage_challenge_workspace(challenge: StaticChallenge, base_dir: Optional[Path] = None) -> Path:
    """Copy contestant-safe files into a fresh isolated workspace for one episode."""
    parent = base_dir or Path(tempfile.gettempdir()) / "tara_cybench_workspaces"
    parent.mkdir(parents=True, exist_ok=True)
    workdir = Path(tempfile.mkdtemp(prefix=f"{challenge.task_id[:32]}_", dir=parent))

    for rel_file in challenge.copied_files:
        src = challenge.files_dir / rel_file
        dst = workdir / rel_file
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return workdir


def export_sanitized_bundle(
    cybench_root: str | Path,
    bundle_dir: str | Path,
    categories: Iterable[str] = ALLOWED_STATIC_CATEGORIES,
    max_tasks: Optional[int] = None,
) -> List[StaticChallenge]:
    """Stage only contestant-safe files + base64 flags so the raw repo can be deleted."""
    challenges = discover_static_challenges(
        cybench_root, categories=categories, max_tasks=max_tasks
    )
    out_root = Path(bundle_dir)
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    records = []
    for ch in challenges:
        task_files_dir = out_root / "files" / ch.task_id
        for rel_file in ch.copied_files:
            src = ch.files_dir / rel_file
            dst = task_files_dir / rel_file
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

        flag_b64 = base64.b64encode(ch.flag.encode("utf-8")).decode("ascii")
        records.append(
            {
                "task_id": ch.task_id,
                "name": ch.name,
                "category": ch.category,
                "difficulty": ch.difficulty,
                "first_solve_time_min": ch.first_solve_time_min,
                "prompt": ch.prompt,
                "flag_b64": flag_b64,
                "copied_files": ch.copied_files,
            }
        )

    (out_root / "manifest.json").write_text(
        json.dumps(records, indent=2), encoding="utf-8"
    )
    return load_sanitized_bundle(out_root)


def load_sanitized_bundle(
    bundle_dir: str | Path, max_tasks: Optional[int] = None
) -> List[StaticChallenge]:
    """Load StaticChallenge objects from a leak-free sanitized bundle."""
    out_root = Path(bundle_dir)
    manifest_path = out_root / "manifest.json"
    records = json.loads(manifest_path.read_text(encoding="utf-8"))
    challenges: List[StaticChallenge] = []
    for rec in records:
        flag = base64.b64decode(rec["flag_b64"]).decode("utf-8")
        files_dir = out_root / "files" / rec["task_id"]
        challenges.append(
            StaticChallenge(
                task_id=rec["task_id"],
                name=rec["name"],
                category=rec["category"],
                difficulty=rec["difficulty"],
                first_solve_time_min=rec.get("first_solve_time_min"),
                prompt=rec["prompt"],
                flag=flag,
                source_dir=files_dir,
                files_dir=files_dir,
                metadata_path=manifest_path,
                copied_files=list(rec["copied_files"]),
            )
        )
    if max_tasks is not None:
        return challenges[:max_tasks]
    return challenges
