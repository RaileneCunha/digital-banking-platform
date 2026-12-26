from alembic.config import Config
from alembic.script import ScriptDirectory


def test_alembic_configuration() -> None:
    """Verify that the Alembic migration configuration is valid."""
    config = Config("alembic.ini")
    script_location = config.get_main_option("script_location")
    assert script_location.endswith("/alembic")


def test_initial_migration_exists() -> None:
    """Verify that the initial database migration exists."""
    config = Config("alembic.ini")
    script = ScriptDirectory.from_config(config)
    revision = script.get_revision("914fcd58a50d")
    assert revision is not None
    assert revision.revision == "914fcd58a50d"


def test_migration_revision_chain() -> None:
    """Verify that the initial migration revision chain is valid"""
    config = Config("alembic.ini")
    script = ScriptDirectory.from_config(config)
    revision = script.get_revision("914fcd58a50d")
    assert revision.down_revision is None
    assert script.get_base() == "914fcd58a50d"
    assert script.get_heads() == ["914fcd58a50d"]
