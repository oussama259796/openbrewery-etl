import logging
from pathlib import Path


def setup_logging(log_file= "logs/app.log") :
    Path(log_file).parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        filename=log_file,
        encoding="utf-8"
    )