import logging

logger = logging.getLogger(__name__)


#DEBUG>INFO>WARNING>ERROR>CRITICAL
def configure_logger():
    logging.basicConfig(
        level=logging.INFO,
        format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )