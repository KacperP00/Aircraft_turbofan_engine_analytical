# d2_analysis.py
import csv
import numpy as np
import d1_analysis
import config

def run_parametric_sweep():
    # Defined ranges from project instructions
    pi_c_range = range(20, 42, 2)
    BR_range = [4, 6, 8, 10, 12]
    
    results = []
    
    # 1. Sweep discrete requirements
    for br in BR_range:
        for pc in pi_c_range:
            res = d1_analysis.calculate_real_cruise(pi_c_override=pc, BR_override=br)
            results.append({
                'BR': br,
                'pi_c': pc,
                'Specific_Thrust': round(res['F_mdot0'], 3),
                'TSFC': round(res['TSFC'], 4)
            })
            
    # 2. Find "Optimum BR" for Team 2's specific pi_c = 38
    # Optimum BR is typically where TSFC is minimized for the given core
    fine_br_range = np.linspace(4.0, 15.0, 111) # High resolution sweep
    min_tsfc = float('inf')
    optimum_br = None
    opt_spec_thrust = None
    
    for br in fine_br_range:
        res = d1_analysis.calculate_real_cruise(pi_c_override=38.0, BR_override=br)
        if res['TSFC'] < min_tsfc:
            min_tsfc = res['TSFC']
            optimum_br = br
            opt_spec_thrust = res['F_mdot0']
            
    # Append the optimum point to the dataset
    results.append({
        'BR': round(optimum_br, 2),
        'pi_c': 38.0,
        'Specific_Thrust': round(opt_spec_thrust, 3),
        'TSFC': round(min_tsfc, 4)
    })
    
    # 3. Export to CSV for Partner G (Task D4)
    filename = 'carpet_data_D2.csv'
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['BR', 'pi_c', 'Specific_Thrust', 'TSFC']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in results:
            writer.writerow(row)
            
    print(f"Parametric sweep complete. Data saved to '{filename}'.")
    print(f"Found Optimum BR for pi_c=38: BR = {optimum_br:.2f} (TSFC = {min_tsfc:.4f})")
    
    return results, optimum_br