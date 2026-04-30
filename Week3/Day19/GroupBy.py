import pandas as pd
import numpy as np

data1 = {'Name':['Jai', 'Anuj', 'Jai', 'Princi',
                 'Gaurav', 'Anuj', 'Princi', 'Abhi'],
        'Age':[27, 24, 22, 32,
               33, 36, 27, 32],
        'Address':['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj',
                   'Jaunpur', 'Kanpur', 'Allahabad', 'Aligarh'],
        'Qualification':['Msc', 'MA', 'MCA', 'Phd',
                         'B.Tech', 'B.com', 'Msc', 'MA']}
df = pd.DataFrame(data1)
print(df)


df.groupby('Name')
print(df.groupby('Name').groups)

gk = df.groupby('Name') 
gk.first()

df.groupby(['Name', 'Qualification'])
print(df.groupby(['Name', 'Qualification']).groups)

df.groupby('Name')['Age'].sum()

df.groupby(['Name'], sort=False)['Age'].sum()

df.groupby('Name').groups

grp = df.groupby('Name')
for name, group in grp:
    print(name)
    print(group)
    print()
    
grp = df.groupby(['Name', 'Qualification'])
for name, group in grp:
    print(name)
    print(group)
    print()
    
    
grp = df.groupby('Name')
grp.get_group('Jai')

grp = df.groupby(['Name', 'Qualification'])
grp.get_group(('Jai', 'Msc'))


grp1 = df.groupby('Name')
grp1['Age'].aggregate(np.sum)


grp1 = df.groupby(['Name', 'Qualification'])
grp1['Age'].aggregate(np.sum)

grp = df.groupby('Name')
grp['Age'].agg([np.sum, np.mean, np.std])


import pandas as pd
data2 = {'Name':['Jai', 'Anuj', 'Jai', 'Princi', 
                 'Gaurav', 'Anuj', 'Princi', 'Abhi'], 
        'Age':[27, 24, 22, 32, 
               33, 36, 27, 32], 
        'Address':['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj',
                   'Jaunpur', 'Kanpur', 'Allahabad', 'Aligarh'], 
        'Qualification':['Msc', 'MA', 'MCA', 'Phd',
                         'B.Tech', 'B.com', 'Msc', 'MA'],
        'Score':[23, 34, 35, 45, 47, 50, 52, 53]} 
grp2 = df.groupby('Name')
sc = lambda x: (x - x.mean()) / x.std() 
grp2['Age'].transform(sc)


grp2 = df.groupby('Name')
grp2.filter(lambda x: len(x) >= 2)


df.groupby('Name').agg({'Age': 'sum'})