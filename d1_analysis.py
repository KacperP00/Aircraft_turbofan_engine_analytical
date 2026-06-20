# d1_analysis.py
import numpy as np
import config

def calculate_real_cruise(pi_c_override=None, BR_override=None):
    # Override parameters for sweep analysis, default to Team 2 values
    pi_c = pi_c_override if pi_c_override is not None else config.pi_c
    BR = BR_override if BR_override is not None else config.BR
    
    # Flight conditions
    a_0 = np.sqrt(config.gamma_c * config.R_gas * config.T_0_cruise)
    V_0 = config.M_cruise * a_0

    # 1. Ram recovery
    tau_r = 1.0 + 0.5 * (config.gamma_c - 1.0) * (config.M_cruise ** 2)
    pi_r = tau_r ** (config.gamma_c / (config.gamma_c - 1.0))
    pi_d = config.pi_d_max 

    # 2. Fan and Compressor (Real)
    tau_f = config.pi_f ** ((config.gamma_c - 1.0) / (config.gamma_c * config.e_f))
    tau_c = pi_c ** ((config.gamma_c - 1.0) / (config.gamma_c * config.e_c))

    # 3. Burner (Real)
    tau_lambda = (config.c_pt * config.T_t4) / (config.c_pc * config.T_0_cruise)
    f_num = tau_lambda - tau_r * tau_c
    f_den = (config.eta_b * config.h_PR) / (config.c_pc * config.T_0_cruise) - tau_lambda
    f = f_num / f_den

    # 4. Turbine (Real power balance)
    tau_t = 1.0 - (1.0 / (config.eta_m * (1.0 + f))) * (tau_r / tau_lambda) * ((tau_c - 1.0) + BR * (tau_f - 1.0))
    pi_t = tau_t ** (config.gamma_t / ((config.gamma_t - 1.0) * config.e_t))

    # 5. Core Exhaust (Real)
    pi_t9 = pi_r * pi_d * pi_c * config.pi_b * pi_t * config.pi_n
    term_core_real = (1.0 / pi_t9) ** ((config.gamma_t - 1.0) / config.gamma_t)
    V_9 = np.sqrt(2.0 * config.c_pt * config.T_t4 * tau_t * (1.0 - term_core_real))

    # 6. Bypass Exhaust (Real)
    pi_t19 = pi_r * pi_d * config.pi_f * config.pi_fn
    term_fan_real = (1.0 / pi_t19) ** ((config.gamma_c - 1.0) / config.gamma_c)
    V_19 = np.sqrt(2.0 * config.c_pc * config.T_0_cruise * tau_r * tau_f * (1.0 - term_fan_real))

    # 7. Performance metrics
    F_mdot0 = (1.0 / (1.0 + BR)) * ((1.0 + f) * V_9 - V_0 + BR * (V_19 - V_0))
    TSFC = f / ((1.0 + BR) * F_mdot0) * 1e6

    return {
        "T_0": config.T_0_cruise, "P_0": config.P_0_cruise, "a_0": a_0, "V_0": V_0,
        "tau_r": tau_r, "pi_r": pi_r, "pi_d": pi_d,
        "tau_f": tau_f, "tau_c": tau_c,
        "tau_lambda": tau_lambda, "f": f, 
        "tau_t": tau_t, "pi_t": pi_t,
        "pi_t9": pi_t9, "V_9": V_9, 
        "pi_t19": pi_t19, "V_19": V_19, 
        "F_mdot0": F_mdot0, "TSFC": TSFC,
        "pi_c_used": pi_c, "BR_used": BR
    }