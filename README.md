## Slikdup
Program se lahko uporabi za iskanje duplikatov slik.

### Zagon

pip install -r requirements.txt
python slikodup.py mapa_s_slikami

### Delovanje
Slika se pretvori v sivo in pomanjša na 32x32. Nato z DCT gledamo spremembe razlik svetlosti (ker bi 2 sliki lahko bili enaki, ampak ena bi bila svetlejša kot druga, in bi kazalo narobe). Vzammemo levi zgornji blok, 8x8 in to preverjamo z drugimi slikami