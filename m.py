class Student:
    def __init__(self,eng,urdu,math,islam,tarjuma,ecnoc,com):
        self.eng = eng
        self.urdu = urdu
        self.math = math
        self.islam = islam
        self.tarjuma = tarjuma
        self.ecnoc = ecnoc
        self.com = com
        self.persentage = str((eng+urdu+math+islam+tarjuma+ecnoc+ com) /3)  + "%"


stu1 = Student(59,59,44,49,42,18,54)
print(stu1.persentage)  
        