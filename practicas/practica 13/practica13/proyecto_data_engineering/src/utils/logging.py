import logging

def setup_logging(level="INFO"):
    logging.basicConfig(
        format='%(asctime)s %(levelname)s %(message)s',
        level=getattr(logging, level)
    )

def log_info(msg):
    logging.info(msg)

def log_error(msg):
    logging.error(msg)