import random
from faker import Faker

def generate_users(numberOfUsers):
    fake = Faker("es_MX")
    
    users = []

    for i in range(numberOfUsers):

        user = {
            "user_id":i,
            "role_id":random.randint(0,100),
            "campaign_id":random.randint(0,100),
            "user_full_name":fake.name(),
            "id_type_id":random.randint(0,10),
            "number_id":fake.unique.random_int(min=100000, max=999999),
            "status": random.choice([True, False])
        }

        users.append(user)
    
    return users

users = generate_users(500)

print(users)