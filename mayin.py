def salomlashish(ism):
    def xabar():
        print(f"Salom, {ism}! Xush kelibsiz.")
    xabar()

salomlashish("Jasur")

#2
a,b,c=int(input("a=")),int(input("b=")),int(input("c="))

peremetr=lambda a,b,c: (a+b+c)/2
p=peremetr(a,b,c)
s=lambda a,b,c,p: (p*(p-a)*(p-b)*(p-c))**0.5
print(s(a,b,c,p))
#3
sonlar = [12, -5, 0, 8, -3, 7, -1]

musbat_sonlar = list(filter(lambda x: x >= 0, sonlar))

print(musbat_sonlar)
#4
sozlar = ['assalomu alekum', 'azizbek', 'qalaysz',]

katta_sozlar = list(map(lambda x: x.upper(), sozlar))

print(katta_sozlar)
#5
a =["salom", "dunyo", "mallades", "ex"]
s = sorted(a, key=lambda x:len(x))
print(s)



