class Hospital:
    def __init__(self):
        self.hospitalname=input("Enter Hospital name:")
        self.hospital_loc=input("Enter Hospital Loc:")
        self.hospital_phn=int(input("Enter hospital mobile number"))
    def show_hospital(self):
        print("Hospital name:",self.hospitalname)
        print("Hospital location:", self.hospital_loc)
        print("Hospital phone:", self.hospital_phn)
class Department:
    def __init__(self):
        self.dept_name=input("Enter depart name")
        self.doctor_name=input("Enter Doctor name")
    def show_department(self):
        print("Department name:", self.dept_name)
        print("Doctor name:", self.doctor_name)
class Patient(Hospital,Department):

    def __init__(self):
        Hospital.__init__(self)
        Department.__init__(self)

        self.patientname=input("Enter Patient name:")
        self.age=int(input("Enter Patient age:"))
        self.gender=input("Patient gender:")
        self.place=input("Patient place:")
        self.admdate=input("Patient admision date:")
        self.bedno=int(input("Patient Bed no:"))
        self.dischargedate=""

    def full_summary(self):
        Hospital.show_hospital(self)
        Department.show_department(self)
        print("Patient Name:", self.patientname)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Place:", self.place)
        print("Admission Date:", self.admdate)
        print("Bed Number:", self.bedno)
        if(self.dischargedate==""):
            print("Not yet discharged")
        else:
            print("Discharge Date:", self.dischargedate)
    def set_discharge(self):
        self.dischargedate=input("ENter discharge date")
p=Patient()
p.full_summary()
p.set_discharge()
p.full_summary()