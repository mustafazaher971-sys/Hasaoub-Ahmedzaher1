def isphoneNumer(text):
    # 1. التأكد من الطول
    if len(text) != 12:
        return False 
    
    # 2. أول 3 خانات لازم تكون أرقام
    for i in range(0, 3):
        if not text[i].isdecimal():
            return False
            
    # 3. الخانة الرابعة لازم تكون شرطة
    if text[3] != '-':
        return False

    # 4. الخانات من الـ 5 للـ 7 أرقام
    for i in range(4, 7):
        if not text[i].isdecimal():
            return False
        
    # 5. الخانة الثامنة شرطة
    if text[7] != '-':
        return False
        
    # 6. آخر 4 خانات أرقام
    for i in range(8, 12):
        if not text[i].isdecimal():
            return False
         
    # لو عدى من كل الاختبارات اللي فوق دي.. يبقى النص سليم!
    return True

print('is 415-555-4242 a phone number?')        
print(isphoneNumer('415-555-4242')) # هيطبع True