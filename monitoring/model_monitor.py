import logging

# Create logger for monitoring
logging.basicConfig(level=logging.INFO)

def log_prediction(probability, prediction):
    """
    This function logs model behavior for monitoring.
    """

    # Log fraud probability
    logging.info(f"Fraud probability: {probability}")

    # Log final decision
    logging.info(f"Fraud prediction (1=fraud, 0=normal): {prediction}")
