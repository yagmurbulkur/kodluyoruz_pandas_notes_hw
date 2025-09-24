# Pandas kütüphanesi veriyi analiz etmek için kullanılır. Veri bilimi projelerinde,veri okuma, veri ön işleme gibi adımlarda kullanılır.
# Pandasta en çok kullanılan veri yapılar Series ve DataFrame yapılarıdır.


#Seriler
#Seriler bir tablodaki sütunlar gibidir. Bir boyutlu arraylerdir.


#pip install pandas

import pandas as pd

seri = pd.Series([12,47,34,66,50])
seri

type(seri)


#indexbilgisial
seri.index


#boyutbilgisial
seri.ndim

#değerlere array formatında erişmek istersek values methodunu kullanabiliriz.
seri.values



#foksiyonun içine girilen değer kadar veriyi gösterir
seri.head(3)


seri.tail(3)


#serilerde de indexing ve slicing işlemlerini yapabiliyoruz
seri[0]


seri[2]


seri[3]

seri[0:2]


seri[1:4]


#indexleri değiştirilebilir,isimlendirme yapabiliriz
seri2 = pd.Series([15,45,63,85,41],index=[1,8,5,3,6])


seri2[1]

seri2[5]


seri3 = pd.Series([15,45,63,85,41],index=["a","b","c","d","e"])


seri3.index


seri3["b"]

seri3["d"]


seri3["a":"d"]


#sözlükler üzerinden seri oluşturalım
sozluk = {"Ayşe":42,
          "Elif":27,
          "Fatma":36}
sozluk



yeni_sozluk = pd.Series(sozluk)
yeni_sozluk

yeni_sozluk["Ayşe"]


#######################
import numpy as np
dizi = np.random.randint(50,size=6)

seri2 = pd.Series(dizi)
seri2


seri2.index = ["a","b","c","d","e",f]
seri2


seri2[["b","d"]]


seri2[["b","d"]]=55


#Dataframe

pd.DataFrame(seri2)

pd.DataFrame(seri2,columns=["Sayılar"])


yeni_dizi =np.random.randint(25,size=12).reshape(4,3)


df = pd.DataFrame(yeni_dizi,columns=["col1","col2","col3"])
df


df.columns


df.index


df.columns=["1.Sütun","2.Sütun","3.Sütun"]
df


#satır ve sütun bilgisi verir
df.axes

df.ndim


df.shape


df.values


#Bir sözlükten DataFrame oluşturalım
a = np.random.randint(10,size=5)
b = np.random.randint(10,size=5)
c = np.random.randint(10,size=5)
print(a)
print(b)
print(c)


sozluk2 = {"Col1":a,"Col2":b,"Col3":c}
sozluk2


data = pd.DataFrame(sozluk2)
data


data[0:3]

data[1:-1]

data[::2]


data[1:4][["Col1","Col3"]]

data[0:3]["Col2"]

data[0:3][["Col2"]]

data[["Col1","Col3"]]

data[["Col2"]]


#Silme işlemi için drop kullanılır
data

data.drop(1,axis=0)

data


#İşlemin kalıcı olmasıı için inplace True yapılmalı
data.drop(1,axis=0,inplace=True)



new_data = data.drop("Col2",axis=1)
new_data

data


#Yeni bir sütun eklemek
data["Col4"] = data["Col1"]/data["Col2"]
data

seri2


data2=pd.DataFrame(seri2)
data

# Değişken Seçimi:loc & iloc
#loc:Etikete  dayalı seçme işlemi gerçekleştirir. Seçmek istediğimiz satır ve sütunun adını belirtmek gerekir.
# Seçimlerde verilen aralığın son elemanını içerir.
#[satır_adı,sütun_adı]
#iloc: İndexe dayalı seçme işlemidir.Seçmek istenilen satır ve sütunun indexi belirtilir.Indexe dayalı
# bir yöntem olduğundan belirtilen aralığın son öğesini içermez.
#[satır_indexi,sütun_indexi]

numbers = np.random.randint(40,size=(10,3))
numbers

df = pd.DataFrame(numbers,columns=["Col1","Col2","Col3"])
df

df.loc[0,"Col3"]

df.iloc[0,2]

df.iloc[6,1]

df.loc[2:8,"Col2":"Col3"]

df.iloc[2:9,1:3]

df.loc[0:5]


df.loc[2:7]


df.loc[2:7,"Col2"]


################
df

df["Col1"]>20


df[df["Col1"]>20]


df[df["Col1"]>20][["Col1"]]

df[df["Col3"]<30]

df[df["Col3"]<30][["Col3"]]

df[df["Col3"]<30][["Col2","Col3"]]

df[(df["Col2"]>20)&(df["Col3"]<30)]

#join ile birleştirme işi yapılır
df


df2 = df+50
df2


pd.concat([df,df2])

pd.concat([df,df2],ignore_index=True)


df2.columns=["Col1","Col2","Col4"]
df2


pd.concat([df,df2])


#ikisinde de ortak olan sütunları birleştirir
pd.concat([df,df2],join="inner")

pd.concat([df,df2],axis=1)


################
import pandas as pd

data=pd.DataFrame({"Öğrenciler":["Ayşe","Mehmet","Fatma","Fatma","Mehmet","Ayşe","Ayşe","Fatma","Mehmet"],
"Dersler":["Matematik","Türkçe","Türkçe","Fen Bilgisi","Matematik","Fen Bilgisi","Türkçe","Matematik","Fen Bilgisi"],"Puan":[80,75,92,78,64,84,73,94,90]})
data


data[["Dersler"]][data["Öğrenciler"]=="Ayşe"]

data2 = pd.DataFrame({"Öğretmenler":["Selin","Furkan","Emine"],
                      "Dersler":["Matematik","Türkçe","Fen Bilgisi"]})


data2


pd.merge(data,data2)

new_data = pd.merge(data,data2,on="Dersler")
new_data

data["Öğrenciler"]

data[["Öğrenciler"]]

#Ayşenin ders ve puanına bakalım
data[data["Öğrenciler"]=="Ayşe"]

data[data["Öğrenciler"]=="Mehmet"]

data[data["Öğrenciler"]=="Mehmet"][["Dersler","Puan"]]


data[data["Dersler"]=="Matematik"]

data[data["Dersler"]=="Fen Bilgisi"]

data[data["Dersler"]=="Fen Bilgisi"][["Öğrenciler","Puan"]]

data[data["Puan"]>80]

data[(data["Dersler"] =="Matematik") & (data["Puan"]>80)]

data[(data["Dersler"] == "Türkçe") & (data["Puan"]<85)]












































































