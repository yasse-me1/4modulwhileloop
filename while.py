# #1
i = 1
while i <= 100:     
    if i == 50:     
        break  
    print(i)
    i += 1
# #2
while True:
    n = int(input("Musbat son kiriting: "))
    if n < 0:
        print("sikl to'xtatildi.")
        break
# #3
for i in range(1,21):
    if i%2==0:
        continue
    print(i)
#4
while True:
    n = int(input("Sonni kiriting: "))
    if n == 0:
        break
    if n % 2 !=0:
        continue
    print(n)
#5
while True:
    n = input("Son kiriting (stop tugatadi): ")
    if n == "stop":
        print("To'xtatildi")
        break
    son = int(n)
print("Kiritilgan son:", son)

    




        
















