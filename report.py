# report.py
import os
import config

def generate_c1_latex(results, filename="report/report_C1.tex"):
    latex_content = f"""% =================================================================
\\subsection{{C.1 --- Parametric Cycle Analysis of Ideal Turbofan}}
% =================================================================
This section presents the analytical evaluation of the ideal turbofan engine for Team~2 at cruise conditions ($h = \\SI{{11}}{{km}}$, $M_0 = {config.M_cruise}$). All calculations follow the explicit substitution method.

\\subsubsection*{{Atmospheric and Flight Parameters}}
Ambient conditions and flight velocity:
\\begin{{align}}
    a_0 &= \\sqrt{{\\gamma_c R T_0}} = \\sqrt{{{config.gamma_c} \\cdot 287.05 \\cdot 216.65}} = \\SI{{{results.get('a_0', 295.07):.2f}}}{{m/s}} \\\\
    V_0 &= M_0 \\, a_0 = {config.M_cruise} \\cdot {results.get('a_0', 295.07):.2f} = \\SI{{{results.get('V_0', 244.91):.2f}}}{{m/s}}
\\end{{align}}

\\subsubsection*{{Dimensionless Cycle Parameters}}
Ram recovery total temperature and pressure ratios:
\\begin{{align}}
    \\tau_r &= 1 + \\frac{{\\gamma_c - 1}}{{2}} M_0^2 = 1 + \\frac{{{config.gamma_c} - 1}}{{2}} \\cdot {config.M_cruise}^2 = {results.get('tau_r', 1.1378):.4f} \\\\
    \\pi_r &= \\tau_r^{{\\frac{{\\gamma_c}}{{\\gamma_c - 1}}}} = {results.get('tau_r', 1.1378):.4f}^{{\\frac{{{config.gamma_c}}}{{{config.gamma_c} - 1}}}} = {results.get('pi_r', 1.5711):.4f}
\\end{{align}}

Ideal temperature ratios for the fan and compressor:
\\begin{{align}}
    \\tau_f &= \\pi_f^{{\\frac{{\\gamma_c - 1}}{{\\gamma_c}}}} = {config.pi_f}^{{\\frac{{{config.gamma_c} - 1}}{{{config.gamma_c}}}}} = {results.get('tau_f', 1.1637):.4f} \\\\
    \\tau_c &= \\pi_c^{{\\frac{{\\gamma_c - 1}}{{\\gamma_c}}}} = {config.pi_c}^{{\\frac{{{config.gamma_c} - 1}}{{{config.gamma_c}}}}} = {results.get('tau_c', 2.8273):.4f}
\\end{{align}}

Total temperature ratio across the engine structure:
\\begin{{equation}}
    \\tau_\\lambda = \\frac{{c_{{pt}} T_{{t4}}}}{{c_{{pc}} T_0}} = \\frac{{1235.0 \\cdot 1500.0}}{{1004.5 \\cdot 216.65}} = {results.get('tau_lambda', 8.5124):.4f}
\\end{{equation}}

\\subsubsection*{{Component Performance and Energy Balance}}
Ideal fuel-air ratio:
\\begin{{equation}}
    f = \\frac{{c_{{pc}} T_0 (\\tau_\\lambda - \\tau_r \\tau_c)}}{{h_{{PR}}}} = \\frac{{1004.5 \\cdot 216.65 \\cdot ({results.get('tau_lambda', 8.5124):.4f} - {results.get('tau_r', 1.1378):.4f} \\cdot {results.get('tau_c', 2.8273):.4f})}}{{42800000.0}} = {results.get('f', 0.02693):.5f}
\\end{{equation}}

Turbine temperature ratio (power balance):
\\begin{{equation}}
    \\tau_t = 1 - \\frac{{\\tau_r}}{{\\tau_\\lambda}} \\left[ (\\tau_c - 1) + {config.BR} \\cdot (\\tau_f - 1) \\right] = 1 - \\frac{{{results.get('tau_r', 1.1378):.4f}}}{{{results.get('tau_lambda', 8.5124):.4f}}} \\left[ ({results.get('tau_c', 2.8273):.4f} - 1) + 8.0 \\cdot ({results.get('tau_f', 1.1637):.4f} - 1) \\right] = {results.get('tau_t', 0.5807):.4f}
\\end{{equation}}

\\subsubsection*{{Exhaust Characteristics and Performance Metrics}}
Exit velocities of the bypass stream ($V_{{19}}$) and core stream ($V_9$):
\\begin{{align}}
    V_{{19}} &= \\sqrt{{2 c_{{pc}} T_0 (\\tau_r \\tau_f - 1)}} = \\sqrt{{2 \\cdot 1004.5 \\cdot 216.65 \\cdot ({results.get('tau_r', 1.1378):.4f} \\cdot {results.get('tau_f', 1.1637):.4f} - 1)}} = \\SI{{{results.get('V_19', 375.55):.2f}}}{{m/s}} \\\\
    V_9 &= \\sqrt{{2 c_{{pt}} T_{{t4}} \\left( \\tau_t - \\frac{{1}}{{(\\pi_r \\pi_c)^\\frac{{\\gamma_t - 1}}{{\\gamma_t}}}} \\right)}} = \\sqrt{{2 \\cdot 1235.0 \\cdot 1500.0 \\cdot \\left( {results.get('tau_t', 0.5807):.4f} - \\frac{{1}}{{({results.get('pi_r', 1.5711):.4f} \\cdot 38.0)^\\frac{{1.33 - 1}}{{1.33}}}} \\right)}} = \\SI{{{results.get('V_9', 899.10):.2f}}}{{m/s}}
\\end{{align}}

Specific thrust and TSFC:
\\begin{{align}}
    \\frac{{F}}{{\\dot{{m}}_0}} &= \\frac{{1}}{{1 + {config.BR}}} \\left[ (1 + f)V_9 - V_0 + {config.BR}(V_{{19}} - V_0) \\right] \\nonumber \\\\
    &= \\frac{{1}}{{1 + 8.0}} \\left[ (1 + {results.get('f', 0.02693):.5f}) \\cdot {results.get('V_9', 899.10):.2f} - {results.get('V_0', 244.91):.2f} + 8.0({results.get('V_19', 375.55):.2f} - {results.get('V_0', 244.91):.2f}) \\right] = \\SI{{{results.get('F_mdot0', 191.51):.2f}}}{{N\\cdot s/kg}} \\\\
    \\text{{TSFC}} &= \\frac{{f}}{{(1 + {config.BR}) (F/\\dot{{m}}_0)}} = \\frac{{{results.get('f', 0.02693):.5f}}}{{(1 + 8.0) \\cdot {results.get('F_mdot0', 191.51):.2f}}} = \\SI{{{results.get('TSFC', 15.62) * 1000:.2f}}}{{mg/(N\\cdot s)}}
\\end{{align}}
"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        f.write(latex_content)

def generate_c3_latex(res, filename="report/report_C3.tex"):
    table_rows = ""
    for d in res['diameters_data']:
        table_rows += f"    {d['D_in']:.2f} & {d['A_in']:.4f} & {d['m_dot_max']:.2f} & {d['spec_thrust']:.2f} \\\\\\\\\n"
        
    latex_content = f"""% =================================================================
