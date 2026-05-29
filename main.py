from utils.users_simulated import generate_users
from notebook.dataCleaning import data_cleaning
from notebook.dataDescription import data_description

from utils.ErrorestablaRoles import generate_roles
import pandas as pd
from utils.apiConnection import getApi
import matplotlib.pyplot as plt
import seaborn as sns

api_campaigns = getApi('campaigns')
print(api_campaigns)
api_users = getApi('users')
print(api_users)


fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Barras campañas
sns.countplot(data=api_campaigns, x='status', hue='status',
              palette={True: '#10b981', False: '#ef4444'}, legend=False, ax=axes[0][0])
axes[0][0].set_title('Campañas activas vs inactivas')
axes[0][0].set_xticks([0, 1])
axes[0][0].set_xticklabels(['Inactivas', 'Activas'])
axes[0][0].set_xlabel('')
axes[0][0].set_ylabel('Cantidad')

# Torta campañas
campaign_counts = api_campaigns['status'].value_counts()
axes[0][1].pie(campaign_counts, labels=['Activas', 'Inactivas'], 
               colors=['#10b981', '#ef4444'], autopct='%1.1f%%')
axes[0][1].set_title('Campañas')

# Barras usuarios
sns.countplot(data=api_users, x='status', hue='status',
              palette={True: '#10b981', False: '#ef4444'}, legend=False, ax=axes[1][0])
axes[1][0].set_title('Usuarios activos vs inactivos')
axes[1][0].set_xticks([0, 1])
axes[1][0].set_xticklabels(['Inactivos', 'Activos'])
axes[1][0].set_xlabel('')
axes[1][0].set_ylabel('Cantidad')

# Torta usuarios
user_counts = api_users['status'].value_counts()
axes[1][1].pie(user_counts, labels=['Activos', 'Inactivos'],
               colors=['#10b981', '#ef4444'], autopct='%1.1f%%')
axes[1][1].set_title('Usuarios')

plt.tight_layout()
plt.show()

exit()
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

sns.countplot(data=api_campaigns, x='status', hue='status', 
              palette={True: '#10b981', False: '#ef4444'}, legend=False, ax=axes[0])
axes[0].set_title('Campañas activas vs inactivas')
axes[0].set_xticks([0, 1])
axes[0].set_xticklabels(['Inactivas', 'Activas'])
axes[0].set_xlabel('')
axes[0].set_ylabel('Cantidad')

sns.countplot(data=api_users, x='status', hue='status',
              palette={True: '#10b981', False: '#ef4444'}, legend=False, ax=axes[1])
axes[1].set_title('Usuarios activos vs inactivos')
axes[1].set_xticks([0, 1])
axes[1].set_xticklabels(['Inactivos', 'Activos'])
axes[1].set_xlabel('')
axes[1].set_ylabel('Cantidad')

plt.tight_layout()
plt.show()
exit()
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
