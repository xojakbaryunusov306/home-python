sonlar=[1,2,2,3,1]
yangi=[]
for son in sonlar:
    if son not in yangi:
        yangi.append(son)
print("Yangi ro'yxat:",yangi)