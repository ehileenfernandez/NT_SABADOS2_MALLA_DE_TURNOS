import random
from faker import Faker

def generate_users(numberOfUsers):
    fake = Faker('es_MX')
    
    users = []

    for i in range(numberOfUsers):

        user = {
            'user_id':i,
            'role_id':random.randint(0,100),
            'campaign_id':random.randint(0,100),
            'user_full_name':fake.name(),
            'id_type_id':random.randint(0,10),
            'number_id':fake.unique.random_int(min=100000, max=999999),
            'status': random.choice([True, False])
        }

        errorProbability = random.random()

        if(errorProbability<0.15):
            user['user_id']=None
        elif(errorProbability<0.30):
            user['role_id']=None
        elif(errorProbability<0.45):
            user['campaign_id']= ' '
        elif(errorProbability<0.60):
            user['user_full_name'] = None
        elif(errorProbability<0.75):
            user['id_type_id'] = 'Cedula'
        elif(errorProbability<0.90):
            user['number_id'] = None
        elif(errorProbability<0.98):
            user['status'] = random.choice([1, 0])

        users.append(user)
    
    return users

# users = generate_users(500)

# print(users)