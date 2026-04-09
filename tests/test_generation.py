from pathlib import Path

from fastix.core.config import (
    Architecture,
    CICDProvider,
    Container,
    Database,
    MessageQueue,
    ProjectConfig,
    ScriptingTool,
    TransportProtocol,
    WorkerBackend,
)
from fastix.core.engine import ProjectGenerator
from fastix.core.registry import ModuleRegistry
from fastix.core.state import MANIFEST_PATH, load_manifest
from fastix.modules import register_all_modules


def _generate(tmp_path: Path, config: ProjectConfig) -> Path:
    ModuleRegistry.clear()
    register_all_modules()
    generator = ProjectGenerator(config, output_dir=tmp_path)
    return generator.generate()


def test_generation_respects_optional_core_files(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(
            project_name="sample_app",
            architecture=Architecture.MONOLITH,
            database=Database.POSTGRES,
            gitignore=False,
            readme=False,
            env_example=False,
            editor_config=False,
            precommit=False,
            testing=False,
            factory_boy=False,
            scripting=ScriptingTool.NONE,
            cicd=CICDProvider.NONE,
        ),
    )

    manifest = load_manifest(project_path)

    assert (project_path / "pyproject.toml").exists()
    assert (project_path / MANIFEST_PATH).exists()
    assert manifest.config.project_name == "sample_app"
    assert not (project_path / ".gitignore").exists()
    assert not (project_path / "README.md").exists()
    assert not (project_path / ".env.example").exists()
    assert not (project_path / ".editorconfig").exists()
    assert not (project_path / ".pre-commit-config.yaml").exists()
    assert not (project_path / "tests").exists()


def test_monolith_generation_adds_shared_responses_and_alembic(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(
            project_name="api_demo",
            database=Database.POSTGRES,
            migrations=True,
            precommit=False,
            scripting=ScriptingTool.NONE,
            cicd=CICDProvider.NONE,
        ),
    )

    assert (project_path / "README.md").exists()
    assert (project_path / "app" / "shared" / "responses.py").exists()
    assert (project_path / "alembic.ini").exists()
    assert (project_path / "alembic" / "env.py").exists()
    assert (project_path / "alembic" / "versions" / ".gitkeep").exists()


def test_microservice_generation_creates_clean_service_tree(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(
            project_name="mesh_demo",
            architecture=Architecture.MICROSERVICES,
            services=["gateway", "billing"],
            service_protocol=TransportProtocol.GRPC,
            native_grpc=True,
            testing=False,
            factory_boy=False,
            precommit=False,
            editor_config=False,
            env_example=False,
            scripting=ScriptingTool.NONE,
            cicd=CICDProvider.NONE,
        ),
    )

    assert (project_path / "README.md").exists()
    assert (project_path / "services" / "gateway" / "app" / "main.py").exists()
    assert (project_path / "services" / "billing" / "app" / "main.py").exists()
    assert (project_path / "shared" / "api" / "responses.py").exists()
    assert (project_path / "services" / "gateway" / "contracts" / "grpc" / "service.proto").exists()
    assert not (project_path / "services" / "gateway" / ".env.example").exists()


def test_microservice_optional_modules_follow_service_layout(tmp_path: Path) -> None:
    project_path = _generate(
        tmp_path,
        ProjectConfig(
            project_name="ecosystem_demo",
            architecture=Architecture.MICROSERVICES,
            services=["gateway", "users"],
            database=Database.POSTGRES,
            message_queue=MessageQueue.REDIS,
            worker=WorkerBackend.CELERY,
            container=Container.DOCKER,
        ),
    )

    assert (project_path / "services" / "gateway" / "Dockerfile").exists()
    assert (project_path / "services" / "users" / "Dockerfile").exists()
    assert (project_path / "services" / "gateway" / "app" / "workers" / "celery_app.py").exists()
    assert (project_path / "services" / "users" / "app" / "workers" / "celery_app.py").exists()
    assert (project_path / "services" / "gateway" / "app" / "messaging" / "redis_client.py").exists()
    assert (project_path / "services" / "gateway" / "tests" / "__init__.py").exists()
    assert (project_path / "services" / "gateway" / "tests" / "test_health.py").exists()
    assert (project_path / "services" / "gateway" / "app" / "messaging" / "__init__.py").exists()
    assert not (project_path / "app" / "workers" / "celery_app.py").exists()
