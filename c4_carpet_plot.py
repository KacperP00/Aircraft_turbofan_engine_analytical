import numpy as np
import matplotlib.pyplot as plt
import os

# Inicjalizacja stalych i parametrow wejsciowych.
S_MAX_PART_B = 16.83
M0 = 0.83
T0 = 216.65
P0 = 22632.0
gamma_c = 1.4
c_pc = 1004.5
gamma_t = 1.33
c_pt = 1235.0
h_PR = 42800000.0
T_t4 = 1500.0
pi_f = 1.7

# Definicja siatki obliczeniowej.
pi_c_vals = np.arange(20, 42, 2)
BR_vals = [4, 6, 8, 10, 12]

# Inicjalizacja slownika na wyniki.
results = {br: {'F_spec': [], 'TSFC': []} for br in BR_vals}

# Obliczenia parametrow lotu swobodnego.
a0 = np.sqrt(gamma_c * 287.05 * T0)
V0 = M0 * a0
tau_r = 1.0 + ((gamma_c - 1.0) / 2.0) * M0**2
pi_r = tau_r ** (gamma_c / (gamma_c - 1.0))
tau_f = pi_f ** ((gamma_c - 1.0) / gamma_c)
tau_lambda = (c_pt * T_t4) / (c_pc * T0)

# Glowna petla obliczeniowa dla cyklu idealnego.
for br in BR_vals:
    for pi_c in pi_c_vals:
        tau_c = pi_c ** ((gamma_c - 1.0) / gamma_c)
        f = (c_pc * T0 * (tau_lambda - tau_r * tau_c)) / h_PR
        tau_t = 1.0 - (tau_r / tau_lambda) * ((tau_c - 1.0) + br * (tau_f - 1.0))
        
        V_19 = np.sqrt(2.0 * c_pc * T0 * (tau_r * tau_f - 1.0))
        inside_v9 = tau_t - 1.0 / ((pi_r * pi_c) ** ((gamma_t - 1.0) / gamma_t))
        
        if inside_v9 < 0:
            F_spec, TSFC = np.nan, np.nan
        else:
            V_9 = np.sqrt(2.0 * c_pt * T_t4 * inside_v9)
            F_spec = (1.0 / (1.0 + br)) * ((1.0 + f) * V_9 - V0 + br * (V_19 - V0))
            TSFC = (f / ((1.0 + br) * F_spec)) * 1e6
            
        results[br]['F_spec'].append(F_spec)
        results[br]['TSFC'].append(TSFC)

# Definicja ograniczen z zadania C3.
min_specific_thrusts = [135.08, 104.61, 86.45, 72.64, 61.90, 53.37]
diameters = [2.2, 2.5, 2.75, 3.0, 3.25, 3.5]

# Konfiguracja przestrzeni wykresu.
plt.figure(figsize=(10, 7))

# Rysowanie linii stalego stopnia dwuprzeplywnosci.
for br in BR_vals:
    plt.plot(results[br]['F_spec'], results[br]['TSFC'], 'b-', marker='o', markersize=4)
    valid_idx = ~np.isnan(results[br]['F_spec'])
    if any(valid_idx):
        plt.text(np.array(results[br]['F_spec'])[valid_idx][-1] + 2, 
                 np.array(results[br]['TSFC'])[valid_idx][-1], 
                 f'BR={br}', color='blue', va='center')

# Rysowanie przerywanych linii stalego sprezu kompresora.
for i, pi_c in enumerate(pi_c_vals):
    f_pic = [results[br]['F_spec'][i] for br in BR_vals]
    s_pic = [results[br]['TSFC'][i] for br in BR_vals]
    plt.plot(f_pic, s_pic, 'k--', alpha=0.6)
    if pi_c in [20, 24, 28, 32, 36, 40]:
        plt.text(f_pic[0], s_pic[0] + 0.1, f'$\pi_c={pi_c}$', fontsize=9, ha='center')

# Rysowanie ograniczen maksymalnego spalania.
plt.axhline(S_MAX_PART_B, color='red', linestyle='-', linewidth=2, label=f'S_max ({S_MAX_PART_B})')

# Rysowanie ograniczen srednic wlotu.
colors = ['green', 'purple', 'orange', 'cyan', 'magenta', 'brown']
for min_F, D, color in zip(min_specific_thrusts, diameters, colors):
    plt.axvline(min_F, color=color, linestyle='-.', label=f'D_in={D}m')

# Formatowanie opisow osi i legendy.
plt.title('Carpet Plot - Ideal Cycle Analysis (Task C.4)')
plt.xlabel('Specific Thrust [N/(kg/s)]')
plt.ylabel('TSFC [mg/(N*s)]')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='upper right')
plt.tight_layout()

# Eksport pliku graficznego.
os.makedirs('report', exist_ok=True)
plt.savefig('report/carpet_plot_C4.png', dpi=300)