import numpy as np
import matplotlib.pyplot as plt

# u(t): input (0 - 0.5)
# y(t): target output 


def NARMA10(n_samples, seed = 42):
    """NARMA10"""

    np.random.seed(seed)

    u = 0.5 * np.random.rand(n_samples)
    y = np.zeros(n_samples)

    for t in range(9, n_samples - 1):
        y[t + 1] = (0.3*y[t] + 0.05*y[t]*np.sum(y[t-9:t+1]) + 1.5*u[t-9]*u[t]+ 0.1)

    return u, y


def visualise_NARMA10(n_samples):
    """Simple visualisation of the NARMA10 equation"""
    
    u, y = NARMA10(n_samples)


    plt.plot(u)
    plt.plot(y)
    plt.show()



# visualise_NARMA10(1000)