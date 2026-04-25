from utils.users_simulated import generate_users
from notebook.dataCleaning import data_cleaning
from notebook.dataDescription import data_description

from utils.ErrorestablaRoles import generate_roles
import pandas as pd

#tabla de users
simulated_users = generate_users(5000)
simulated_df = pd.DataFrame(simulated_users)

#tabla de roles
simulated_roles = generate_roles(100)
simulated_df_rol=pd.DataFrame(simulated_roles)

#Generate JSON

simulated_df.to_json('users_simulated.json',orient='records',indent=4)

simulated_df_rol.to_json('roles_simulated.json', orient='records',indent=4)

#Generate CSV

simulated_df.to_csv('users_simulated.csv')
simulated_df_rol.to_csv("roles_simulated.csv")

print(simulated_df)
print(simulated_df_rol)




print(simulated_df)

processed_df = data_cleaning(simulated_df)
print(processed_df)

#Data Description

data_description(processed_df,'Usuarios Simulados')