\\subsection{{C.3 --- Minimum Specific Thrust at Cruise}}
% =================================================================
This section details the calculation of the minimum uninstalled specific thrust required at cruise ($M_0 = {config.M_cruise}$, $h = \\SI{{11}}{{km}}$).

\\subsubsection*{{Task C.3.1: Required Thrust}}
Based on the aerodynamic analysis (Part~B), the aircraft weight at the start of cruise is $W_{{\\rm cruise}} = \\SI{{{res['W_cruise']:.1f}}}{{N}}$ and the corresponding drag is $D_{{\\rm cruise}} = \\SI{{{res['D_cruise']:.1f}}}{{N}}$.
The total required aircraft thrust, including the specific excess power requirement ($P_s = \\SI{{1.5}}{{m/s}}$) and flight velocity $V_0 = \\SI{{{res['V_0']:.2f}}}{{m/s}}$, is calculated using Eq.~(1.28):
\\begin{{equation}}
    T_{{\\rm req,\\,ac}} = D_{{\\rm cruise}} + W_{{\\rm cruise}} \\frac{{P_s}}{{V_0}} = {res['D_cruise']:.1f} + {res['W_cruise']:.1f} \\cdot \\frac{{1.5}}{{{res['V_0']:.2f}}} = \\SI{{{res['T_req_ac']:.1f}}}{{N}}
\\end{{equation}}

For a twin-engine aircraft, the required installed thrust per engine is $T_{{\\rm req,\\,eng}} = T_{{\\rm req,\\,ac}}/2 = \\SI{{{res['T_req_eng']:.1f}}}{{N}}$.
Assuming installation losses $\\Phi_{{\\rm inlet}} + \\Phi_{{\\rm noz}} = 0.02$, the required uninstalled thrust per engine is:
\\begin{{equation}}
    T_{{\\rm uninstalled}} = \\frac{{T_{{\\rm req,\\,eng}}}}{{1 - 0.02}} = \\SI{{{res['T_uninstalled']:.1f}}}{{N}}
\\end{{equation}}

