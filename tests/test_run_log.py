"""Test khung module `run_log` (Tiền – B1): chỉ kiểm import được và đủ tên theo INTERFACES_v1.md §4.

Người sở hữu (Tiền) bổ sung test cho logic khi điền thân hàm.
"""

import json

import pytest

import src.run_log.run_log as run_log_module
from src.run_log.run_log import start_run, log, end_run


@pytest.fixture
def output_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(run_log_module, "OUTPUTS", tmp_path)
    return tmp_path


def test_start_run_normal(output_dir):
    run_dir = start_run("A2", {"seed": 42})

    assert run_dir.exists()
    assert run_dir.parent == output_dir / "logs"
    assert (run_dir / "config.json").is_file()
    assert (run_dir / "env.json").is_file()
    assert (run_dir / "run.log").is_file()


def test_start_run_smoke(output_dir):
    run_dir = start_run("A2", {"seed": 42}, smoke=True)

    assert run_dir.exists()
    assert run_dir.parent == output_dir / "_smoke" / "logs"


def test_config_json(output_dir):
    config = {"seed": 42, "test_size": 0.2}

    run_dir = start_run("B1", config)

    saved = json.loads(
        (run_dir / "config.json").read_text(encoding="utf-8")
    )

    assert saved["task_code"] == "B1"
    assert saved["smoke"] is False
    assert saved["config"] == config


def test_env_json(output_dir):
    run_dir = start_run("B1", {})

    saved = json.loads(
        (run_dir / "env.json").read_text(encoding="utf-8")
    )

    assert "python_version" in saved
    assert "platform" in saved
    assert "pandas" in saved
    assert "numpy" in saved
    assert "scikit_learn" in saved


def test_log_appends_line(output_dir):
    run_dir = start_run("A2", {})

    log(run_dir, "Training started")
    log(run_dir, "Training completed")

    content = (run_dir / "run.log").read_text(encoding="utf-8")

    assert "Training started" in content
    assert "Training completed" in content


def test_end_run_writes_summary(output_dir):
    run_dir = start_run("A2", {})
    summary = {"accuracy": 0.95, "status": "completed"}

    end_run(run_dir, summary)

    content = (run_dir / "run.log").read_text(encoding="utf-8")

    assert "RUN END" in content
    assert "SUMMARY:" in content
    assert "0.95" in content
    assert "completed" in content


def test_invalid_task_code(output_dir):
    with pytest.raises(ValueError):
        start_run("../A2", {})


def test_invalid_config(output_dir):
    with pytest.raises(TypeError):
        start_run("A2", [])


def test_log_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        log(tmp_path, "test")


def test_end_run_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        end_run(tmp_path, {"status": "done"})
