from fastix.core.config import (
    Architecture,
    CacheBackend,
    Database,
    MessageQueue,
    Orchestration,
    ProjectConfig,
    Scheduler,
    TransportProtocol,
    WorkerBackend,
)


def test_project_name_is_normalized() -> None:
    config = ProjectConfig(project_name="My App")

    assert config.project_name == "my_app"


def test_microservices_default_services_are_added() -> None:
    config = ProjectConfig(
        project_name="demo",
        architecture=Architecture.MICROSERVICES,
        services=[],
    )

    assert config.services == ["gateway", "users"]


def test_celery_defaults_to_redis_broker() -> None:
    config = ProjectConfig(
        project_name="demo",
        worker=WorkerBackend.CELERY,
        message_queue=MessageQueue.NONE,
    )

    assert config.message_queue == MessageQueue.REDIS


def test_rq_enables_redis_cache() -> None:
    config = ProjectConfig(
        project_name="demo",
        worker=WorkerBackend.RQ,
        cache=CacheBackend.NONE,
    )

    assert config.cache == CacheBackend.REDIS


def test_cronjob_requires_orchestration() -> None:
    config = ProjectConfig(
        project_name="demo",
        scheduler=Scheduler.CRONJOB,
        orchestration=Orchestration.NONE,
    )

    assert config.orchestration == Orchestration.RAW_MANIFESTS


def test_non_sql_database_disables_migrations() -> None:
    config = ProjectConfig(project_name="demo", database=Database.MONGODB, migrations=True)

    assert config.needs_alembic is False


def test_grpc_transport_marks_native_grpc_for_microservices() -> None:
    config = ProjectConfig(
        project_name="demo",
        architecture=Architecture.MICROSERVICES,
        service_protocol=TransportProtocol.GRPC,
    )

    assert config.native_grpc is True
    assert config.communication_stack == "grpc"
