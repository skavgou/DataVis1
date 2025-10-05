import csv
import matplotlib.pyplot as plt
import numpy as np

army = []
city = []


with open('minard-data.csv', mode ='r')as file:
    csvFile = csv.reader(file)
    for lines in csvFile:
        if lines[8] != 'LONP':
            army.append(lines[8:13])
            print(lines[8:13])

lats = []
lons = []

for i in army:
    if i[4] == '1' and i[3] == 'A':
        lons.append(i[0])
        lats.append(i[1])

latPoints = np.array(lats)
lonPoints = np.array(lons)

plt.plot(lonPoints,latPoints)
plt.show()