\\subsubsection*{{Tasks C.3.2 -- C.3.4: Maximum Mass Flow and Specific Thrust}}
The dimensionless temperature and pressure ratios at cruise are $\\theta_0 = {res['theta_0']:.4f}$ and $\\delta_0 = {res['delta_0']:.4f}$.
The maximum mass flow parameter per unit area is:
\\begin{{equation}}
    \\frac{{\\dot{{m}}_{{\\max}}}}{{A_{{\\rm inlet}}}} = 231.8 \\frac{{\\delta_0}}{{\\sqrt{{\\theta_0}}}} = {res['m_dot_A']:.2f}~\\frac{{\\mathrm{{kg}}}}{{\\mathrm{{s}} \\cdot \\mathrm{{m}}^2}}
\\end{{equation}}

Table~\\ref{{tab:c3_diameters}} summarizes the maximum mass flow and required minimum uninstalled specific thrust for varying inlet diameters.

\\begin{{table}}[H]
\\centering
\\caption{{Required minimum specific thrust for various inlet diameters.}}
\\label{{tab:c3_diameters}}
\\begin{{tabular}}{{c c c c}}
\\toprule
\\textbf{{$D_{{\\rm inlet}}$ [m]}} & \\textbf{{$A_{{\\rm inlet}}$ [m$^2$]}} & \\textbf{{$\\dot{{m}}_{{\\max}}$ [kg/s]}} & \\textbf{{Min.~Specific Thrust [N/(kg/s)]}} \\\\
\\midrule
{table_rows}\\bottomrule
\\end{{tabular}}
\\end{{table}}
"""
    with open(filename, 'w') as f:
        f.write(latex_content)

def generate_d1_latex(res, filename="report/report_D1.tex"):
    latex_content = f"""\\section{{PART D -- Parametric Cycle Analysis with Losses}}

% =================================================================
\\subsection{{D.1 --- Hand-Calculated Performance with Losses}}
% =================================================================
This section evaluates the real turbofan cycle performance taking into account the aerodynamic and thermodynamic losses defined by Technology Level~4. All calculations are performed analytically following the explicit substitution method.

\\subsubsection*{{Component Efficiencies and Pressure Ratios}}
For Technology Level~4, the following parameters are applied:
\\begin{{itemize}}
    \\item Polytropic efficiencies: $e_c = 0.90$, $e_f = 0.89$, $e_t = 0.89$.
    \\item Pressure ratios: $\\pi_{{d,\\max}} = 0.995$, $\\pi_b = 0.95$, $\\pi_n = 0.995$, $\\pi_{{fn}} = 0.995$.
    \\item Component efficiencies: $\\eta_b = 0.999$, $\\eta_m = 0.995$.
\\end{{itemize}}

\\subsubsection*{{Compressor and Fan Real Temperature Ratios}}
Accounting for polytropic efficiencies, the temperature ratios are:
\\begin{{align}}
    \\tau_c &= \\pi_c^{{\\frac{{\\gamma_c - 1}}{{\\gamma_c e_c}}}} = 38.0^{{\\frac{{1.4 - 1}}{{1.4 \\cdot 0.90}}}} = {res.get('tau_c', 3.1734):.4f} \\\\
    \\tau_f &= \\pi_f^{{\\frac{{\\gamma_c - 1}}{{\\gamma_c e_f}}}} = 1.7^{{\\frac{{1.4 - 1}}{{1.4 \\cdot 0.89}}}} = {res.get('tau_f', 1.1857):.4f}
\\end{{align}}

\\subsubsection*{{Real Fuel-Air Ratio and Turbine Power Balance}}
The actual fuel-air ratio required, considering burner efficiency ($\\eta_b$), is:
\\begin{{equation}}
    f = \\frac{{\\tau_\\lambda - \\tau_r \\tau_c}}{{\\frac{{\\eta_b h_{{PR}}}}{{c_{{pc}} T_0}} - \\tau_\\lambda}} = \\frac{{{res.get('tau_lambda', 8.5124):.4f} - {res.get('tau_r', 1.1378):.4f} \\cdot {res.get('tau_c', 3.1734):.4f}}}{{\\frac{{0.999 \\cdot 42800000.0}}{{1004.5 \\cdot 216.65}} - {res.get('tau_lambda', 8.5124):.4f}}} = {res.get('f', 0.02608):.5f}
\\end{{equation}}

