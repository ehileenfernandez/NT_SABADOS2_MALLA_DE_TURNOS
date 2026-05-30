# ─── main.py ─────────────────────────────────────────────────
from notebook.dataAnalysis import load_data, merge_data, apply_filters, group_data, export_data
from notebook.dataVisualization import generate_all_charts

def run(monday, sunday, monday_prev, sunday_prev):
    # 1. Cargar datos del backend
    api_users, api_campaigns, api_roles, api_approvals, api_shifts, api_shifts_prev, api_changes = load_data(monday, sunday, monday_prev, sunday_prev)

    # 2. Cruzar tablas
    df_users, df_shifts, df_changes = merge_data(api_users, api_campaigns, api_roles, api_approvals, api_shifts, api_changes)
    _, df_shifts_prev, _ = merge_data(api_users, api_campaigns, api_roles, api_approvals, api_shifts_prev, api_changes)

    # 3. Aplicar filtros
    apply_filters(df_users, api_campaigns, df_shifts, df_changes)

    # 4. Agrupar
    users_by_role, campaigns_by_status, shifts_by_user, shifts_by_campaign, changes_by_status = group_data(df_users, api_campaigns, df_shifts, df_changes)

    # 5. Generar gráficas
    paths = generate_all_charts(
        df_users, 
        campaigns_by_status, 
        shifts_by_campaign, 
        changes_by_status, 
        df_shifts, 
        monday, 
        sunday, 
        monday_prev, 
        sunday_prev, 
        df_shifts_prev, 
        df_changes
    )
    
    # 6. Exportar datos
    export_data(df_users, api_campaigns, users_by_role, campaigns_by_status, df_shifts, df_changes)
    
    return paths
if __name__ == '__main__':
    # ── Fechas a analizar ─────────────────────────────────────
    MONDAY      = '2026-05-18'  # lunes semana analizada
    SUNDAY      = '2026-05-24'  # domingo semana analizada
    MONDAY_PREV = '2026-05-11'  # lunes semana anterior
    SUNDAY_PREV = '2026-05-17'  # domingo semana anterior

    run(MONDAY, SUNDAY, MONDAY_PREV, SUNDAY_PREV)
