class Patient:
    def __init__(self, patient_id, name, age, illness):
        self.__patient_id = patient_id
        self.__name = name
        self.__age = age
        self.__illness = illness

    def get_info(self):
        return f"ID: {self.__patient_id}, Name: {self.__name}, Age: {self.__age}, Illness: {self.__illness}"

    def save_to_file(self, filename="patients.txt"):
        with open(filename, "a") as f:
            f.write(self.get_info() + "\n")

class Inpatient(Patient):   
    def __init__(self, patient_id, name, age, illness, room_number):
        super().__init__(patient_id, name, age, illness)
        self.room_number = room_number

    def get_info(self):   
        return super().get_info() + f", Room: {self.room_number}"

class Outpatient(Patient):   
    def __init__(self, patient_id, name, age, illness, appointment_date):
        super().__init__(patient_id, name, age, illness)
        self.appointment_date = appointment_date

    def get_info(self):   
        return super().get_info() + f", Appointment: {self.appointment_date}"

p1 = Inpatient(101, "Juan Dela Cruz", 45, "Pneumonia", "Room 12")
p2 = Outpatient(102, "Maria Santos", 30, "Checkup", "2026-05-27")

print(p1.get_info())
print(p2.get_info())

p1.save_to_file()
p2.save_to_file()
