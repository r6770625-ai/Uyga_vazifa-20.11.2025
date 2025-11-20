from datetime import date


user_input = input("Sanani kiriting (YYYY-MM-DD): ")
year, month, day = map(int, user_input.split('-'))

sana = date(year, month, day)


hafta_kunlari = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba"]

kun_index = sana.isoweekday() - 1  
print("Haftaning kuni:", hafta_kunlari[kun_index])
