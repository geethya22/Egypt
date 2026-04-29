import pandas as pd
import numpy as np
import os

def generate_data():
    # Define the columns exactly as requested
    columns = [
        "No", "Country", "WWTP", "Design capacity (m3/d)", "Volume generated (m3/d)",
        "Weight (%)", "TSS (mg/L)", "BOD (mg/L)", "COD (mg/L)", "N-NO3 (mg/L)",
        "T-N Total Nitrogen (mg/L)", "T-P Total Phosphorus (mg/L)", "T PO4-P (mg/L)",
        "E.coli (MPN/100ml)", "F.C Fecal Coliforms (CFU/100ml)", "pH",
        "Temperature (°C)", "EC Electrical Conductivity (dS/m)", "TDS (mg/L)",
        "Reference (Author, Year, Journal name)", "Data Year"
    ]

    data_rows = []

    # 1. El-Gharbia Governorate WWTPs (Ramadan et al., 2017)
    gharbia_plants = [
        ("Tanta", 304.0, 390.0, 657.42),
        ("Mahalet Marhom", 303.0, 385.0, 650.5),
        ("Nawag", 262.83, 342.5, 579.25),
        ("Nefia", 291.67, 375.83, 658.08),
        ("Mahalet Menof", 253.17, 338.5, 569.33),
        ("Berma", 290.42, 387.92, 662.5),
        ("Basyoun", 313.75, 389.17, 645.33),
        ("Mashal and Kom Elnagar", 297.17, 363.33, 626.92),
        ("Kafr Elzayat", 296.92, 370.83, 613.58),
        ("Kotour", 293.17, 372.08, 639.67),
        ("Neshyl", 302.0, 392.5, 663.08),
        ("Segen Elcoom", 259.17, 330.83, 608.17),
        ("Elsanta", 263.25, 350.42, 601.17),
        ("Shenrak", 273.33, 334.17, 590.08),
        ("Zefta", 273.92, 355.42, 615.33),
        ("Elmahala Elkobra", 293.0, 369.17, 629.42),
        ("Saft Trab", 269.5, 342.5, 607.83)
    ]

    for i, (name, tss, bod, cod) in enumerate(gharbia_plants, 1):
        data_rows.append({
            "No": i,
            "Country": "Egypt",
            "WWTP": name,
            "TSS (mg/L)": tss,
            "BOD (mg/L)": bod,
            "COD (mg/L)": cod,
            "Reference (Author, Year, Journal name)": "Ramadan et al., 2017, Organic Chem Curr Res",
            "Data Year": "2016"
        })

    # 2. El-Behira Drains (Ashour et al., 2021)
    def format_range(min_val, max_val, avg_val):
        mid = (min_val + max_val) / 2
        return f"{mid} [{min_val}-{max_val}]"

    ashour_data = [
        ("Shobrakhit Drain", 33.75, 25.0, 45.0, 109.8, 86.0, 134.0, 52.03, 31.33, 85.5, 1.87, 0.96, 3.49, "3.1E+06", "2.0E+05", "1.1E+07", 7.44, 7.06, 7.67, 799, 541, 1018),
        ("Etay/Shobrakhit Drain", 33.75, 15.0, 55.0, 105.3, 88.0, 115.0, 20.01, 15.2, 22.77, 0.87, 0.59, 1.2, "1.1E+06", "2.0E+05", "2.4E+06", 7.35, 7.26, 7.45, 726, 573, 832),
        ("Etay/Edco Drain", 35.0, 15.0, 75.0, 103.3, 88.0, 121.0, 61.0, 24.78, 89.5, 1.17, 0.76, 1.48, "3.3E+05", "1.5E+04", "9.3E+05", 7.52, 7.22, 7.71, 897, 653, 1050)
    ]

    for name, b_avg, b_min, b_max, c_avg, c_min, c_max, n_avg, n_min, n_max, p_avg, p_min, p_max, fc_avg, fc_min, fc_max, ph_avg, ph_min, ph_max, tds_avg, tds_min, tds_max in ashour_data:
        # For F.C, we handle it as a range to be consistent
        fc_mid = (float(fc_min) + float(fc_max)) / 2
        data_rows.append({
            "No": len(data_rows) + 1,
            "Country": "Egypt",
            "WWTP": name,
            "BOD (mg/L)": format_range(b_min, b_max, b_avg),
            "COD (mg/L)": format_range(c_min, c_max, c_avg),
            "N-NO3 (mg/L)": format_range(n_min, n_max, n_avg),
            "T PO4-P (mg/L)": format_range(p_min, p_max, p_avg),
            "F.C Fecal Coliforms (CFU/100ml)": f"{fc_mid:.1E} [{fc_min}-{fc_max}]",
            "pH": format_range(ph_min, ph_max, ph_avg),
            "TDS (mg/L)": format_range(tds_min, tds_max, tds_avg),
            "Reference (Author, Year, Journal name)": "Ashour et al., 2021, Water Science",
            "Data Year": "2017"
        })

    # 3. Hawamdya WWTP (Elawwad et al., 2024)
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "Hawamdya",
        "Design capacity (m3/d)": 20000,
        "TSS (mg/L)": 500,
        "BOD (mg/L)": 500,
        "COD (mg/L)": 600,
        "Reference (Author, Year, Journal name)": "Elawwad et al., 2024, CSEE",
        "Data Year": "2024"
    })

    # 4. West Alexandria WWTP and El-Kassarein EWTP (El-Bestawy, 2008)
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "El-Kassarein (EWTP)",
        "TSS (mg/L)": 184,
        "BOD (mg/L)": 155,
        "COD (mg/L)": 380,
        "TDS (mg/L)": 1250,
        "Reference (Author, Year, Journal name)": "El-Bestawy, 2008, J Ind Microbiol Biotechnol",
        "Data Year": ""
    })
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "West Alexandria (WWTP)",
        "TSS (mg/L)": 435,
        "BOD (mg/L)": 280,
        "COD (mg/L)": 519,
        "TDS (mg/L)": 1609,
        "Weight (%)": "80 [industrial]",
        "Reference (Author, Year, Journal name)": "El-Bestawy, 2008, J Ind Microbiol Biotechnol",
        "Data Year": ""
    })

    # 5. Bahr El-Baqar (Abd-Elaty et al., 2021)
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "Bahr El-Baqar",
        "BOD (mg/L)": 82.50,
        "COD (mg/L)": 112.5,
        "TDS (mg/L)": 2000,
        "Reference (Author, Year, Journal name)": "Abd-Elaty et al., 2021, Natural Hazards",
        "Data Year": ""
    })

    # 6. Zenin STP (Badawy et al., 2023)
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "Zenin",
        "Volume generated (m3/d)": 400000,
        "Reference (Author, Year, Journal name)": "Badawy et al., 2023, Scientific Reports",
        "Data Year": ""
    })

    # 7. Meet Abo El-koum (Ayoub, 2021)
    data_rows.append({
        "No": len(data_rows) + 1,
        "Country": "Egypt",
        "WWTP": "Meet Abo El-koum",
        "Design capacity (m3/d)": 10000,
        "Reference (Author, Year, Journal name)": "Ayoub, 2021, Journal of Ecological Engineering",
        "Data Year": "2019-2020"
    })

    df = pd.DataFrame(data_rows, columns=columns)
    df = df.replace({None: "", np.nan: ""})

    output_file = "Egypt_WWTP_Data.xlsx"
    df.to_excel(output_file, index=False, sheet_name="Egypt")
    return output_file

if __name__ == "__main__":
    path = generate_data()
    print(f"Generated {path}")
