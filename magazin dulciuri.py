import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import pandas as pd
import csv
#magazin dulciuri
nume="Delice"
produse=['ciocolata', 'bomboane', 'napolitane', 'fursecuri', 'biscuiti','inghetata']
pret_produse={'ciocolata':10, 'inghetata':12,'napolitane':3,
              'bomboane':2,'fursecuri':4,'biscuiti':3}
produse_stoc = (
    ("Ciocolata", 10, "Tablete", 50),
    ("Inghetata", 12, "Desert rece", 30),
    ("Napolitane", 3, "Biscuiți", 100),
    ("Bomboane", 2, "Dulciuri mici", 200),
    ("Fursecuri", 4, "Patiserie", 40),
    ("Biscuiți", 3, "Patiserie", 60)
)
data_deschidere=('01/11/2025') #tuplu
print(f"Magazinul s-a deschis pe {data_deschidere}")
print(f"Magazinul de dulciuri se numeste {nume} si are {len(produse)} sortimente de produse.")
print(f"Pretul produselor din magazin este: ciocolata {pret_produse['ciocolata']} ron, inghetata {pret_produse['inghetata']} ron, bomboane {pret_produse['bomboane']} ron, napolitane {pret_produse['napolitane']} ron, fursecuri {pret_produse['fursecuri']} ron, biscuiti {pret_produse['biscuiti']} ron")



#introducem un produs nou
produse.append('cereale')
pret_produse['cereale']=10

for cheie, valoare in pret_produse.items():
    print(f"Produsul {cheie} costa {valoare}.")

vanzari_magazin=pd.read_excel(r"C:\Users\Cristi\Desktop\Facultate\pachete s\proiect\MagazinDulciuri.xlsx")
print(vanzari_magazin.head(0))


produs_cautat=produse[6] #cereale
if produs_cautat not in vanzari_magazin['Produs']:
    print("produsul nu a avut vanzari, deci il vom elimina")
    produse.pop(6)
    del pret_produse['cereale']
    print(f"noua lista de produse: {produse}")

else:
    print("produsul merita pastrat")



#vanzarile
#vanzari_produse=list(zip(vanzari_magazin['Produs'], vanzari_magazin['cantitate'] * vanzari_magazin['pret/buc']))
#print(vanzari_produse)

vanzari_ciocolata=0
vanzari_inghetata=0
vanzari_napolitane=0
vanzari_bomboane=0
vanzari_fursecuri=0
vanzari_biscuiti=0


for x, row in vanzari_magazin.iterrows():
    if row['Produs']=='ciocolata':
       vanzari_ciocolata= vanzari_ciocolata+  row['pret/buc']*row['cantitate']
    elif row['Produs']=='inghetata':
        vanzari_inghetata=vanzari_inghetata+row['cantitate']*row['pret/buc']
    elif row['Produs']=='napolitane':
        vanzari_napolitane=vanzari_napolitane+row['pret/buc']*row['cantitate']
    elif row['Produs']=='bomboane':
        vanzari_bomboane=vanzari_bomboane+row['cantitate']*row['pret/buc']
    elif row['Produs']=='fursecuri':
        vanzari_fursecuri=vanzari_fursecuri+row['cantitate']*row['pret/buc']
    else:
        vanzari_biscuiti=vanzari_biscuiti+row['pret/buc']*row['cantitate']


print(f" Vanzarile pt. ciocolata sunt de {vanzari_ciocolata} ron, pt. inghetata {vanzari_inghetata} ron, pt. biscuiti de {vanzari_biscuiti} ron ,pentru napolitane {vanzari_napolitane} ron, pentru bomboane {vanzari_bomboane}, pt fursecuri {vanzari_fursecuri} ron, iar pentru biscuiti {vanzari_biscuiti} ron")
print(f"Vanzari totale sunt de  {vanzari_biscuiti+vanzari_bomboane+vanzari_ciocolata+vanzari_fursecuri+vanzari_inghetata+vanzari_napolitane} ron")
vanzari_totale=vanzari_inghetata+vanzari_napolitane+vanzari_biscuiti+vanzari_bomboane+vanzari_ciocolata+vanzari_fursecuri




#functii agregate + statistica descriptiva
print(f"cea mai mare cantitate vanduta dintr-un produs este de {vanzari_magazin['cantitate'].max()}")
print(f"cea mai mica cantitate vanduta dintr-un produs este de {vanzari_magazin['cantitate'].min()}")
print(f"magazinul a vandut in total {vanzari_magazin['cantitate'].sum()} produse")
print(f"media vanzarilor este {vanzari_magazin['cantitate'].mean()}")
print(f"mediana vanzarilor este {vanzari_magazin['cantitate'].median()}")
print(f"modul vanzarilor este  {vanzari_magazin['cantitate'].mode()}")
print(f"varianta vanzarilor este {round(vanzari_magazin['cantitate'].var(),2)}")
print(f"abaterea standard a vanzarilor este {round(vanzari_magazin['cantitate'].std(),2)}")

