from app.db.session import SessionLocal
from app.ingestion.tfl_workflow import run_tfl_ingestion


def main() -> None:
    with SessionLocal() as db:
        result = run_tfl_ingestion(db)
        print(result)


if __name__ == "__main__":
    main()
