import  numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

def VaR(r, confidence, principal=1):

    # Display histogram
    plt.hist(r, bins=50, alpha=0.75)
    plt.show()

    # Left-tail percentile
    percentile = np.percentile(r, (1 - confidence) * 100)

    # Dollar VaR (positive)
    out = abs(principal * percentile)

    return out