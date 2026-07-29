"""
Industrial Predictive Maintenance Web Dashboard Backend Server
----------------------------------------------------------------
Serves the 3-page executive Power BI web preview dashboard and APIs.
"""

import http.server
import socketserver
import json
import os
import pandas as pd
from urllib.parse import urlparse, parse_qs

PORT = 8050
DATA_DIR = os.path.dirname(os.path.abspath(__file__))

print("Loading CSV datasets for web dashboard backend...")
try:
    df_fact = pd.read_csv(os.path.join(DATA_DIR, "fact_sensor_telemetries.csv"))
    df_equip = pd.read_csv(os.path.join(DATA_DIR, "dim_equipment.csv"))
    df_maint = pd.read_csv(os.path.join(DATA_DIR, "dim_maintenance_logs.csv"))
    df_cal = pd.read_csv(os.path.join(DATA_DIR, "dim_calendar.csv"))
    print("Data successfully loaded!")
except Exception as e:
    print(f"Error loading CSV files: {e}")
    df_fact, df_equip, df_maint, df_cal = None, None, None, None


class DashboardRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Enable CORS and caching headers for smooth API delivery
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

    def do_GET(self):
        parsed_url = urlparse(self.path)
        path = parsed_url.path
        query = parse_qs(parsed_url.query)

        if path == "/api/data":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            # Calculate Overview Metrics
            total_assets = int(len(df_equip))
            total_fact_rows = int(len(df_fact))
            total_downtime_hrs = float(df_maint[df_maint["Maintenance_Type"] == "Unplanned Repair"]["Downtime_Hours"].sum())
            total_repair_cost = float(df_maint["Repair_Cost_USD"].sum())
            unplanned_cost = total_downtime_hrs * 500.0
            
            # Asset Health Classifications
            asset_health_list = []
            critical_cnt = 0
            warning_cnt = 0
            healthy_cnt = 0

            for _, eq in df_equip.iterrows():
                eq_id = eq["Equipment_ID"]
                eq_fact = df_fact[df_fact["Equipment_ID"] == eq_id]
                max_vib = float(eq_fact["Vibration_mm_s"].max()) if not eq_fact.empty else 0.0
                max_temp = float(eq_fact["Temperature_C"].max()) if not eq_fact.empty else 0.0
                avg_vib = float(eq_fact["Vibration_mm_s"].mean()) if not eq_fact.empty else 0.0
                avg_temp = float(eq_fact["Temperature_C"].mean()) if not eq_fact.empty else 0.0
                
                # Dynamic Health Score (0 - 100)
                vib_pen = 50 if max_vib > 7.5 else (25 if max_vib > 4.5 else 0)
                temp_pen = 50 if max_temp > 85.0 else (20 if max_temp > 75.0 else 0)
                score = max(0, 100 - vib_pen - temp_pen)

                if max_vib >= 7.5 or max_temp >= 85.0:
                    status = "Critical"
                    critical_cnt += 1
                elif max_vib >= 4.5 or max_temp >= 75.0:
                    status = "Warning"
                    warning_cnt += 1
                else:
                    status = "Healthy"
                    healthy_cnt += 1

                asset_health_list.append({
                    "Equipment_ID": eq_id,
                    "Equipment_Name": eq["Equipment_Name"],
                    "Category": eq["Category"],
                    "Plant_Zone": eq["Plant_Zone"],
                    "Max_Vibration": round(max_vib, 2),
                    "Max_Temperature": round(max_temp, 2),
                    "Avg_Vibration": round(avg_vib, 2),
                    "Avg_Temperature": round(avg_temp, 2),
                    "Health_Score": score,
                    "Status": status
                })

            # Sort assets by lowest health score (Top High-Risk Assets)
            top_high_risk = sorted(asset_health_list, key=lambda x: x["Health_Score"])[:5]

            # Zone Risk Breakdown
            zone_scores = {}
            for item in asset_health_list:
                z = item["Plant_Zone"]
                if z not in zone_scores:
                    zone_scores[z] = []
                zone_scores[z].append(item["Health_Score"])
            zone_summary = [{"Zone": z, "Avg_Health": round(sum(scores)/len(scores), 1)} for z, scores in zone_scores.items()]

            # MTBF & MTTR
            unplanned_failures = int(len(df_maint[df_maint["Maintenance_Type"] == "Unplanned Repair"]))
            mtbf = round(total_fact_rows / unplanned_failures, 1) if unplanned_failures > 0 else total_fact_rows
            mttr = round(total_downtime_hrs / unplanned_failures, 1) if unplanned_failures > 0 else 0.0
            availability = round(((total_fact_rows - total_downtime_hrs) / total_fact_rows) * 100, 2)

            # Pareto Root Cause Analysis
            pareto_data = df_maint.groupby("Failure_Root_Cause").agg(
                Downtime_Hours=("Downtime_Hours", "sum"),
                Cost_USD=("Repair_Cost_USD", "sum"),
                Count=("Log_ID", "count")
            ).reset_index().sort_values(by="Downtime_Hours", ascending=False)
            
            total_cause_downtime = pareto_data["Downtime_Hours"].sum()
            pareto_data["Cum_Downtime"] = pareto_data["Downtime_Hours"].cumsum()
            pareto_data["Cum_Percent"] = round((pareto_data["Cum_Downtime"] / total_cause_downtime) * 100, 1)

            payload = {
                "kpis": {
                    "total_assets": total_assets,
                    "critical_count": critical_cnt,
                    "warning_count": warning_cnt,
                    "healthy_count": healthy_cnt,
                    "availability_pct": availability,
                    "unplanned_downtime_hrs": round(total_downtime_hrs, 1),
                    "unplanned_downtime_cost": round(unplanned_cost, 2),
                    "total_repair_cost": round(total_repair_cost, 2),
                    "mtbf_hours": mtbf,
                    "mttr_hours": mttr,
                    "total_failures_ytd": unplanned_failures
                },
                "assets": asset_health_list,
                "top_high_risk": top_high_risk,
                "zone_summary": zone_summary,
                "pareto_causes": pareto_data.to_dict(orient="records"),
                "maintenance_logs": df_maint.to_dict(orient="records")
            }

            self.wfile.write(json.dumps(payload).encode("utf-8"))

        elif path == "/api/telemetry":
            eq_id = query.get("equipment_id", ["PUMP-101"])[0]
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            eq_data = df_fact[df_fact["Equipment_ID"] == eq_id].sort_values("Timestamp")
            
            # Sample down telemetry to ~200 points for crisp visual plotting performance
            step = max(1, len(eq_data) // 200)
            sampled_df = eq_data.iloc[::step]

            payload = {
                "equipment_id": eq_id,
                "timestamps": sampled_df["Timestamp"].tolist(),
                "vibration": sampled_df["Vibration_mm_s"].tolist(),
                "temperature": sampled_df["Temperature_C"].tolist(),
                "pressure": sampled_df["Pressure_PSI"].tolist(),
                "rpm": sampled_df["Operational_RPM"].tolist(),
                "current": sampled_df["Current_Amperes"].tolist(),
                "anomalies": sampled_df[sampled_df["Anomaly_Flag"] == 1][["Timestamp", "Vibration_mm_s", "Temperature_C", "Pressure_PSI", "Current_Amperes", "Failure_Type"]].to_dict(orient="records")
            }
            self.wfile.write(json.dumps(payload).encode("utf-8"))

        else:
            # Serve index.html or static files
            if path == "/" or path == "/index.html":
                self.path = "/index.html"
            super().do_GET()


if __name__ == "__main__":
    os.chdir(DATA_DIR)
    handler = DashboardRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Industrial Predictive Maintenance Web Dashboard running at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("Shutting down web server...")
