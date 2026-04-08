from pathlib import Path

from typer.testing import CliRunner

from fastix.cli.main import app
from fastix.core.config import Architecture, CICDProvider, Container, Orchestration, ProjectConfig, ScriptingTool
from fastix.core.engine import ProjectGenerator
from fastix.core.registry import ModuleRegistry
from fastix.core.state import apply_incremental_module, load_manifest
from fastix.modules import register_all_modules

runner = CliRunner()


def _generate(tmp_path: Path, config: ProjectConfig) -> Path:
    ModuleRegistry.clear()
    register_all_modules()
    generator = ProjectGenerator(config, output_dir=tmp_path)
    return generator.generate()


def test_inspect_command_reads_manifest(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(project_name="inspect_demo", architecture=Architecture.MICROSERVICES),
    )

    result = runner.invoke(app, ["inspect", str(project_path)])

    assert result.exit_code == 0
    assert "inspect_demo" in result.stdout
    assert "http" in result.stdout
    assert ".gitignore" in result.stdout


def test_add_module_dapr_updates_manifest_and_files(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(
            project_name="dapr_demo",
            architecture=Architecture.MICROSERVICES,
            orchestration=Orchestration.NONE,
            cicd=CICDProvider.NONE,
            scripting=ScriptingTool.NONE,
            editor_config=False,
        ),
    )

    result = runner.invoke(app, ["add-module", "dapr", "--path", str(project_path)])

    manifest = load_manifest(project_path)

    assert result.exit_code == 0
    assert manifest.config.dapr is True
    assert manifest.config.orchestration == Orchestration.RAW_MANIFESTS
    assert (project_path / "infra" / "dapr" / "config.yaml").exists()
    assert (project_path / "infra" / "k8s" / "deployment.yaml").exists()


def test_apply_incremental_module_allows_switching_container_runtime() -> None:
    config = ProjectConfig(project_name="demo", container=Container.DOCKER)

    updated = apply_incremental_module(config, "container.podman")

    assert updated.container == Container.PODMAN


def test_add_module_switches_container_runtime_and_removes_unchanged_files(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(project_name="switch_demo", container=Container.DOCKER),
    )

    result = runner.invoke(app, ["add-module", "container.podman", "--path", str(project_path)])
    manifest = load_manifest(project_path)

    assert result.exit_code == 0
    assert manifest.config.container == Container.PODMAN
    assert (project_path / "Containerfile").exists()
    assert (project_path / "podman-compose.yml").exists()
    assert not (project_path / "Dockerfile").exists()
    assert not (project_path / "docker-compose.yml").exists()
    assert "Replaced:" in result.stdout
    assert "Auto-removed:" in result.stdout


def test_add_module_switch_keeps_modified_files_and_warns(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(project_name="manual_cleanup_demo", container=Container.DOCKER),
    )
    dockerfile = project_path / "Dockerfile"
    dockerfile.write_text(dockerfile.read_text(encoding="utf-8") + "\n# local change\n", encoding="utf-8")

    result = runner.invoke(app, ["add-module", "container.podman", "--path", str(project_path)])
    manifest = load_manifest(project_path)

    assert result.exit_code == 0
    assert manifest.config.container == Container.PODMAN
    assert dockerfile.exists()
    assert (project_path / "docker-compose.yml").exists() is False
    assert "Manual Cleanup Required" in result.stdout
    assert "Dockerfile" in result.stdout
