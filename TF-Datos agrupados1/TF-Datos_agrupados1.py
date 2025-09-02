
from tabulate import tabulate

with open ("DatosEJ1.txt","r") as file:
    data = [line.strip() for line in file]

def add (x,y) : return x+y
def pct(x,y) : return (x*100)/y

table = [["Respuesta","Jovenes que contestaron","% que representan"],
         ["SI",data.count("SI"),f"{pct(data.count('SI'),len(data)):.1f}%"],
         ["NO",data.count("NO"),f"{pct(data.count('NO'),len(data)):.1f}%"],
         ["Totales",len(data),f"{add(pct(data.count('SI'),len(data)),pct(data.count('NO'),len(data))):.1f}%"]]

print(tabulate(table, headers="firstrow", tablefmt="grid"))