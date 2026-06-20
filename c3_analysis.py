# c3_analysis.py
import numpy as np
import config

def calculate_c3_requirements():
    # Ostateczne parametry aerodynamiczne z Części B
    W_cruise = 1577940.0  # [N] Ciężar na początku przelotu
    D_cruise = 78850.0    # [N] Opór na początku przelotu
    
    # Warunki atmosferyczne dla przelotu (11 km)
    T_0 = 216.65
    P_0 = 22632.0
    R = 287.05
    
    # Prędkość lotu do równania ciągu wymaganeog
    a_0 = np.sqrt(config.gamma_c * R * T_0)
    V_0 = config.M_cruise * a_0
    
    # --- ZADANIE C3.1: Wymagany ciąg ---
    # Całkowity wymagany ciąg samolotu (Równanie 1.28)
    T_req_ac = D_cruise + W_cruise * (config.P_s_cruise / V_0)
    # Wymagany ciąg instalowany na jeden silnik (samolot dwusilnikowy)
    T_req_eng = T_req_ac / 2.0
    
    # Ciąg nieinstalowany uwzględniający straty instalacji (2%)
    Phi_total = 0.02
    T_uninstalled = T_req_eng / (1.0 - Phi_total)
    
    # --- ZADANIE C3.2: Maksymalny parametr przepływu masy ---
    T_ref = 288.15
    P_ref = 101325.0
    theta = T_0 / T_ref
    delta = P_0 / P_ref
    
    theta_0 = theta * (1.0 + 0.2 * config.M_cruise**2)
    delta_0 = delta * (1.0 + 0.2 * config.M_cruise**2)**3.5
    m_dot_A = 231.8 * (delta_0 / np.sqrt(theta_0))
    
    # --- ZADANIE C3.3 & C3.4: Iteracja po średnicach wlotu ---
    diameters = [2.2, 2.5, 2.75, 3.0, 3.25, 3.5]
    results_c3 = []
    
    for D in diameters:
        A = np.pi * (D**2) / 4.0
        m_dot_max = m_dot_A * A
        spec_thrust = T_uninstalled / m_dot_max
        results_c3.append({
            'D_in': D, 'A_in': A, 'm_dot_max': m_dot_max, 'spec_thrust': spec_thrust
        })
        
    return {
        'W_cruise': W_cruise, 'V_0': V_0, 'D_cruise': D_cruise,
        'T_req_ac': T_req_ac, 'T_req_eng': T_req_eng, 'T_uninstalled': T_uninstalled,
        'theta_0': theta_0, 'delta_0': delta_0, 'm_dot_A': m_dot_A,
        'diameters_data': results_c3
    }