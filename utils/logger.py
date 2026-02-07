import logging

def get_logger(name):
    """
    This function creates and returns a logger object.
    Logger is used to print useful information while program is running.
    """
    
    logging.basicConfig(
        level=logging.INFO,  # INFO means normal important messages
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    
    return logging.getLogger(name)