#loc+iloc
print(f"vanzarile de ciocolata au avut loc in urmatoarele date: {vanzari_magazin.loc[vanzari_magazin['Produs']=='ciocolata','Data_comanda']}")
print(f"lunile in care s-au vandut  napolitane sunt: {vanzari_magazin.loc[vanzari_magazin['Produs']=='napolitane','Data_comanda']}")
print(f"vanzarile de bomboane au avut loc in urmatoarele date: {vanzari_magazin.iloc[3:6,0:1]}")
produse_peste_4_ron = vanzari_magazin.loc[vanzari_magazin['pret/buc'] > 4, 'Produs'].unique()
print(f"Produsele care costa peste 4 ron sunt: {list(produse_peste_4_ron)}")

#merge + join

clienti=pd.DataFrame({'id_client':[1,2,3,4,5], 'Nume':['Cristi', 'Andrei', 'Mihai', 'Ion', 'Maria'], 'Varsta':[20, 25, 30, 35, 40]})
comenzi=pd.DataFrame({'id_comanda': [11,22,33,44,55], 'id_client':[1,2,3,4,5], 'Produs':['ciocolata', 'bomboane', 'napolitane', 'fursecuri', 'biscuiti'], 'Data_comanda':['01/11/2025','02/11/2025','03/11/2025','04/11/2025','05/11/2025']})
comenzi_clienti=pd.merge(clienti, comenzi, on='id_client', how='inner')
print(comenzi_clienti)

produse_noi=pd.DataFrame({'denumire' :['cicolata fistic', 'vafa caramel', 'rulada cu bezea'], 'alergeni':['lapte', 'oua', 'oua']})
pret_produse_noi=pd.DataFrame({'pret/buc':[20,15,16], 'se poate cumpara la kg?':['Nu', 'Nu', 'Da']})
produse_noi=produse_noi.join(pret_produse_noi)
print(produse_noi)

produse_noi.to_csv("produse_noi.csv", index=True)
verificare=pd.read_csv("produse_noi.csv")
print("citire din csv")
print(verificare)

#grafice
plt.hist(vanzari_magazin['cantitate'], bins=10, color='pink')
plt.xlabel('Cantitate')
plt.ylabel('Frecventa')
plt.title('Cantiatea cumparata')
plt.show()




X = np.array([[12], [9.3], [2.5], [2], [12.8], [20], [22.3], [16], [3.5], [4],[3]])  #pretul pe care l-am facut intr-un vector 2d
Y = np.array([10,11, 40,31, 7, 2, 1, 8, 23, 21, 30])  #cantitatea
model = LinearRegression() #cream model liniar de regresie
model.fit(X, Y)#ii aratam modelului care e variabila dependenta (Y) si cea independenta (X)

#aflam coeficientii
intercept = model.intercept_
coefficient = model.coef_[0]
print(f"Intercept: {intercept:.2f}")
print(f"Coefficient-Pretul: {coefficient:.2f}")
print(f"Daca pretul creste cu un ron, atunci cantitatea cumparata va scadea cu {round(coefficient, 2)} bucati.")

# Calculam R-squared 
Y_pred = model.predict(X) 
r_squared = model.score(X, Y)

#facem predictii
X_min = np.min(X)
X_max = np.max(X)
X_new = np.array([[X_min], [X_max]])
Y_new = model.predict(X_new)

#facem graficul
plt.scatter(X, Y, color='#03d5ba')
plt.plot(X_new, Y_new, 'r-', linewidth=2, color="#ff00cd")

#adaugam pe grafic ecuati si R squared + interpretare
equation = f'Y = {coefficient:.2f}X + {intercept:.2f}'
plt.text(X_min, np.max(Y), equation, fontsize=12, color='#ff00cd')
plt.text(X_min, np.max(Y) - 2, f'R² = {r_squared:.3f}', fontsize=12, color='#ff00cd')
plt.text(X_min, np.max(Y)-4, "Daca pretul creste cu un ron, atunci cantitatea cumparata va scadea cu 1,61 bucati."  )
plt.xlabel('Pretul')
plt.ylabel('Cantitatea cumparata')
plt.title('Regresia intre pret si cantitatea vanduta')
plt.show()