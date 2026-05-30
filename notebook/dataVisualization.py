# ─── notebook/dataVisualization.py ───────────────────────────
# Gráficas usando las funciones del módulo de visualizaciones
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch
import matplotlib
matplotlib.use('Agg')

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(OUTPUT_PATH, exist_ok=True)

def save_chart(fig, filename):
    path = os.path.join(OUTPUT_PATH, filename)
    fig.savefig(path, bbox_inches='tight', dpi=150)
    plt.close(fig)
    print(f"Guardada: {path}")
    return path 

# ── Gráfica 1: Usuarios activos vs inactivos por rol (barras apiladas) ──
def chart_users_by_role(df_users):
    pivot = df_users.groupby(['roleName', 'status']).size().unstack(fill_value=0)
    pivot.columns = [('Inactivo' if not c else 'Activo') for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(10, 5))
    pivot.plot(kind='bar', ax=ax, color=['#ef4444', '#10b981'], edgecolor='white', stacked=True)
    ax.set_title('Usuarios activos e inactivos por rol', fontsize=14)
    ax.set_xlabel('Rol')
    ax.set_ylabel('Cantidad')
    plt.xticks(rotation=30, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.legend(title='Estado')
    fig.text(0.5, -0.02, "Conclusión: Permite identificar qué roles tienen más usuarios inactivos que requieren atención.",
             ha='center', fontsize=10, color='gray', style='italic', wrap=True)
    plt.tight_layout()
    return save_chart(fig, '1_usuarios_por_rol.png')

# ── Gráfica 2: Campañas activas vs inactivas (torta) ──
def chart_campaigns_status(campaigns_by_status):
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(campaigns_by_status['count'],
           labels=campaigns_by_status['label'],
           colors=['#10b981', '#ef4444'],
           autopct='%1.1f%%', startangle=90,
           wedgeprops={'edgecolor': 'white', 'linewidth': 2})
    ax.set_title('Distribución de campañas por estado', fontsize=14)
    fig.text(0.5, -0.02, "Conclusión: Muestra qué proporción de campañas están operativas vs inactivas.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '2_campanas_estado.png')

# ── Gráfica 3: Turnos cargados por campaña (barras) ──
def chart_shifts_by_campaign(shifts_by_campaign):
    if len(shifts_by_campaign) == 0:
        return
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(shifts_by_campaign['campaignName'], shifts_by_campaign['shifts_count'],
           color='#3b82f6', edgecolor='white')
    ax.set_title('Turnos cargados por campaña esta semana', fontsize=14)
    ax.set_xlabel('Campaña')
    ax.set_ylabel('Cantidad de turnos')
    plt.xticks(rotation=30, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    fig.text(0.5, -0.02, "Conclusión: Identifica qué campañas tienen mayor carga de turnos en la semana.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '3_turnos_por_campana.png')

# ── Gráfica 4: Horas totales trabajadas por agente ──
def chart_shifts_by_user(df_shifts, monday, sunday):
    if len(df_shifts) == 0 or 'duration' not in df_shifts.columns:
        return
    df = df_shifts.copy()
    df['hours'] = df['duration'].apply(
        lambda x: int(str(x).split(':')[0]) + int(str(x).split(':')[1])/60 if ':' in str(x) else 0
    )
    hours_by_user = df.groupby('userFullName')['hours'].sum().reset_index(name='total_hours')
    hours_sorted  = hours_by_user.sort_values('total_hours', ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(hours_sorted['userFullName'], hours_sorted['total_hours'],
            color='#8b5cf6', edgecolor='white')
    ax.set_title(f'Horas totales trabajadas por agente (semana {monday} a {sunday})', fontsize=14)
    ax.set_xlabel('Horas')
    ax.set_ylabel('Agente')
    ax.grid(axis='x', linestyle='--', alpha=0.5)
    fig.text(0.5, -0.02, "Conclusión: Permite comparar la carga horaria real de cada agente durante la semana analizada.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '4_horas_por_agente.png')

# ── Gráfica 5: Solicitudes de cambio por estado (barras) ──
def chart_changes_by_status(changes_by_status):
    if len(changes_by_status) == 0:
        return
    color_map = {'Aprobado': '#10b981', 'Revisión': '#f59e0b', 'Rechazado': '#ef4444'}
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(changes_by_status['approveName'],
           changes_by_status['count'],
           color=[color_map.get(l, '#94a3b8') for l in changes_by_status['approveName']],
           edgecolor='white')
    ax.set_title('Solicitudes de cambio de turno por estado', fontsize=14)
    ax.set_xlabel('Estado')
    ax.set_ylabel('Cantidad')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    fig.text(0.5, -0.02, "Conclusión: Muestra cuántos cambios de turno están pendientes de revisión por el manager.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '5_cambios_por_estado.png')

# ── Gráfica 6: Mapa de calor - horas trabajadas por agente y día ──
def chart_shifts_heatmap(df_shifts):
    if len(df_shifts) == 0 or 'date' not in df_shifts.columns:
        return
    df_shifts = df_shifts.copy()
    df_shifts['date']     = pd.to_datetime(df_shifts['date'])
    df_shifts['day_name'] = df_shifts['date'].dt.strftime('%A')
    df_shifts['duration_hours'] = df_shifts['duration'].apply(
        lambda x: int(str(x).split(':')[0]) + int(str(x).split(':')[1]) / 60 if ':' in str(x) else 0
    )
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_labels = {'Monday': 'Lunes', 'Tuesday': 'Martes', 'Wednesday': 'Miércoles',
                  'Thursday': 'Jueves', 'Friday': 'Viernes', 'Saturday': 'Sábado', 'Sunday': 'Domingo'}
    pivot = df_shifts.pivot_table(index='userFullName', columns='day_name',
                                  values='duration_hours', aggfunc='sum', fill_value=0)
    pivot = pivot.reindex(columns=[d for d in day_order if d in pivot.columns])
    pivot.columns = [day_labels.get(c, c) for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.heatmap(pivot, annot=True, fmt='.1f', cmap='YlOrRd', ax=ax,
                linewidths=0.5, linecolor='gray')
    ax.set_title('Horas trabajadas por agente y día de la semana', fontsize=14)
    ax.set_xlabel('Día')
    ax.set_ylabel('Agente')
    plt.xticks(rotation=0)
    fig.text(0.5, -0.02, "Conclusión: Permite ver qué días cada agente trabaja más horas y detectar días sin turno.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '6_mapa_calor_horas.png')


# ── Gráfica 7: Horas semana actual vs semana anterior por agente ──
def chart_shifts_comparison(df_shifts, df_shifts_prev, monday, sunday, monday_prev, sunday_prev):
    def sum_hours(df):
        df = df.copy()
        df['hours'] = df['duration'].apply(
            lambda x: int(str(x).split(':')[0]) + int(str(x).split(':')[1])/60 if ':' in str(x) else 0
        )
        return df.groupby('userFullName')['hours'].sum().reset_index(name='hours')

    label_current = f'Semana {monday} a {sunday}'
    label_prev = f'Semana {monday_prev} a {sunday_prev}'

    week1 = sum_hours(df_shifts).rename(columns={'hours': label_current})
    week0 = sum_hours(df_shifts_prev).rename(columns={'hours': label_prev})
    df_comp = week1.merge(week0, on='userFullName', how='outer').fillna(0)

    x = range(len(df_comp))
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Se usan las etiquetas dinámicas en lugar de las fechas fijas en texto plano
    ax.bar([i - 0.2 for i in x], df_comp[label_prev], width=0.4, label=label_prev, color='#94a3b8', edgecolor='white')
    ax.bar([i + 0.2 for i in x], df_comp[label_current], width=0.4, label=label_current, color='#8b5cf6', edgecolor='white')
    
    ax.set_xticks(list(x))
    ax.set_xticklabels(df_comp['userFullName'], rotation=30, ha='right')
    ax.set_title(f'Comparación de horas trabajadas: {label_prev} vs {label_current}', fontsize=14)
    ax.set_ylabel('Horas totales')
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    fig.text(0.5, -0.02, "Conclusión: Permite identificar variaciones en la carga horaria de cada agente entre semanas.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '7_comparacion_semanas.png')

# ── Gráfica 8: Cambios de turno por agente y estado ──
def chart_changes_by_agent(df_changes):
    if len(df_changes) == 0 or 'userFullName' not in df_changes.columns:
        return
    pivot = df_changes.groupby(['userFullName', 'approveName']).size().unstack(fill_value=0)
    color_map = {'Aprobado': '#10b981', 'Revisión': '#f59e0b', 'Rechazado': '#ef4444'}
    colors = [color_map.get(c, '#94a3b8') for c in pivot.columns]

    fig, ax = plt.subplots(figsize=(10, 6))
    pivot.plot(kind='bar', ax=ax, color=colors, edgecolor='white')
    ax.set_title('Cambios de turno por agente y estado', fontsize=14)
    ax.set_xlabel('Agente')
    ax.set_ylabel('Cantidad de cambios')
    plt.xticks(rotation=30, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.legend(title='Estado')
    fig.text(0.5, -0.02, "Conclusión: Identifica qué agentes solicitan más cambios de turno y cuántos han sido aprobados o rechazados.",
             ha='center', fontsize=10, color='gray', style='italic')
    plt.tight_layout()
    return save_chart(fig, '8_cambios_por_agent.png')

# Se agregaron los parámetros de fecha necesarios para las gráficas 4 y 7
def generate_all_charts(df_users, campaigns_by_status, shifts_by_campaign, changes_by_status, df_shifts, 
                        monday, sunday, monday_prev=None, sunday_prev=None, df_shifts_prev=None, df_changes=None):
    paths = []
    
    # Gráficas base (se ejecutan si hay datos en los dataframes correspondientes)
    if df_users is not None and len(df_users) > 0:
        paths.append(chart_users_by_role(df_users))
        
    if campaigns_by_status is not None and len(campaigns_by_status) > 0:
        paths.append(chart_campaigns_status(campaigns_by_status))
        
    if shifts_by_campaign is not None and len(shifts_by_campaign) > 0:
        paths.append(chart_shifts_by_campaign(shifts_by_campaign))
    
    if df_shifts is not None and len(df_shifts) > 0:
        paths.append(chart_shifts_by_user(df_shifts, monday, sunday))
        paths.append(chart_shifts_heatmap(df_shifts))
        
    if changes_by_status is not None and len(changes_by_status) > 0:
        paths.append(chart_changes_by_status(changes_by_status))
        
    # Gráfica comparativa (controla semanas sin info)
    if df_shifts is not None and len(df_shifts) > 0 and df_shifts_prev is not None and len(df_shifts_prev) > 0 and monday_prev and sunday_prev:
        paths.append(chart_shifts_comparison(df_shifts, df_shifts_prev, monday, sunday, monday_prev, sunday_prev))
        
    if df_changes is not None and len(df_changes) > 0:
        paths.append(chart_changes_by_agent(df_changes))
        
    return [p for p in paths if p]