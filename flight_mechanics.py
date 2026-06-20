# flight_mechanics.py
import numpy as np
import config

def calc_dynamic_pressure(rho, V):
    # Calculate dynamic pressure [Pa]
    return 0.5 * rho * (V**2)

def calc_cme(W_S, beta, alpha, q, n, P_s, V, C_D0, K_1, K_2=0.0, C_DR=0.0):
    # Compute Thrust-to-Weight ratio (T_SL/W_TO) using Constraint Master Equation
    term_lift = K_1 * (n**2) * (beta / q) * W_S
    term_parasitic = (C_D0 + C_DR) / ((beta / q) * W_S)
    term_k2 = K_2 * n
    term_energy = P_s / V if V > 0 else 0.0
    
    T_W = (beta / alpha) * (term_lift + term_parasitic + term_k2 + term_energy)
    return T_W

def get_takeoff_constraint(W_S_range, rho, V, alpha, C_D0, K_1, C_DR):
    # Generate T/W curve for takeoff phase (Mach 0.23, SL)
    q = calc_dynamic_pressure(rho, V)
    beta = 1.0  # Max gross weight at takeoff
    n = 1.0     # Unaccelerated level segment
    P_s = 0.0   # Excess power constraint handled via specific ground roll eq if needed
    
    return calc_cme(W_S_range, beta, alpha, q, n, P_s, V, C_D0, K_1, C_DR=C_DR)

def get_cruise_constraint(W_S_range, rho, V, beta, alpha, C_D0, K_1):
    # Generate T/W curve for cruise phase (Mach 0.83, 11km)
    q = calc_dynamic_pressure(rho, V)
    n = 1.0     # Straight and level flight
    
    return calc_cme(W_S_range, beta, alpha, q, n, config.P_s_cruise, V, C_D0, K_1)

def get_engine_out_constraint(W_S_range, rho, V, beta, alpha, C_D0, K_1, C_DR):
    # Generate T/W curve for one engine out condition (Mach 0.45, 5km)
    q = calc_dynamic_pressure(rho, V)
    n = 1.0     
    # In one-engine-out, we need to double the required T/W per engine
    T_W = calc_cme(W_S_range, beta, alpha, q, n, config.P_s_cruise, V, C_D0, K_1, C_DR=C_DR)
    return T_W * 2.0 

def get_loiter_constraint(W_S_range, rho, V, beta, alpha, C_D0, K_1):
    # Generate T/W curve for loiter (9km)
    q = calc_dynamic_pressure(rho, V)
    n = 1.0
    P_s = 0.0 # Loiter is steady state
    
    return calc_cme(W_S_range, beta, alpha, q, n, P_s, V, C_D0, K_1)

def get_oei_climb_constraint(W_S_range, rho, alpha, beta, C_D0, K_1, C_DR, C_L_to):
    # Generate T/W curve for One-Engine-Inoperative (OEI) climb gradient
        
    climb_gradient = 0.024 
    
    # Calculate T/W required for the aircraft
    term_lift = K_1 * C_L_to
    term_parasitic = (C_D0 + C_DR) / C_L_to
    term_climb = climb_gradient
    
    T_W_aircraft = (beta / alpha) * (term_lift + term_parasitic + term_climb)
    
    # Multiply by 2.0 to account for 50% thrust loss in a twin-engine aircraft
    # Use np.ones_like to broadcast scalar to the shape of W_S_range array
    return np.ones_like(W_S_range) * T_W_aircraft * 2.0

def get_ground_roll_constraint(W_S_range, rho, alpha, S_G, C_L_max, k_TO=1.2):
    # Generate T/W curve based on runway length constraint (Case 5)
    beta = 1.0     
    g_0 = 9.81     # Gravitational acceleration [m/s^2]
    
    # Evaluate T_SL/W_TO linear relationship with W_TO/S
    term_coeff = (beta**2 * k_TO**2) / (alpha * S_G * rho * g_0 * C_L_max)
    
    T_W_roll = term_coeff * W_S_range
    return T_W_roll

def get_landing_ws_limit(rho, V_touchdown, beta, C_L_max):
    # Calculate maximum wing loading based on landing speed limit
    q = calc_dynamic_pressure(rho, V_touchdown)
    W_S_max = (q * C_L_max) / beta
    return W_S_max