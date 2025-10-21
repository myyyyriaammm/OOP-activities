#Activity1
"""
file = open("amis.txt","a+")
file.write("Karim \n")
file.write("Mohamed\n")
file.write("Safwan\n")
file.close()

with open("amis.txt","r+") as file:
    print(file.readline())
    file.close()
"""
#activity2
"""
liste = ["a","b","c","d","e"]
with open("alpha.txt","a+") as file3:
    for x in liste:
        file3.write(x+"\n")
    file3.close()
with open("alpha.txt","r+") as file4:
    print(file4.readline()) 
    file4.close()       
"""
#activity3
"""
import csv
with open('C:\data.csv','r') as file:
    csv_reader = csv.reader(file)
    for line in csv_reader:
        print(line)

"""
#activity4
file = open("table de multiplication.txt", "w")
for i in range(1,11):
    file.write(f"La table de multiplication de {i}:\n")
    for j in range(1,11):
        file.write(f"{i} * {j} = {i*j}\n")
    file.write("\n")    
