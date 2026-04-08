from typer.testing import CliRunner

from fastix.cli.main import app

runner = CliRunner()


def test_info_command_lists_supported_databases() -> None:
    result = runner.invoke(app, ["info"])

    assert result.exit_code == 0
    assert "postgres, mysql, mongodb, none" in result.stdout
    assert "snowflake" not in result.stdout


def test_list_modules_command_shows_incremental_modules() -> None:
    result = runner.invoke(app, ["list-modules"])

    assert result.exit_code == 0
    assert "container.podman" in result.stdout
    assert "orchestration.helm" in result.stdout


def test_init_command_generates_project_non_interactively(tmp_path) -> None:
    result = runner.invoke(
        app,
        [
            "init",
            "smoke_app",
            "--db",
            "postgres",
            "--container",
            "docker",
            "--cicd",
            "gitlab_ci",
            "--output",
            str(tmp_path),
        ],
    )

    project_path = tmp_path / "smoke_app"

    assert result.exit_code == 0
    assert project_path.exists()
    assert (project_path / "pyproject.toml").exists()
    assert (project_path / "Dockerfile").exists()
    assert (project_path / ".gitlab-ci.yml").exists()
