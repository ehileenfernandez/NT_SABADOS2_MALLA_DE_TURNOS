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
        listsRoles.append(rol)
    return listsRoles
roles=generate_roles(3)
print(roles)
    

