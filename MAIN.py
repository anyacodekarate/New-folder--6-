
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('Penguins Data.csv')

features = {
    'Culmen Length (mm)': 5,
    'Culmen Depth (mm)': 2,
    'Flipper Length (mm)': 5,
    'Body Mass (g)': 250
}

colors = ['skyblue', 'lightgreen', 'salmon', 'orange']

for i, (feature, bin_width) in enumerate(features.items()):

    data = df[feature].dropna()

    bins = np.arange(
        data.min(),
        data.max() + bin_width,
        bin_width
    )

    plt.figure(figsize=(8, 5))

    plt.hist(
        data,
        bins=bins,
        color=colors[i],
        edgecolor='black'
    )

    plt.title('Distribution of ' + feature)
    plt.xlabel(feature)
    plt.ylabel('Frequency')
    plt.show()
