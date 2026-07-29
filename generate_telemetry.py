"""
Industrial Equipment Predictive Maintenance & Health Monitoring Data Generator
--------------------------------------------------------------------------------
Author: Antigravity AI (Lead Industrial Data Engineer & Power BI Architect)
Description: Generates high-frequency physics-inspired synthetic telemetry data, 
             asset metadata, historical maintenance logs, and calendar dimensions
             for Power BI predictive maintenance analytics.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_industrial_datasets():
    print("=== Initializing Industrial Telemetry Data Generator ===")
    np.random.seed(42)  # Ensure reproducible realistic datasets

    # ---------------------------------------------------------
    # 1. GENERATE DIM_EQUIPMENT
    # ---------------------------------------------------------
    equipment_data = [
        # Centrifugal Pumps (Zone A & B)
        {"Equipment_ID": "PUMP-101", "Equipment_Name": "Main Feed Pump A", "Category": "Centrifugal Pump", "Model": "CP-X500", "Plant_Zone": "Zone A - Processing", "Install_Date": "2021-03-15", "Criticality_Rating": "High", "Max_RPM_Rating": 3600},
        {"Equipment_ID": "PUMP-102", "Equipment_Name": "Main Feed Pump B", "Category": "Centrifugal Pump", "Model": "CP-X500", "Plant_Zone": "Zone A - Processing", "Install_Date": "2021-03-15", "Criticality_Rating": "High", "Max_RPM_Rating": 3600},
        {"Equipment_ID": "PUMP-103", "Equipment_Name": "Coolant Recirc Pump", "Category": "Centrifugal Pump", "Model": "CP-Lite", "Plant_Zone": "Zone B - Utilities", "Install_Date": "2022-01-10", "Criticality_Rating": "Medium", "Max_RPM_Rating": 2400},
        {"Equipment_ID": "PUMP-104", "Equipment_Name": "Chemical Transfer Pump", "Category": "Centrifugal Pump", "Model": "CP-ChemPro", "Plant_Zone": "Zone B - Utilities", "Install_Date": "2020-08-20", "Criticality_Rating": "Critical", "Max_RPM_Rating": 3000},
        {"Equipment_ID": "PUMP-105", "Equipment_Name": "Slurry Transfer Pump", "Category": "Centrifugal Pump", "Model": "CP-Heavy", "Plant_Zone": "Zone A - Processing", "Install_Date": "2019-11-05", "Criticality_Rating": "Critical", "Max_RPM_Rating": 1800},
        
        # Electric Motors (Zone C & D)
        {"Equipment_ID": "MTR-201", "Equipment_Name": "Extruder Drive Motor 1", "Category": "Electric Motor", "Model": "EM-V800", "Plant_Zone": "Zone C - Manufacturing", "Install_Date": "2020-05-12", "Criticality_Rating": "Critical", "Max_RPM_Rating": 1750},
        {"Equipment_ID": "MTR-202", "Equipment_Name": "Extruder Drive Motor 2", "Category": "Electric Motor", "Model": "EM-V800", "Plant_Zone": "Zone C - Manufacturing", "Install_Date": "2020-05-12", "Criticality_Rating": "Critical", "Max_RPM_Rating": 1750},
        {"Equipment_ID": "MTR-203", "Equipment_Name": "Conveyor Drive Motor", "Category": "Electric Motor", "Model": "EM-Standard", "Plant_Zone": "Zone D - Packaging", "Install_Date": "2022-06-01", "Criticality_Rating": "Medium", "Max_RPM_Rating": 1200},
        {"Equipment_ID": "MTR-204", "Equipment_Name": "Compressor Motor A", "Category": "Electric Motor", "Model": "EM-Turbo", "Plant_Zone": "Zone C - Manufacturing", "Install_Date": "2021-11-18", "Criticality_Rating": "High", "Max_RPM_Rating": 3500},
        {"Equipment_ID": "MTR-205", "Equipment_Name": "Blower Fan Motor", "Category": "Electric Motor", "Model": "EM-AirMax", "Plant_Zone": "Zone D - Packaging", "Install_Date": "2023-02-14", "Criticality_Rating": "Low", "Max_RPM_Rating": 1500},
        
        # Industrial Pipelines (Zone E & F)
        {"Equipment_ID": "PIPE-301", "Equipment_Name": "High Pressure Steam Line", "Category": "Industrial Pipeline", "Model": "PL-Steel-8in", "Plant_Zone": "Zone E - Thermal Plant", "Install_Date": "2018-04-10", "Criticality_Rating": "Critical", "Max_RPM_Rating": 0},
        {"Equipment_ID": "PIPE-302", "Equipment_Name": "Hydraulic Main Supply", "Category": "Industrial Pipeline", "Model": "PL-Flex-4in", "Plant_Zone": "Zone F - Assembly Line", "Install_Date": "2021-09-30", "Criticality_Rating": "High", "Max_RPM_Rating": 0},
        {"Equipment_ID": "PIPE-303", "Equipment_Name": "Cooling Water Line A", "Category": "Industrial Pipeline", "Model": "PL-PVC-12in", "Plant_Zone": "Zone E - Thermal Plant", "Install_Date": "2019-07-22", "Criticality_Rating": "Medium", "Max_RPM_Rating": 0},
        {"Equipment_ID": "PIPE-304", "Equipment_Name": "Gas Feed Pipe Alpha", "Category": "Industrial Pipeline", "Model": "PL-Alloy-6in", "Plant_Zone": "Zone F - Assembly Line", "Install_Date": "2020-01-15", "Criticality_Rating": "Critical", "Max_RPM_Rating": 0},
        {"Equipment_ID": "PIPE-305", "Equipment_Name": "Wastewater Discharge Pipe", "Category": "Industrial Pipeline", "Model": "PL-HDPE-10in", "Plant_Zone": "Zone E - Thermal Plant", "Install_Date": "2022-10-05", "Criticality_Rating": "Low", "Max_RPM_Rating": 0},
    ]
    dim_equipment = pd.DataFrame(equipment_data)

    # ---------------------------------------------------------
    # 2. GENERATE TIME-SERIES FACT_SENSOR_TELEMETRIES
    # ---------------------------------------------------------
    start_date = datetime(2025, 1, 1, 0, 0, 0)
    hours = 365 * 24  # 1 Full Year of Hourly Telemetry
    timestamps = [start_date + timedelta(hours=i) for i in range(hours)]
    
    telemetry_records = []
    maintenance_records = []
    log_id_counter = 1001

    print(f"Generating {hours} time-series steps for {len(dim_equipment)} assets...")
    
    for _, asset in dim_equipment.iterrows():
        eq_id = asset["Equipment_ID"]
        category = asset["Category"]
        zone = asset["Plant_Zone"]
        max_rpm = asset["Max_RPM_Rating"]
        
        # Base operational parameters per category
        if category == "Centrifugal Pump":
            base_vib, vib_std = 2.5, 0.4
            base_temp, temp_std = 55.0, 3.0
            base_press, press_std = 120.0, 5.0
            base_rpm, rpm_std = max_rpm * 0.85, 30.0
            base_amp, amp_std = 45.0, 2.5
        elif category == "Electric Motor":
            base_vib, vib_std = 1.8, 0.3
            base_temp, temp_std = 62.0, 4.0
            base_press, press_std = 0.0, 0.0  # N/A for motor
            base_rpm, rpm_std = max_rpm * 0.90, 25.0
            base_amp, amp_std = 65.0, 3.5
        else:  # Industrial Pipeline
            base_vib, vib_std = 0.8, 0.15
            base_temp, temp_std = 40.0, 2.0
            base_press, press_std = 250.0, 8.0
            base_rpm, rpm_std = 0.0, 0.0  # N/A for pipeline
            base_amp, amp_std = 0.0, 0.0  # N/A for pipeline

        # Track failure degradation state machine
        degradation_counter = 0
        in_degradation_phase = False
        degradation_target_hours = 0
        failure_mode = "Normal"

        for idx, ts in enumerate(timestamps):
            # Check if randomly initiating a degradation event (~2-3 failures per asset per year)
            if not in_degradation_phase and np.random.rand() < 0.00035:
                in_degradation_phase = True
                degradation_counter = 0
                degradation_target_hours = np.random.randint(48, 120)  # Failure builds over 2-5 days
                if category == "Centrifugal Pump":
                    failure_mode = np.random.choice(["Bearing Degradation", "Cavitation Overheat"])
                elif category == "Electric Motor":
                    failure_mode = np.random.choice(["Bearing Degradation", "Thermal Overload / Winding Short"])
                else:
                    failure_mode = np.random.choice(["Pipeline Micro-Leak", "Pressure Spike Breach"])

            # Baseline noise
            vib = max(0.1, np.random.normal(base_vib, vib_std))
            temp = max(15.0, np.random.normal(base_temp, temp_std))
            press = max(0.0, np.random.normal(base_press, press_std)) if base_press > 0 else 0.0
            rpm = max(0.0, np.random.normal(base_rpm, rpm_std)) if base_rpm > 0 else 0.0
            amp = max(0.0, np.random.normal(base_amp, amp_std)) if base_amp > 0 else 0.0
            
            anomaly_flag = 0
            current_failure_type = "Normal"

            # Apply physics-based anomaly progression during degradation phase
            if in_degradation_phase:
                degradation_counter += 1
                progress = degradation_counter / float(degradation_target_hours)
                
                if "Bearing Degradation" in failure_mode:
                    # Exponential increase in vibration & thermal dissipation
                    vib += (progress ** 2) * 6.5  # Pushes past ISO 10816 threshold (7.5 mm/s)
                    temp += progress * 32.0       # Pushes past 85°C limit
                    amp += progress * 15.0        # Extra drag force draws more current
                elif "Thermal Overload" in failure_mode:
                    temp += (progress ** 1.8) * 40.0  # Severe heat rise
                    amp += progress * 35.0             # Current spike
                    vib += progress * 2.5
                elif "Pipeline Micro-Leak" in failure_mode:
                    press -= progress * 85.0           # Significant pressure drop
                    vib += progress * 3.5              # Turbulence vibration
                elif "Cavitation" in failure_mode or "Breach" in failure_mode:
                    vib += progress * 5.0
                    press += np.sin(progress * np.pi * 4) * 40.0

                # Mark anomaly flag when exceeding standard safety bounds
                if vib > 7.5 or temp > 85.0 or (base_press > 0 and press < 60.0):
                    anomaly_flag = 1
                    current_failure_type = failure_mode

                # Reached failure event point -> Triggers Maintenance Event & Reset
                if degradation_counter >= degradation_target_hours:
                    in_degradation_phase = False
                    
                    # Record Maintenance Log Entry
                    downtime = float(np.random.randint(6, 36))
                    repair_cost = float(np.random.randint(1200, 8500))
                    maint_type = "Unplanned Repair" if np.random.rand() > 0.3 else "Predictive Overhaul"
                    
                    maintenance_records.append({
                        "Log_ID": f"LOG-{log_id_counter}",
                        "Equipment_ID": eq_id,
                        "Event_Date": ts.strftime("%Y-%m-%d"),
                        "Maintenance_Type": maint_type,
                        "Downtime_Hours": downtime,
                        "Repair_Cost_USD": repair_cost,
                        "Failure_Root_Cause": failure_mode,
                        "Technician_Notes": f"Replaced degraded components following telemetry alert ({failure_mode})."
                    })
                    log_id_counter += 1

            telemetry_records.append({
                "Telemetry_ID": len(telemetry_records) + 1,
                "Timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                "Date": ts.strftime("%Y-%m-%d"),
                "Equipment_ID": eq_id,
                "Plant_Zone": zone,
                "Vibration_mm_s": round(vib, 2),
                "Temperature_C": round(temp, 2),
                "Pressure_PSI": round(press, 2),
                "Operational_RPM": round(rpm, 1),
                "Current_Amperes": round(amp, 2),
                "Anomaly_Flag": anomaly_flag,
                "Failure_Type": current_failure_type
            })

    fact_sensor_telemetries = pd.DataFrame(telemetry_records)
    dim_maintenance_logs = pd.DataFrame(maintenance_records)

    # ---------------------------------------------------------
    # 3. GENERATE DIM_CALENDAR
    # ---------------------------------------------------------
    date_range = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
    calendar_records = []
    for d in date_range:
        calendar_records.append({
            "Date": d.strftime("%Y-%m-%d"),
            "Year": d.year,
            "Quarter": f"Q{d.quarter}",
            "Month": d.month,
            "MonthName": d.strftime("%B"),
            "MonthShort": d.strftime("%b"),
            "Day": d.day,
            "DayOfWeek": d.strftime("%A"),
            "WeekOfYear": int(d.strftime("%U")) + 1,
            "IsWorkingDay": 1 if d.weekday() < 5 else 0
        })
    dim_calendar = pd.DataFrame(calendar_records)

    # ---------------------------------------------------------
    # 4. SAVE DATASETS TO CSV
    # ---------------------------------------------------------
    output_dir = "."
    print("\nExporting production CSV datasets...")
    
    fact_sensor_telemetries.to_csv(f"{output_dir}/fact_sensor_telemetries.csv", index=False)
    dim_equipment.to_csv(f"{output_dir}/dim_equipment.csv", index=False)
    dim_maintenance_logs.to_csv(f"{output_dir}/dim_maintenance_logs.csv", index=False)
    dim_calendar.to_csv(f"{output_dir}/dim_calendar.csv", index=False)

    print("All 4 datasets generated successfully!")
    print(f"   - Fact_Sensor_Telemetries: {len(fact_sensor_telemetries):,} rows")
    print(f"   - Dim_Equipment: {len(dim_equipment)} assets")
    print(f"   - Dim_Maintenance_Logs: {len(dim_maintenance_logs)} maintenance events")
    print(f"   - Dim_Calendar: {len(dim_calendar)} dates")

if __name__ == "__main__":
    generate_industrial_datasets()
