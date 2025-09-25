#1
son1=int(input("Son kiriting: "))

if son1>0:
    print("Bu son musbat son")
elif son1<0:
    print("Bu son manfiy son")
else:
    print("BU son 0")

#2
yosh=int(input("Yoshingizni kirting: "))

if yosh<7:
    print("San hali bog'cha bolasisan")
elif yosh <18:
    print("San hali maktab o'quvchisisan")
elif yosh <30:
    print("San hali yoshsan")
else:
    print("Uje qarib qobsan")

#3
son2=int(input("1-sonni kiriting: "))
son3=int(input("2-sonni kiriting: "))

if son2>son3:
    print("1-son katta")
elif son2<son3:
    print("2-son katta")
else:
    print("Ikkala son teng")

#4
baho=int(input("Bahoyingizni kiriting: "))

if baho==10:
    print("A'lo")
elif baho==9:
    print("Zo'r")
elif baho==8:
    print("Yaxshi")
else:
    print("Yaxshiroq oqishga harakat qiling")

#5
login1=22062012
parol1=15122012

login=int(input("Loginingizni kiriting: "))
parol=int(input("Parolingizni kiriting: "))

if login==login1 and parol==parol1:
    print("Xush kelibsiz")
else:
    print("Login yoki parolingiz xato kiritlgan")