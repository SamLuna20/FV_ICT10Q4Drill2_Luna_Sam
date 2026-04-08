import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    # Numpy arrays for operations
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])

    # Perform operations
    sum_ab = a + b
    product_ab = a * b
    power_ab = a ** b

    # Print the results
    print("a + b =", sum_ab)
    print("a * b =", product_ab)
    print("a ** b =", power_ab)

    # Plotting example
    boxes = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    sold_boxes = np.array([1, 7, 2, 5, 3, 4, 6])
    
    plt.figure()
    plt.plot(boxes, sold_boxes, marker='o')
    plt.title("Cupcakes Sold")
    plt.xlabel("Days")
    plt.ylabel("Number of Cupcakes")
    plt.grid(True)
    plt.show()

# Call the function
sample_numpy(1)