Applying the real mechanical power balance, the turbine temperature and pressure ratios are:
\\begin{{align}}
    \\tau_t &= 1 - \\frac{{1}}{{\\eta_m (1 + f)}} \\frac{{\\tau_r}}{{\\tau_\\lambda}} \\left[ (\\tau_c - 1) + {config.BR} (\\tau_f - 1) \\right] \\nonumber \\\\
            &= 1 - \\frac{{1}}{{0.995 (1 + {res.get('f', 0.02608):.5f})}} \\frac{{{res.get('tau_r', 1.1378):.4f}}}{{{res.get('tau_lambda', 8.5124):.4f}}} \\left[ ({res.get('tau_c', 3.1734):.4f} - 1) + 8.0 ({res.get('tau_f', 1.1857):.4f} - 1) \\right] = {res.get('tau_t', 0.5210):.4f} \\\\
    \\pi_t  &= \\tau_t^{{\\frac{{\\gamma_t}}{{(\\gamma_t - 1) e_t}}}} = {res.get('tau_t', 0.5210):.4f}^{{\\frac{{1.33}}{{(1.33 - 1) \\cdot 0.89}}}} = {res.get('pi_t', 0.0522):.4f}
\\end{{align}}

\\subsubsection*{{Exhaust Nozzles and Performance}}
Total pressure ratio across the core engine ($\\pi_{{t9}}$) and exit velocity ($V_9$):
\\begin{{align}}
    \\pi_{{t9}} &= \\pi_r \\pi_d \\pi_c \\pi_b \\pi_t \\pi_n = {res.get('pi_r', 1.5711):.4f} \\cdot 0.995 \\cdot 38.0 \\cdot 0.95 \\cdot {res.get('pi_t', 0.0522):.4f} \\cdot 0.995 = {res.get('pi_t9', 2.9303):.4f} \\\\
    V_9 &= \\sqrt{{2 c_{{pt}} T_{{t4}} \\tau_t \\left( 1 - \\left(\\frac{{1}}{{\\pi_{{t9}}}}\\right)^{{\\frac{{\\gamma_t - 1}}{{\\gamma_t}}}} \\right)}} \\nonumber \\\\
        &= \\sqrt{{2 \\cdot 1235.0 \\cdot 1500.0 \\cdot {res.get('tau_t', 0.5210):.4f} \\left( 1 - \\left(\\frac{{1}}{{{res.get('pi_t9', 2.9303):.4f}}}\\right)^{{\\frac{{1.33 - 1}}{{1.33}}}} \\right)}} = \\SI{{{res.get('V_9', 672.25):.2f}}}{{m/s}}
\\end{{align}}

Total pressure ratio across the fan duct ($\\pi_{{t19}}$) and exit velocity ($V_{{19}}$):
\\begin{{align}}
    \\pi_{{t19}} &= \\pi_r \\pi_d \\pi_f \\pi_{{fn}} = {res.get('pi_r', 1.5711):.4f} \\cdot 0.995 \\cdot 1.7 \\cdot 0.995 = {res.get('pi_t19', 2.6442):.4f} \\\\
    V_{{19}} &= \\sqrt{{2 c_{{pc}} T_0 \\tau_r \\tau_f \\left( 1 - \\left(\\frac{{1}}{{\\pi_{{t19}}}}\\right)^{{\\frac{{\\gamma_c - 1}}{{\\gamma_c}}}} \\right)}} \\nonumber \\\\
             &= \\sqrt{{2 \\cdot 1004.5 \\cdot 216.65 \\cdot {res.get('tau_r', 1.1378):.4f} \\cdot {res.get('tau_f', 1.1857):.4f} \\left( 1 - \\left(\\frac{{1}}{{{res.get('pi_t19', 2.6442):.4f}}}\\right)^{{\\frac{{1.4 - 1}}{{1.4}}}} \\right)}} = \\SI{{{res.get('V_19', 377.40):.2f}}}{{m/s}}
\\end{{align}}

Specific thrust and TSFC for the real cycle:
\\begin{{align}}
    \\frac{{F}}{{\\dot{{m}}_0}} &= \\frac{{1}}{{1 + 8.0}} \\left[ (1 + {res.get('f', 0.02608):.5f}) \\cdot {res.get('V_9', 672.25):.2f} - {res.get('V_0', 244.91):.2f} + 8.0({res.get('V_19', 377.40):.2f} - {res.get('V_0', 244.91):.2f}) \\right] = \\SI{{{res.get('F_mdot0', 167.21):.2f}}}{{N\\cdot s/kg}} \\\\
    \\text{{TSFC}} &= \\frac{{{res.get('f', 0.02608):.5f}}}{{(1 + 8.0) \\cdot {res.get('F_mdot0', 167.21):.2f}}} = \\SI{{{res.get('TSFC', 17.33) * 1000:.2f}}}{{mg/(N\\cdot s)}}
\\end{{align}}
"""
    with open(filename, 'w') as f:
        f.write(latex_content)