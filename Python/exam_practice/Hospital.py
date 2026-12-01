import datetime
import bill
import threading
import time

class Patient:
    @classmethod
    def hospName(cls):
        print("\nCity Care Hospital")
    def __init__(self,id,name):
        self.id=id
        self.name=name
        self.__billamt=0
        self.admitDate=datetime.date.today()

    def getAmt(self):
        return self.__billamt
    
    def setAmt(self,a):
        if a<=0:
            raise ValueError("Invalid Amount")
        else:
            self.__billamt=a

    def display(Self):
        print("\nPatient Info")
        print("Patient ID :",Self.id)
        print("Patient Name :",Self.name)
        print("Patient Bill Amount :",Self.__billamt)

    def applyInsurance(Self):
        i=Self.__billamt*0.8
        print("Payable amount :",i)

class Hospital:
    def __init__(Self):
        Self.patients=[]
    def addPatient(Self,pt):
        Self.patients.append(pt)
    def showPatient(Self):
        for pts in Self.patients:
            pts.display()

class Emergency(Patient):
    def applyInsurance(Self):
        payable=Self.getAmt()*0.5
        print("Emergency Amount:",payable)

def generate(hosp):
    print("\nGenerating Report.....")
    time.sleep(2)
    p.display()
    p.applyInsurance()
    print("Emergency Patient")
    e1.display()
    e1.applyInsurance()
    print("GST :",bill.calgst(p.getAmt()))
    h.addPatient(p2)
    h.addPatient(p3)
    h.showPatient()
    print("\nReport Generation Complted!")

id=int(input("Enter Patient Id :"))
name=input("Enter Patient Name :")
amt=float(input("Enter Bill Amount :"))

p=Patient(id,name)
p2=Patient(892,"xyz")
p3=Patient(345,"pqr")
h=Hospital()
e1=Emergency(45,"ghi")
p.hospName()
try:
    p2.setAmt(6500)
    p3.setAmt(1000)
    e1.setAmt(5000)
    p.setAmt(amt)
except ValueError as e:
    print(e)

t=threading.Thread(target=generate, args=(h,))
t.start()
t.join()
