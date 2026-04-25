from utils.users_simulated import generate_users
from notebook.dataCleaning import data_cleaning
from notebook.dataDescription import data_description

import pandas as pd

simulated_users = generate_users(5000)
simulated_df = pd.DataFrame(simulated_users)

#Generate JSON

simulated_df.to_json('users_simulated.json',orient='records',indent=4)

#Generate CSV

simulated_df.to_csv('users_simulated.csv')

print(simulated_df)

processed_df = data_cleaning(simulated_df)
print(processed_df)

#Data Description

data_description(processed_df,'Usuarios Simulados')
