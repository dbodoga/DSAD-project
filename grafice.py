import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram
from seaborn import heatmap, scatterplot


def plot_varianta(valori_proprii):
    componente = range(1, len(valori_proprii) + 1)
    plt.figure(figsize=(9, 6))
    plt.plot(componente, valori_proprii, marker="o")
    plt.xticks(componente)
    plt.xlabel("Componenta")
    plt.ylabel("Varianta")
    plt.title("Varianta componentelor principale")
    plt.tight_layout()
    plt.savefig("graphics/Varianta.png")
    plt.close()


def corelograma(tabel):
    plt.figure(figsize=(14, 8))
    heatmap(tabel, vmin=-1, vmax=1, cmap="RdYlBu", annot=True, fmt=".2f")
    plt.title("Corelatii intre variabile si componente")
    plt.tight_layout()
    plt.savefig("graphics/Corelatii.png")
    plt.close()


def plot_scoruri(scoruri, clase):
    plt.figure(figsize=(9, 6))
    scatterplot(data=scoruri, x="C1", y="C2", hue=clase)
    plt.title("Scorurile pe primele doua componente")
    plt.tight_layout()
    plt.savefig("graphics/Scoruri.png")
    plt.close()


def plot_ierarhie(ierarhie):
    plt.figure(figsize=(12, 6))
    dendrogram(ierarhie, no_labels=True)
    plt.title("Dendrograma vinurilor")
    plt.xlabel("Probe de vin")
    plt.ylabel("Distanta")
    plt.tight_layout()
    plt.savefig("graphics/Dendrograma.png")
    plt.close()


def plot_partitie(scoruri, partitie, nume_fisier):
    plt.figure(figsize=(9, 6))
    scatterplot(data=scoruri, x="C1", y="C2", hue=partitie, palette="deep")
    plt.title("Grupurile pe primele doua componente")
    plt.tight_layout()
    plt.savefig(nume_fisier)
    plt.close()
