# ─── notebook/dataAnalysis.py ────────────────────────────────
import os
import pandas as pd
from utils.apiService import get_users, get_campaigns, get_roles, get_approvals, get_shifts, get_shift_changes, WEEK0_MONDAY, WEEK0_SUNDAY, WEEK1_MONDAY, WEEK1_SUNDAY

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(OUTPUT_PATH, exist_ok=True)

def load_data(monday=WEEK1_MONDAY, sunday=WEEK1_SUNDAY, monday_prev=WEEK0_MONDAY, sunday_prev=WEEK0_SUNDAY):
    api_users     = get_users()
    api_campaigns = get_campaigns()
    api_roles     = get_roles()
    api_approvals = get_approvals()
    users_ids     = api_users['userId'].tolist()
    api_shifts      = get_shifts(users_ids, monday, sunday)
    api_shifts_prev = get_shifts(users_ids, monday_prev, sunday_prev)
    api_changes     = get_shift_changes(campaign_id=1, monday_date=monday, sunday_date=sunday)
    return api_users, api_campaigns, api_roles, api_approvals, api_shifts, api_shifts_prev, api_changes

def merge_data(api_users, api_campaigns, api_roles, api_approvals, api_shifts, api_changes):

    # Tabla auxiliar de nombres para team leaders
    team_leaders = api_users[['userId', 'userFullName']].rename(
        columns={'userId': 'teamLeaderId', 'userFullName': 'teamLeaderName'}
    )

    # Usuarios con roleName y teamLeaderName
    df_users = api_users.merge(
        api_roles[['roleId', 'roleName']], on='roleId', how='left'
    ).merge(
        team_leaders, on='teamLeaderId', how='left'
    )

    # Turnos con nombre de agente, campaña y team leader
    df_shifts = pd.DataFrame()
    if len(api_shifts) > 0:
        df_shifts = api_shifts.merge(
            api_users[['userId', 'userFullName']], on='userId', how='left'
        ).merge(
            api_campaigns[['campaignId', 'campaignName']], on='campaignId', how='left'
        ).merge(
            team_leaders, on='teamLeaderId', how='left'
        )

    # Cambios con nombre agente, campaña, estado aprobación y nombre aprobador
    df_changes = pd.DataFrame()
    if len(api_changes) > 0 and 'userId' in api_changes.columns:
        approver_names = api_users[['userId', 'userFullName']].rename(
            columns={'userId': 'approverId', 'userFullName': 'approverName'}
        )
        df_changes = api_changes.merge(
            api_users[['userId', 'userFullName']], on='userId', how='left'
        ).merge(
            api_campaigns[['campaignId', 'campaignName']], on='campaignId', how='left'
        ).merge(
            api_approvals[['approveId', 'approveName']], on='approveId', how='left'
        ).merge(
            approver_names, on='approverId', how='left'
        )

    return df_users, df_shifts, df_changes

def apply_filters(df_users, api_campaigns, df_shifts, df_changes):
    # Filtro 1: Usuarios activos
    active_users = df_users.query('status == True')
    print(f"[Filtro 1] Usuarios activos: {len(active_users)}")

    # Filtro 2: Usuarios inactivos
    inactive_users = df_users.query('status == False')
    print(f"[Filtro 2] Usuarios inactivos: {len(inactive_users)}")

    # Filtro 3: Campañas activas
    active_campaigns = api_campaigns.query('status == True')
    print(f"[Filtro 3] Campañas activas: {len(active_campaigns)}")

    # Filtro 4: Turnos normales vs novedades
    novelty_shifts = pd.DataFrame()
    normal_shifts  = pd.DataFrame()
    if len(df_shifts) > 0 and 'startShift' in df_shifts.columns:
        normal_shifts  = df_shifts[df_shifts['startShift'].str.match(r'\d+:\d+\s*(AM|PM)', na=False)]
        novelty_shifts = df_shifts[~df_shifts['startShift'].str.match(r'\d+:\d+\s*(AM|PM)', na=False)]
        print(f"[Filtro 4] Turnos normales: {len(normal_shifts)} | Con novedad: {len(novelty_shifts)}")

    # Filtro 5: Cambios pendientes de aprobación
    pending_changes = pd.DataFrame()
    if len(df_changes) > 0:
        pending_changes = df_changes[df_changes['approveName'] == 'Revisión']
        print(f"[Filtro 5] Cambios pendientes: {len(pending_changes)}")

    return active_users, inactive_users, active_campaigns, normal_shifts, novelty_shifts, pending_changes

def group_data(df_users, api_campaigns, df_shifts, df_changes):
    users_by_role       = df_users.groupby('roleName').size().reset_index(name='count')
    campaigns_by_status = api_campaigns.groupby('status').size().reset_index(name='count')
    campaigns_by_status['label'] = campaigns_by_status['status'].map({True: 'Activa', False: 'Inactiva'})

    shifts_by_user     = pd.DataFrame()
    shifts_by_campaign = pd.DataFrame()
    if len(df_shifts) > 0:
        shifts_by_user     = df_shifts.groupby('userFullName').size().reset_index(name='shifts_count')
        shifts_by_campaign = df_shifts.groupby('campaignName').size().reset_index(name='shifts_count')

    changes_by_status = pd.DataFrame()
    if len(df_changes) > 0:
        changes_by_status = df_changes.groupby('approveName').size().reset_index(name='count')

    return users_by_role, campaigns_by_status, shifts_by_user, shifts_by_campaign, changes_by_status

def export_data(df_users, api_campaigns, users_by_role, campaigns_by_status, df_shifts, df_changes):
    df_users.to_json(os.path.join(OUTPUT_PATH, 'usuarios_con_roles.json'), orient='records', indent=2, force_ascii=False)
    api_campaigns.to_json(os.path.join(OUTPUT_PATH, 'campanas.json'), orient='records', indent=2, force_ascii=False)
    users_by_role.to_json(os.path.join(OUTPUT_PATH, 'usuarios_por_rol.json'), orient='records', indent=2, force_ascii=False)
    campaigns_by_status.to_json(os.path.join(OUTPUT_PATH, 'resumen_campanas.json'), orient='records', indent=2, force_ascii=False)
    if len(df_shifts) > 0:
        df_shifts.to_json(os.path.join(OUTPUT_PATH, 'turnos_semana.json'), orient='records', indent=2, force_ascii=False)
    if len(df_changes) > 0:
        df_changes.to_json(os.path.join(OUTPUT_PATH, 'cambios_turno.json'), orient='records', indent=2, force_ascii=False)
    print("✓ Datos exportados en /output")
