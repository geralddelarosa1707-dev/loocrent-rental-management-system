import logging

logger = logging.getLogger("flask_app")
logger.setLevel(logging.INFO)
logger.propagate = False

log_formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
                                   datefmt="%Y-%m-%d %H:%M:%S")

if not logger.handlers:
  stream_handler = logging.StreamHandler()
  stream_handler.setLevel(logging.INFO)
  stream_handler.setFormatter(log_formatter)

  logger.addHandler(stream_handler)