sonlar=[5,2,8,1,3]
for i in range(len(sonlar)):
    for j in range(len(sonlar)-1-i):
        if sonlar[j]>sonlar[j+1]:
            vaqt=sonlar[j]
            sonlar[j]=sonlar[j+1]
            sonlar[j+1]=vaqt
print("Saralangan ro'yxat:",sonlar)