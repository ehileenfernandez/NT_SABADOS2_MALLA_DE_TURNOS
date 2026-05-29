import random
from faker import Faker

def generate_roles(numberRoles):
    listsRoles=[]
    fake= Faker("es_MX")

    for i in range (numberRoles):
        rol={
            "role_id":i,
            "role_name":fake.job(),
            "add_shift":random.choice([True, False]),
            "add_late_shift":random.choice([True, False]),
            "add_changes":random.choice([True, False]),
            "add_full_changes":random.choice([True, False]),
            "status":random.choice([True, False]),

        }

        errorProbability=random.random()
        if errorProbability <0.1:
            rol["id"]=random.choice([None, -1, 0])
            rol["role_name"]=rol["role_name"].swapcase()
            
        elif errorProbability <0.2:
            rol["add_shift"]=random.choice(["t", "f", "si", "no", 0, None])
            rol["add_late_shift"]=random.choice(["t", "f", "si", "no", 0, None])

        elif errorProbability <0.3:
           rol["add_changes"]=random.choice(["t", "f", "si", "no", 0, None])

        elif errorProbability <0.6:
            rol["add_full_changes"]=random.choice(["t", "f", "si", "no", 0, None])

        elif errorProbability <0.9:
            rol["status"]=random.choice(["t", "f", "si", "no", 0, None])

        listsRoles.append(rol)
    return listsRoles

roles=generate_roles(10)
print(roles)