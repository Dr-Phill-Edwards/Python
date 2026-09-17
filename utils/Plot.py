import numpy
import matplotlib.pyplot as pyplot

class Plotter:

    def __init__(plot, width, height, title):
        pyplot.figure(figsize=(width, height, "px"))
        pyplot.title(title)

    def set_labels(plot, X, Y):
        pyplot.xlabel(X)
        pyplot.ylabel(Y)

    def plot_histogram(plot, data, weights, labels, colours):
        pyplot.hist(data, label=labels, color=colours, weights=weights, bins=len(data))

    def display(plot):
        pyplot.legend()
        pyplot.show()

    def plot_peaks (plot, X, Ymin, Ymax, colour, label, linestyle):
        pyplot.axvline(X, Ymin, Ymax, color=colour, linestyle=linestyle, label=label)

    def save(plot, file):
        pyplot.savefig (file)

