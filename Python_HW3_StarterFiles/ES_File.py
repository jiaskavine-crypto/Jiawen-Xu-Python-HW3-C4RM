
import numpy as np

def ES(losses, confidence=.95, VaR=None):
    """
    Calculate the Expected Shortfall (ES) of losses.
    
    :param losses: array of positively stated loss values
    :param alpha: risk level (e.g., 0.99 for 99%)
    :param VaR: dollar value or percentage specifying the VaR threshold
    :return: Expected Shortfall as the average of losses exceeding VaR
    """

    if VaR is None:

        VaR = np.percentile(losses, 100 * confidence)

    es_value = np.mean(losses[losses > VaR])

    return es_value