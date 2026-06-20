# main.py
import numpy as np
import matplotlib.pyplot as plt
import config
import flight_mechanics
import cycle_analysis
import c3_analysis
import d1_analysis
import d2_analysis
import report 


def plot_constraints():
    # Define Wing Loading domain [N/m^2]
    W_S_range = np.linspace(2000, 11000, 100)
    
    # 1. Takeoff Ground Roll (Case 5)
    # rho for 1.6km/38C approx 1.11 kg/m^3, S_G = 3650m
    T_W_ground_roll = flight_mechanics.get_ground_roll_constraint(
        W_S_range=W_S_range,
        rho=1.11,
        alpha=0.8,       # Estimated thrust lapse at takeoff
        S_G=config.s_to, # Runway length [3650 m]
        C_L_max=2.0,     # Estimated max lift coefficient
        k_TO=1.2
    )
    
    # 2. One-Engine-Inoperative Climb (Takeoff Climb Angle)
    T_W_oei_climb = flight_mechanics.get_oei_climb_constraint(
        W_S_range=W_S_range,
        rho=1.11,
        alpha=0.8,
        beta=0.99,       # Waga w momencie odrywania się od pasa (tuż po spaleniu paliwa na kołowanie)
        C_D0=0.04,       
        K_1=0.05,
        C_DR=0.025,
        C_L_to=1.5
    )
    
    # 3. Start of Cruise (M=0.83, 11km)
    T_W_cruise = flight_mechanics.get_cruise_constraint(
        W_S_range=W_S_range,
        rho=0.364,       # Density at 11km
        V=245.0,         # approx M=0.83
        alpha=0.25,      # Estimated thrust lapse at 11km, M=0.83
        beta=0.9588,     # FINAL DATA: Cruise start weight fraction
        C_D0=0.015,
        K_1=0.056
    )
    
    # 4. Engine Out at Mid-flight (M=0.45, 5km)
    T_W_engine_out_5km = flight_mechanics.get_engine_out_constraint(
        W_S_range=W_S_range,
        rho=0.736,
        V=144.0,
        beta=0.88,
        alpha=0.45,
        C_D0=0.015,
        K_1=0.056,
        C_DR=0.0035      # Windmilling engine drag penalty
    )
    
    # 5. Loiter (9km)
    T_W_loiter = flight_mechanics.get_loiter_constraint(
        W_S_range=W_S_range,
        rho=0.467,       # Density at 9km
        V=180.0,         # Loiter speed
        alpha=0.20,      # Estimated thrust lapse at loiter
        beta=0.6593,     # FINAL DATA: Loiter weight fraction
        C_D0=0.015,
        K_1=0.056
    )

    # 6. Landing Limit (Max W/S)
    W_S_max_landing = flight_mechanics.get_landing_ws_limit(
        rho=1.225,
        V_touchdown=72.0,
        beta=0.82,
        C_L_max=2.5      # High-lift devices deployed
    )


    # Initialize plot
    plt.figure(figsize=(12, 8))
    plt.plot(W_S_range, T_W_ground_roll, label='Ground Roll (3650m)', color='red', linewidth=2)
    plt.plot(W_S_range, T_W_oei_climb, label='OEI Climb (2.4% grad)', color='darkred', linewidth=2, linestyle='-.')
    plt.plot(W_S_range, T_W_cruise, label='Start Cruise (M=0.83, 11km)', color='blue', linewidth=2)
    plt.plot(W_S_range, T_W_engine_out_5km, label='OEI Cruise (M=0.45, 5km)', color='orange', linewidth=2, linestyle='--')
    plt.plot(W_S_range, T_W_loiter, label='Loiter (9km)', color='green', linewidth=2)

    # Plot the vertical landing limit line
    plt.axvline(x=W_S_max_landing, color='purple', linewidth=2, label='Landing Limit (Max W/S)')
    
    # Fill the viable Solution Space polygon
    plt.fill_between(W_S_range, np.maximum(T_W_ground_roll, T_W_oei_climb), 1.0, 
                     where=(W_S_range <= W_S_max_landing), 
                     color='lightgray', alpha=0.5, label='Solution Space')
    
    # Format chart
    plt.title('Constraint Analysis - Solution Space', fontsize=14, fontweight='bold')
    plt.xlabel('Wing Loading W/S [N/m^2]', fontsize=12)
    plt.ylabel('Thrust-to-Weight Ratio T/W [-]', fontsize=12)
    plt.xlim(2000, 11000)
    plt.ylim(0, 1.0)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(loc='upper left')
    
    # Save and display
    plt.savefig('constraint_analysis_HP1.png', dpi=300, bbox_inches='tight')
    print("Constraint plot generated and saved as 'constraint_analysis_HP1.png'.")

def process_c1_task():
    print("Starting Task C1: Ideal Cycle Analysis...")
    
    results = cycle_analysis.calculate_ideal_cruise()
    print(f"Calculated Specific Thrust: {results['F_mdot0']:.2f} N*s/kg")
    
    
    report.generate_c1_latex(results)

def process_c3_task():
    print("Starting Task C3: Installed Thrust and Mass Flow limits...")
    results_c3 = c3_analysis.calculate_c3_requirements()
    print(f"Required Uninstalled Thrust per engine: {results_c3['T_uninstalled']:.1f} N")
    report.generate_c3_latex(results_c3)

def process_d1_task():
    print("Starting Task D1: Real Cycle Analysis with Losses...")
    results_d1 = d1_analysis.calculate_real_cruise()
    print(f"Calculated Specific Thrust (Real): {results_d1['F_mdot0']:.2f} N*s/kg")
    print(f"Calculated TSFC (Real): {results_d1['TSFC']:.2f} mg/(N*s)")
    report.generate_d1_latex(results_d1)

def process_d2_task():
    print("Starting Task D2: Computer-Calculated Performance Grid...")
    d2_analysis.run_parametric_sweep()

if __name__ == "__main__":
    print("Initializing HP-1 constraint analysis pipeline...")
    plot_constraints()
    print("Initializing HP-1 analysis pipeline...")
    process_c1_task()
    process_c3_task()
    process_d1_task()
    process_d2_task()