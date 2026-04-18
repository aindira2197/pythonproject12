from statistics import median, mode, mean
import random

def saralash(list_):
    list_.sort()
    return list_

def hisobla(list_):
    o_rtacha = mean(list_)
    mediana = median(list_)
    modasi = mode(list_)
    return o_rtacha, mediana, modasi

def asosiy():
    sonlar = [random.randint(1, 100) for _ in range(20)]
    print("Dastur ishga tushdi. Sonlar ro'yxati:")
    print(sonlar)
    saralangan_sonlar = saralash(sonlar)
    print("Saralangan sonlar ro'yxati:")
    print(saralangan_sonlar)
    o_rtacha, mediana, modasi = hisobla(saralangan_sonlar)
    print("O'rtacha qiymat: ", o_rtacha)
    print("Mediana: ", mediana)
    try:
        print("Moda: ", modasi)
    except StatisticsError:
        print("Moda mavjud emas.")

    def qayta_ishlash():
        javob = input("Dasturni qayta ishlatishni xohlaysizmi? (ha/yo'q): ")
        if javob.lower() == "ha":
            asosiy()
        elif javob.lower() == "yo'q":
            print("Dastur to'xtadi.")
        else:
            print("Noto'g'ri javob. Iltimos, ha yoki yo'q deb javob bering.")
            qayta_ishlash()

    qayta_ishlash()

class StatisticsError(Exception):
    pass

asosiy()