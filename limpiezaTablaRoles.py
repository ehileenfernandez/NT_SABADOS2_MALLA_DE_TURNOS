import pandas as pd
from utils.ErrorestablaRoles import generate_roles

def clean_roles_simulations(numberRoles):

    simulations_with_errors = generate_roles(numberRoles)
    dataframe_clean = pd.DataFrame(simulations_with_errors).copy()

    # ── Limpiar columnas string ──────────────────────────
    text_columns = ["role_name"]

    for column in text_columns:
        dataframe_clean[column] = (
            dataframe_clean[column]
            .astype("string")
            .str.strip()
            .str.lower()
        )

    # ── Limpiar columna numérica ─────────────────────────
    dataframe_clean["role_id"] = pd.to_numeric(
        dataframe_clean["role_id"], errors="coerce"
    )

    # Eliminar filas con id inválido (None, -1, 0)
    dataframe_clean = dataframe_clean[dataframe_clean["role_id"] > 0]

    # ── Limpiar columnas booleanas ───────────────────────
    boolean_columns = ["add_shift", "add_late_shift", "add_changes", "add_full_changes", "status"]

    for column in boolean_columns:
        dataframe_clean[column] = (
            dataframe_clean[column]
            .astype(str)
            .str.strip()
            .str.lower()
            .map({
                "true":  True,
                "false": False,
                "t":     True,
                "f":     False,
                "si":    True,
                "no":    False,
                "1":     True,
                "0":     False,
                "none":  pd.NA,
                "nan":   pd.NA,
            })
            .astype("boolean")
        )

    # Eliminar filas donde algún booleano quedó como NA
    dataframe_clean = dataframe_clean.dropna(subset=boolean_columns)

    # ── Resetear índice después de eliminar filas ────────
    dataframe_clean = dataframe_clean.reset_index(drop=True)

    return dataframe_clean


# ── Ejecución ────────────────────────────────────────────
df = clean_roles_simulations(100)
print(df)
print(df.dtypes)



    


    

        
      



    