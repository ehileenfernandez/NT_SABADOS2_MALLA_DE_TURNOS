import random
from faker import Faker
"""Tabla roles(
    role_id    INT    PRIMARY KEY,
    role_name   VARCHAR (60)   NOT NULL,
    add_shift    BOOLEAN  NOT NULL,
    add_late_shift   BOOLEAN   NOT NULL,
    add_changes   BOOLEAN   NOT NULL,
    add_full_changes BOOLEAN   NOT NULL,
    status       BOOLEAN   DEFAULT 'true')
----------------------------------------------------
    import random
from datetime import datetime,timedelta

def simular_servicios (numServicios):
    listaServicios=["motilada", "desparacitada", "vacunacion","esterilizacion","corte", "uñas"]
    codigoServicios=["SV001", "SV002","SV003","SV004""SV006"]
    servicios=[]
    fechaInicial=datetime(2010,1,1)
    for _ in range (numServicios):
      fechaSimulada=fechaInicial+timedelta(days=random.randint(0,60))
      servicio={
        "id":random.randint(0,5000),
        "nombre":random.choice(listaServicios),
        "codigo":random.choice(codigoServicios),
        "id_cliente":random.randint(0,5000),
        "valor":random.randint(8000,1000000),
        "fecha":fechaSimulada.strftime("%Y/%m/%d")

    }
      servicios.append(servicios)
      return servicios
"""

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
    

