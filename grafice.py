import matplotlib.pyplot as plt
from seaborn import heatmap


def corelograma(tabel):
    plt.figure(figsize=(14, 8))
    heatmap(tabel, vmin=-1, vmax=1, cmap="RdYlBu", annot=True, fmt=".2f")
    plt.title("Corelatii intre variabile si componente")
    plt.tight_layout()
    plt.savefig("graphics/Corelatii.png")
    plt.close()
