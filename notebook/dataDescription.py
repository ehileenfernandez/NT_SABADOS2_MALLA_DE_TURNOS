# Descripcion del dataset

import pandas as pd

def data_description(processed_dataframe,df_name):
    print('---- DESCRIPCION DEL DATASET ----')
    print(f'Numero de filas del dataset {df_name} : {processed_dataframe.shape[0]}')
    print(f'Numero de columnas del dataset {df_name} : {processed_dataframe.shape[1]}')
    print(f'Tipo de datos de cada atributo: \n{processed_dataframe.dtypes}')
    
    #Estadisticas, solamente para datos numericos
    print('--- ESTADISTICAS ----')
    print(processed_dataframe.select_dtypes(include='number').describe())
    print(processed_dataframe.describe(include='string'))

    #Informacion de conteos valiosos
    print('---- CONTEOS ----')
    print(f'Conteo por usuario: \n{processed_dataframe["user_full_name"].value_counts()}')
    print(f'Conteo total datos: \n{processed_dataframe.count()}')
    print(f'Valores Unicos numeros de identificacion: \n{processed_dataframe["number_id"].value_counts()}')
    print(f'Conteo por id de Campañas \n{processed_dataframe["campaign_id"].value_counts()}')
    print(f'Conteo por id de roles \n{processed_dataframe["role_id"].value_counts()}')
    print(f'Conteo por activos e inactivos: \n{processed_dataframe["status"].replace({True: "Activos", False: "Inactivos"}).value_counts().to_string()}')

    return None


