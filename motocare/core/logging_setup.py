import logging

def setup_logging():
    logging.basicConfig(level=logging.WARNING, format='%(levelname)s %(name)s: %(message)s')
