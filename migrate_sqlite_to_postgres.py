
from pathlib import Path

from sqlalchemy import create_engine, inspect, text

from app import app, db


SOURCE_DB = Path(__file__).resolve().parent / "database" / "learnquest.db"

TABLE_ORDER = [
    "user",
    "quiz_attempt",
    "revision",
    "activity",
    "tutor_chats",
    "tutor_messages",
]


def migrate_database():

    if not SOURCE_DB.exists():
        raise FileNotFoundError(
            f"SQLite database not found: {SOURCE_DB}"
        )

    with app.app_context():

        if db.engine.url.get_backend_name() != "postgresql":
            raise RuntimeError(
                "Migration stopped: destination is not PostgreSQL."
            )

        source_engine = create_engine(
            f"sqlite:///{SOURCE_DB.as_posix()}"
        )

        db.create_all()

        source_inspector = inspect(source_engine)

        for table_name in TABLE_ORDER:

            if table_name not in source_inspector.get_table_names():
                raise RuntimeError(
                    f"Source table missing: {table_name}"
                )

            if table_name not in db.metadata.tables:
                raise RuntimeError(
                    f"Model table not registered: {table_name}"
                )

        print("Checking destination database...")

        with source_engine.connect() as source_conn:
            with db.engine.begin() as target_conn:

                # Safety check: stop if destination already has data.
                for table_name in TABLE_ORDER:

                    table = db.metadata.tables[table_name]

                    count = target_conn.execute(
                        text(f'SELECT COUNT(*) FROM "{table_name}"')
                    ).scalar_one()

                    if count > 0:
                        raise RuntimeError(
                            f"Migration stopped: destination table "
                            f"'{table_name}' already contains {count} records."
                        )

                print("Destination is empty. Starting migration...")

                # Copy records in foreign-key-safe order.
                for table_name in TABLE_ORDER:

                    table = db.metadata.tables[table_name]

                    records = source_conn.execute(
                        table.select()
                    ).mappings().all()

                    if records:
                        target_conn.execute(
                            table.insert(),
                            [dict(record) for record in records]
                        )

                    print(
                        f"{table_name}: {len(records)} records copied"
                    )

                # Reset PostgreSQL ID sequences.
                for table_name in TABLE_ORDER:

                    table = db.metadata.tables[table_name]

                    if "id" not in table.columns:
                        continue

                    target_conn.execute(
                        text(
                            f"""
                            SELECT setval(
                                pg_get_serial_sequence(
                                    '{table_name}', 'id'
                                ),
                                COALESCE(
                                    (SELECT MAX(id) FROM "{table_name}"),
                                    1
                                ),
                                (SELECT MAX(id) IS NOT NULL
                                 FROM "{table_name}")
                            )
                            """
                        )
                    )

        print("\nMigration completed successfully!")

        print("\nFinal PostgreSQL record counts:")

        with db.engine.connect() as connection:

            for table_name in TABLE_ORDER:

                count = connection.execute(
                    text(f'SELECT COUNT(*) FROM "{table_name}"')
                ).scalar_one()

                print(f"{table_name}: {count}")

        source_engine.dispose()


if __name__ == "__main__":
    migrate_database()
