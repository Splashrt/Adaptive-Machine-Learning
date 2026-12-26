import matplotlib.pyplot as plt
from Data import NARMA10


def visualise_NARMA10(n_samples):
    """Simple visualisation of the NARMA10 equation"""
    
    u, y = NARMA10(n_samples)

    plt.plot(u)
    plt.plot(y)
    plt.show()