# Analiza datelor despre vinuri

Proiectul urmărește analiza caracteristicilor chimice ale unor probe de vin, folosind analiza componentelor principale (ACP) și clustering ierarhic.

## Setul de date

Setul [Wine, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/109/wine) conține 178 de probe, 13 caracteristici numerice și o coloană cu soiul fiecărei probe. Datele se află în `data_in/wine.csv`.

## Structura proiectului

- `data_in/` — datele de intrare.
- `data_out/` — tabelele rezultate din analiză.
- `graphics/` — graficele rezultate din analiză.
- `main.py` — pașii principali ai analizei.
- `functii.py` — funcții pentru prelucrare și calcule.
- `grafice.py` — funcții pentru reprezentări grafice.

## Pregătirea datelor

Sursa setului precizează că nu există valori lipsă. Cele 13 variabile numerice sunt standardizate înainte de analiză. Coloana `class` este păstrată separat și folosită pentru vizualizare și compararea rezultatelor, nu pentru calculul ACP sau al clusterelor.

## Analiza componentelor principale

Primele două componente explică împreună aproximativ 55,41% din varianța datelor, iar primele cinci explică 80,16%.

![Varianța componentelor](graphics/Varianta.png)

Prima componentă este puternic corelată negativ cu flavonoidele și cu fenolii totali. A doua este corelată pozitiv cu intensitatea culorii și cu alcoolul.

![Corelațiile variabilelor cu componentele](graphics/Corelatii.png)

Testul Bartlett a dat o valoare p de aproximativ 2,47 × 10⁻²²⁴. Rezultatul indică existența unor corelații între variabile și susține folosirea ACP.

## Clustering ierarhic

Am aplicat metoda `complete` pe cele 13 variabile standardizate. Partiția aleasă după cel mai mare salt din dendrogramă are 2 clustere și un scor silhouette de 0,162. Am analizat și o partiție cu 3 clustere, care are un scor de 0,204. Scorul mai mare indică o separare ceva mai bună, dar grupurile nu sunt foarte bine separate.

![Dendrograma](graphics/Dendrograma.png)

![Partiția cu trei clustere](graphics/Partitie_3.png)

Testul chi-pătrat pentru partiția cu 3 clustere a dat o valoare p de aproximativ 6,26 × 10⁻⁴⁸, indicând o asociere între clustere și clasele cunoscute. Frecvența așteptată minimă este 13,75. Testul presupune și independența observațiilor, care depinde de modul în care au fost colectate probele. Clusterele nu coincid perfect cu clasele.

## Concluzii

Primele 5 componente ACP păstrează peste 80% din varianța celor 13 variabile. Dintre cele două partiții analizate, cea cu 3 clustere are un scor silhouette mai bun, dar separarea grupurilor rămâne modestă. Graficul partiției folosește doar primele două componente și reprezintă o vedere parțială a datelor.
