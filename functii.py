import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import fcluster
from scipy.stats import chi2


def acp(x):
    n = x.shape[0]
    x_standardizat = (x - np.mean(x, axis=0)) / np.std(x, axis=0)
    matrice_corelatii = x_standardizat.T @ x_standardizat / n
    valori_proprii, vectori_proprii = np.linalg.eig(matrice_corelatii)
    ordine = np.flip(np.argsort(valori_proprii))
    return x_standardizat, valori_proprii[ordine], vectori_proprii[:, ordine]


def tabelare_varianta(valori_proprii):
    procente = valori_proprii * 100 / sum(valori_proprii)
    tabel = pd.DataFrame({
        "Varianta": valori_proprii,
        "Varianta cumulata": np.cumsum(valori_proprii),
        "Procent varianta": procente,
        "Procent cumulat": np.cumsum(procente)
    }, index=["C" + str(i + 1) for i in range(len(valori_proprii))])
    tabel.index.name = "Componenta"
    return tabel


def salvare_ndarray(x, nume_linii, nume_coloane, nume_fisier):
    tabel = pd.DataFrame(x, index=nume_linii, columns=nume_coloane)
    tabel.to_csv(nume_fisier)
    return tabel


def calcul_partitie(ierarhie, k=None):
    if k is None:
        diferente = np.diff(ierarhie[:, 2])
        n = len(ierarhie) + 1
        k = n - (np.argmax(diferente) + 1)
    partitie = fcluster(ierarhie, k, criterion="maxclust")
    return k, partitie


def test_bartlett(x):
    n, m = x.shape
    corelatii = np.corrcoef(x, rowvar=False)
    statistica = -(n - 1 - (2 * m + 5) / 6) * np.linalg.slogdet(corelatii)[1]
    grade_libertate = m * (m - 1) // 2
    p = chi2.sf(statistica, grade_libertate)
    return statistica, grade_libertate, p
