# config.py

# Team 2 specific engine cycle parameters
T_t4 = 1500.0      # Turbine entry total temperature [K]
pi_c = 38.0        # Compressor pressure ratio [-]
pi_f = 1.7         # Fan pressure ratio [-]
BR = 8.0           # Bypass ratio [-]

# Aircraft and mission constraints (HP-1)
passengers = 253   # Passenger capacity [-]
m_payload = 22770.0 # Payload mass [kg]
R_total = 11120.0  # Total mission range [km]

# Takeoff conditions
alt_to = 1600.0    # Takeoff pressure altitude [m]
T_to = 311.15      # Takeoff ambient temperature [K]
s_to = 3650.0      # Max takeoff distance [m]
T_req_to = 214000.0 # Installed thrust per engine at takeoff [N]

# Cruise conditions
M_cruise = 0.83    # Cruise Mach number [-]
alt_cruise = 11000.0 # Cruise altitude [m]
P_s_cruise = 1.5   # Specific excess power requirement [m/s]

# Loiter conditions
t_loiter = 1800.0  # Loiter time (30 min) [s]
alt_loiter = 9000.0 # Loiter altitude [m]

# Physical limitations
d_inlet_max = 2.2  # Max engine inlet diameter [m]

# Standard thermodynamic constants
gamma_c = 1.4      # Specific heat ratio (air) [-]
c_pc = 1004.5      # Specific heat (air) [J/(kg*K)]
gamma_t = 1.33     # Specific heat ratio (products) [-]
c_pt = 1235.0      # Specific heat (products) [J/(kg*K)]
h_PR = 42800000.0  # Fuel heating value [J/kg]

# --- Technology Level 4 Parameters (Real Engine - Part D) ---
pi_d_max = 0.995   # Diffuser max pressure ratio (Type A)
pi_b = 0.95        # Burner pressure ratio
pi_n = 0.995       # Core nozzle pressure ratio (Type D)
pi_fn = 0.995      # Fan nozzle pressure ratio (Assumed same as core)
e_c = 0.90         # Compressor polytropic efficiency
e_f = 0.89         # Fan polytropic efficiency
e_t = 0.89         # Turbine polytropic efficiency
eta_b = 0.999      # Burner efficiency
eta_m = 0.995      # Mechanical shaft efficiency

# Standard Atmosphere for Cruise (11 km)
T_0_cruise = 216.65    # [K]
P_0_cruise = 22632.0   # [Pa]
R_gas = 287.05         # [J/(kg*K)]