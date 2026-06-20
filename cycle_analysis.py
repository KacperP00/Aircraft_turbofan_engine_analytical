# cycle_analysis.py
import numpy as np
import config

def calculate_ideal_cruise():
    # ISA standard atmosphere properties for 11 km altitude
    T_0 = 216.65  # [K]
    P_0 = 22632.0 # [Pa]
    R = 287.05    # [J/(kg*K)]
    
    # Flight conditions
    a_0 = np.sqrt(config.gamma_c * R * T_0)
    V_0 = config.M_cruise * a_0

    # Ram recovery
    tau_r = 1.0 + 0.5 * (config.gamma_c - 1.0) * (config.M_cruise ** 2)
    pi_r = tau_r ** (config.gamma_c / (config.gamma_c - 1.0))

    # Compressor and fan
    tau_f = config.pi_f ** ((config.gamma_c - 1.0) / config.gamma_c)
    tau_c = config.pi_c ** ((config.gamma_c - 1.0) / config.gamma_c)

    # Burner
    tau_lambda = (config.c_pt * config.T_t4) / (config.c_pc * T_0)
    f = (config.c_pc * T_0 * (tau_lambda - tau_r * tau_c)) / config.h_PR

    # Turbine
    tau_t = 1.0 - (tau_r / tau_lambda) * ((tau_c - 1.0) + config.BR * (tau_f - 1.0))

    # Exhaust velocities
    V_19 = np.sqrt(2.0 * config.c_pc * T_0 * (tau_r * tau_f - 1.0))
    term_core = (pi_r * config.pi_c) ** ((config.gamma_t - 1.0) / config.gamma_t)
    V_9 = np.sqrt(2.0 * config.c_pt * config.T_t4 * (tau_t - (1.0 / term_core)))

    # Performance parameters
    F_mdot0 = (1.0 / (1.0 + config.BR)) * ((1.0 + f) * V_9 - V_0 + config.BR * (V_19 - V_0))
    TSFC = f / ((1.0 + config.BR) * F_mdot0) * 1e6

    return {
        "T_0": T_0, "P_0": P_0, "a_0": a_0, "V_0": V_0,
        "tau_r": tau_r, "pi_r": pi_r, "tau_f": tau_f, "tau_c": tau_c,
        "tau_lambda": tau_lambda, "f": f, "tau_t": tau_t,
        "V_19": V_19, "V_9": V_9, "F_mdot0": F_mdot0, "TSFC": TSFC
    }