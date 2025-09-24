#   ÖDEV 1

sozluk = {"Kategori":["Giyim","Giyim", "Ayakkabı","Aksesuar","Ayakkabı","Giyim","Aksesuar","Aksesuar","Ayakkabı","Giyim"],
          "Ürün":["Kazak","T-shirt","Sandalet","Küpe","Spor Ayakkabı","Pantolon","Kolye","Yüzük","Çizme","Ceket"],
          "Fiyat": [300,180,450,50,700,400,150,80,850,900]}


#Yukarıdaki sözlüğü bir DataFrame haline getirin
import pandas as pd
df = pd.DataFrame(sozluk)
print(df)

# Aşağıdaki işlemleri dataframe üzerinde uygulayalım.
# 2.indexde bulunan kategoriyi bulalım (Sadece kategori bilgisi)
df.loc[2,"Kategori"]
# 2.indexde bulunan ürünü bulalım (Sadece ürün bilgisi)
df.loc[2,"Ürün"]
# 4.indexden 9.indexe kadar olan verileri bulalım (Kategori,ürün,fiyat bilgisi beraber)
df.loc[4:9]
# 1.indexden 6.indexe kadar olan ürünleri bulalım (Sadece ürün bilgisi)
df.loc[1:6,"Ürün"]


#3. Aşağıdaki işlemleri dataframe üzerinde uygulayalım.

#Giyim kategorisinde bulunan ürünleri gösterin
df.loc[df["Kategori"] == "Giyim", "Ürün"]

#Ayakkabı kategorisinde bulunan ürünleri gösterin
df.loc[df["Kategori"] == "Ayakkabı", "Ürün"]

#Aksesuar kategorisinde bulunan ürünleri gösterin
df.loc[df["Kategori"] == "Aksesuar","Ürün"]

#Aşağıdaki işlemleri dataframe üzerinde uygulayalım.

#Giyim kategorisinde fiyatı 300'den fazla olan ürünleri gösterin
df.loc[(df["Kategori"] == "Giyim") & (df["Fiyat"] > 300)]
#Ayakkabı kategorisinde fiyatı 600'den az olan ürünleri gösterin
df.loc[(df["Kategori"] == "Ayakkabı") &(df["Fiyat"]< 600)]
#Aksesuar kategorisinde fiyatı 100'den fazla olan aksesuarı gösterin
df.loc[(df["Kategori"] == "Aksesuar") & (df["Fiyat"] > 100)]




