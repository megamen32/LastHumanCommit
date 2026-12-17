"""Fast unit: non-Git plan with an ancestor .git placeholder; expected <1s, max 20s."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src/common/tools"))
import lhc_time_guard as guard


def test_learning_path_falls_back_when_ancestor_git_marker_is_invalid(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    (tmp_path / ".git").mkdir()
    plan = tmp_path / "airlock-admin" / ".planning"
    plan.mkdir(parents=True)
    (plan.parent / ".agents").mkdir()
    state = guard.learning_path(plan, "codex", "non-git-plan")
    assert state.parent == plan.parent / ".agents/shared-session/learning"
    assert state.suffix == ".json"
