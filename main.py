import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import linkage
from scipy.stats import chi2_contingency
from sklearn.metrics import silhouette_samples, silhouette_score
from functii import acp, tabelare_varianta, salvare_ndarray, calcul_partitie, test_bartlett
from grafice import corelograma, plot_varianta, plot_scoruri, plot_ierarhie, plot_partitie

tabel = pd.read_csv("data_in/wine.csv")

clase = tabel["class"]
variabile = tabel.drop(columns="class")

x = variabile.values

statistica, grade_libertate, p = test_bartlett(x)
pd.DataFrame({
    "Statistica": [statistica],
    "Grade de libertate": [grade_libertate],
    "Valoare p": [p]
}).to_csv("data_out/Test_Bartlett.csv", index=False)

x_standardizat, valori_proprii, vectori_proprii = acp(x)
t_varianta = tabelare_varianta(valori_proprii)
t_varianta.to_csv("data_out/Varianta.csv")
plot_varianta(valori_proprii)

scoruri = x_standardizat @ vectori_proprii
t_scoruri = salvare_ndarray(scoruri, tabel.index, t_varianta.index, "data_out/Scoruri.csv")
plot_scoruri(t_scoruri, clase)

m = x.shape[1]
corelatii = np.corrcoef(x, scoruri, rowvar=False)[:m, m:]
t_corelatii = salvare_ndarray(corelatii, variabile.columns, t_varianta.index, "data_out/Corelatii.csv")
corelograma(t_corelatii)

ierarhie = linkage(x_standardizat, method="complete")
plot_ierarhie(ierarhie)

k, partitie = calcul_partitie(ierarhie)
plot_partitie(t_scoruri, partitie, "graphics/Partitie.png")
scoruri_silhouette = silhouette_samples(x_standardizat, partitie)
scor_silhouette = silhouette_score(x_standardizat, partitie)

pd.DataFrame({
    "Clasa": clase,
    "Cluster": partitie,
    "Scor silhouette": scoruri_silhouette
}).to_csv("data_out/Partitie.csv", index_label="Proba")

pd.DataFrame({
    "Numar clustere": [k],
    "Scor silhouette": [scor_silhouette]
}).to_csv("data_out/Evaluare_clustering.csv", index=False)

k3, partitie3 = calcul_partitie(ierarhie, 3)
plot_partitie(t_scoruri, partitie3, "graphics/Partitie_3.png")
scoruri_silhouette3 = silhouette_samples(x_standardizat, partitie3)
scor_silhouette3 = silhouette_score(x_standardizat, partitie3)

pd.DataFrame({
    "Clasa": clase,
    "Cluster": partitie3,
    "Scor silhouette": scoruri_silhouette3
}).to_csv("data_out/Partitie_3.csv", index_label="Proba")

pd.DataFrame({
    "Numar clustere": [k3],
    "Scor silhouette": [scor_silhouette3]
}).to_csv("data_out/Evaluare_3.csv", index=False)

tabel_clase = pd.crosstab(clase, partitie3, rownames=["Clasa"], colnames=["Cluster"])
tabel_clase.to_csv("data_out/Clase_Clustere.csv")

statistica_chi2, p_chi2, grade_libertate_chi2, frecvente_asteptate = chi2_contingency(tabel_clase)
pd.DataFrame({
    "Statistica": [statistica_chi2],
    "Grade de libertate": [grade_libertate_chi2],
    "Valoare p": [p_chi2],
    "Frecventa asteptata minima": [frecvente_asteptate.min()]
}).to_csv("data_out/Test_Chi2.csv", index=False)
