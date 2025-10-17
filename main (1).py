import csv

data = []
dicionario = {}
header = ['Data', 'Title', 'Message', 'Source']
# Conta frequências da segunda coluna
with open('template.csv', newline='') as f:
    reader = csv.reader(f)
    for row in reader:
        if 'y' in row[1]:
            data.append(row)

with open('template2.csv', newline='') as f:
    reader2 = csv.reader(f)
    for row in reader2:
        if 'x' in row[1]:
            data.append(row)

with open('saida.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(data)
