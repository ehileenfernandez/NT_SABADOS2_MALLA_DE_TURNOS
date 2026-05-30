# ─── utils/apiService.py ──────────────────────────────────────
from utils.apiConnection import getApi

# Semana analizada
WEEK1_MONDAY = '2026-05-18'
WEEK1_SUNDAY = '2026-05-24'

# Semana anterior
WEEK0_MONDAY = '2026-05-11'
WEEK0_SUNDAY = '2026-05-17'

def get_users():
    return getApi('users')

def get_campaigns():
    return getApi('campaigns')

def get_roles():
    return getApi('roles')

def get_approvals():
    return getApi('approvals')

def get_shifts(users_ids, monday_date=WEEK1_MONDAY, sunday_date=WEEK1_SUNDAY):
    return getApi('shift_schedules/historical_shifts_schedules', {
        "usersIds": users_ids,
        "mondayDate": monday_date,
        "sundayDate": sunday_date
    })

def get_shift_changes(campaign_id, monday_date=WEEK1_MONDAY, sunday_date=WEEK1_SUNDAY):
    return getApi('shift_changes/get_shift_changes', {
        "campaignId": campaign_id,
        "mondayDate": monday_date,
        "sundayDate": sunday_date
    })
