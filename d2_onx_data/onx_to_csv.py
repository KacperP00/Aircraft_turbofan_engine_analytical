# onx_converter.py
import csv

def convert_onx_txt_to_csv(input_filename, output_filename):
    with open(input_filename, 'r') as infile, open(output_filename, 'w', newline='') as outfile:
        writer = csv.writer(outfile)
        
        for i, line in enumerate(infile):
            # Usunięcie białych znaków i podział po przecinkach
            parts = [p.strip() for p in line.strip().split(',')]
            if not parts or parts == ['']:
                continue
                
            if i == 0:
                # Zapisanie nagłówków
                writer.writerow(parts)
            else:
                # Konwersja formatu .200000E+02 na normalne liczby zmiennoprzecinkowe
                try:
                    clean_parts = [f"{float(p):.4f}" for p in parts]
                    writer.writerow(clean_parts)
                except ValueError:
                    continue # Pominięcie ewentualnych śmieci w pliku

    print(f"Plik przetworzony i zapisany jako: {output_filename}")

if __name__ == "__main__":
   
    convert_onx_txt_to_csv("cal01_ONX_d2.txt", "optimum_BR_data.csv")
    convert_onx_txt_to_csv("onx_comp_pres_BR4.txt", "BR4_data.csv")
    convert_onx_txt_to_csv("onx_comp_pres_BR6.txt", "BR6_data.csv")
    convert_onx_txt_to_csv("onx_comp_pres_BR8.txt", "BR8_data.csv")
    convert_onx_txt_to_csv("onx_comp_pres_BR10.txt", "BR10_data.csv")
    convert_onx_txt_to_csv("onx_comp_pres_BR12.txt", "BR12_data.csv")

    # convert_onx_txt_to_csv("ONX_BR4.txt", "BR4_data.csv")