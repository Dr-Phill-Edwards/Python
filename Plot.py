import matplotlib.pyplot as pyplot

pyplot.figure(figsize=(400, 500, "px"))
pyplot.title('Simple Plot')
pyplot.xlabel('X-axis')
pyplot.ylabel('Y-axis')
pyplot.plot([1, 2, 3, 4, 5], [2, 3, 5, 7, 11])
pyplot.show()
