# Power BI Dashboard UI/UX & Wireframe Blueprint
## Industrial Equipment Predictive Maintenance & Health Monitoring

---

### 1. Visual Design System & Aesthetics Guidelines

To achieve a modern, high-impact enterprise visual presentation, apply the following design parameters across all Power BI report pages:

* **Canvas Setup**: 16:9 Custom Widescreen (`1920 x 1080 px` resolution)
* **Color Theme Palette (Modern Dark Industrial Theme)**:
  * **Canvas Background**: Deep Slate Black (`#0F172A`)
  * **Card Container Background**: Dark Steel (`#1E293B`) with 4px border radius & subtle drop shadows
  * **Primary Accent / Dynamic Text**: Crisp White (`#F8FAFC`) & Cool Grey (`#94A3B8`)
  * **Critical Alert Status**: Neon Coral Red (`#EF4444`)
  * **Warning Alert Status**: Amber Gold (`#F59E0B`)
  * **Healthy Operational Status**: Emerald Green (`#10B981`)
  * **Telemetry Metric Colors**: Electric Blue (`#3B82F6`) for Vibration, Flame Amber (`#F97316`) for Temp, Cyan (`#06B6D4`) for Pressure.
* **Typography**: Segoe UI / Inter (Bold headers 18-24pt, KPI numbers 32-40pt bold, data labels 10-12pt).

---

### 2. Page-by-Page Page Layout Blueprint

```
+---------------------------------------------------------------------------------------------------+
| PAGE 1: EXECUTIVE FLEET OVERVIEW                                                                  |
+---------------------------------------------------------------------------------------------------+
| [HEADER BAR] Plant Health Operations Dashboard  |  Slicers: [Plant Zone v] [Category v] [Date v]  |
+---------------------------------------------------------------------------------------------------+
| [KPI 1: Fleet Availability] | [KPI 2: Active Alerts] | [KPI 3: Downtime Loss] | [KPI 4: Fleet MTBF]   |
|         98.2%               |      3 Critical        |        $48,500         |       425 Hrs         |
+-----------------------------+------------------------+------------------------+-------------------+
| [VISUAL 1: Fleet Status]    | [VISUAL 2: Zone Health Risk Heatmap]                              |
| Donut Chart:                | Matrix Visual: Plant Zone vs Health Index                         |
|  - Healthy (10)             |  - Zone A Processing :  Score 72.4 (Warning)                    |
|  - Warning (3)              |  - Zone C Manufacturing: Score 54.0 (Critical)                   |
|  - Critical (2)             |  - Zone E Thermal     :  Score 98.0 (Healthy)                    |
+-----------------------------+---------------------------------------------------------------------+
| [VISUAL 3: Top 5 High-Risk Assets Needing Immediate Action] (Table Visual)                         |
| Equipment ID | Name                | Category         | Zone   | Max Vib  | Max Temp | Health Status |
| PUMP-105     | Slurry Transfer     | Centrifugal Pump | Zone A | 8.84 mm/s| 88.2 °C  | 🔴 Critical   |
| MTR-202      | Extruder Motor 2    | Electric Motor   | Zone C | 9.12 mm/s| 91.5 °C  | 🔴 Critical   |
+---------------------------------------------------------------------------------------------------+
```

#### Detailed Page 1 Specs:
1. **Top Navigation Ribbon**: Title text `Industrial Fleet Health & Reliability Overview` + Slicer panel (Dropdown style).
2. **KPI Card Ribbon**:
   - `Card 1`: Measure `[Fleet Operational Availability %]` (Target > 95%).
   - `Card 2`: Measure `[Critical Assets Count]` with conditional red glow.
   - `Card 3`: Measure `[Estimated Unplanned Downtime Cost]` formatted as Currency.
   - `Card 4`: Measure `[MTBF (Mean Time Between Failures)]` formatted as `#,##0 Hrs`.
3. **Visual 1 (Donut Chart)**: Legend = `[Equipment Health Status]`, Values = `[Total Assets]`. Colors mapped via conditional formatting (`Critical` = Red, `Warning` = Amber, `Healthy` = Green).
4. **Visual 2 (Zone Risk Heatmap / Bar Chart)**: Axis = `[Plant_Zone]`, Values = `[Asset Health Index]`. Conditional color gradient (Red for low score, Green for high score).
5. **Visual 3 (Actionable Risk Table)**:
   - Columns: `Dim_Equipment[Equipment_ID]`, `Dim_Equipment[Equipment_Name]`, `[Avg Vibration (mm/s)]`, `[Avg Temperature (°C)]`, `[Equipment Status Indicator]`.
   - Top N Filter: Top 5 by Lowest `[Asset Health Index]`.

---

```
+---------------------------------------------------------------------------------------------------+
| PAGE 2: EQUIPMENT DEEP-DIVE & TELEMETRY ANALYSIS                                                   |
+---------------------------------------------------------------------------------------------------+
| [HEADER BAR] Asset Sensor Telemetry & Diagnostics | Slicer: [ Select Equipment ID: PUMP-105 v ]    |
+---------------------------------------------------------------------------------------------------+
| [METADATA CARD] Asset: Slurry Transfer Pump | Zone: Zone A | Model: CP-Heavy | Installed: Nov 2019  |
+---------------------------------------------------------------------------------------------------+
| [CONTROL CHART 1: Vibration Velocity (mm/s) over Time]                                            |
| Line Chart: X-Axis = Timestamp | Y-Axis = Vibration_mm_s                                         |
| --- Constant Line / Threshold Line = 7.5 mm/s (ISO 10816 Limit) [Red Dash]                        |
| --- Constant Line / Threshold Line = 4.5 mm/s (Warning Limit) [Amber Dash]                       |
+---------------------------------------------------------------------------------------------------+
| [CONTROL CHART 2: Thermal Operating Temperature (°C) over Time]                                   |
| Line Chart: X-Axis = Timestamp | Y-Axis = Temperature_C                                           |
| --- Threshold Line = 85.0 °C (Critical Heat Ceiling) [Red Dash]                                  |
+---------------------------------------------------------------------------------------------------+
| [VISUAL 3: Multi-Parameter Correlation]    | [VISUAL 4: Sensor Anomaly Event Log Table]          |
| Scatter Plot: X = Vibration, Y = Temp,      | Timestamp | Vib | Temp | Press | Amps | Anomaly Type |
| Size = Current_Amperes                      | 2025-06-12| 8.4 | 87.2 | 115.0 | 58.2 | Bearing Deg. |
+---------------------------------------------------------------------------------------------------+
```

#### Detailed Page 2 Specs:
1. **Equipment Single-Select Slicer**: Dropdown slicer for `Dim_Equipment[Equipment_ID]` (enables cross-filtering all page visuals for 1 asset).
2. **Asset Metadata Header Card**: Dynamic card displaying Asset Name, Category, Zone, Rated RPM, and Commissioning Date.
3. **Control Chart 1 (ISO 10816 Vibration Analysis)**:
   - Visual Type: Line Chart.
   - X-Axis: `Fact_Sensor_Telemetries[Timestamp]`.
   - Y-Axis: `Fact_Sensor_Telemetries[Vibration_mm_s]`.
   - Analytics Tab: Add Reference Line `Fixed Value = 7.5` (Red, Dashed, Label: `ISO 10816 Upper Threshold`). Add Reference Line `Fixed Value = 4.5` (Amber, Dashed, Label: `Warning Boundary`).
4. **Control Chart 2 (Temperature Drift & Overheat Analysis)**:
   - Visual Type: Line Chart.
   - X-Axis: `Fact_Sensor_Telemetries[Timestamp]`.
   - Y-Axis: `Fact_Sensor_Telemetries[Temperature_C]`.
   - Analytics Tab: Add Reference Line `Fixed Value = 85.0` (Red, Dashed, Label: `Thermal Limit 85°C`).
5. **Scatter Plot Correlation**:
   - X-Axis: `Vibration_mm_s`, Y-Axis: `Temperature_C`, Size: `Current_Amperes`, Legend: `Failure_Type`. Helps engineers detect mechanical friction leading to electrical overcurrent.

---

```
+---------------------------------------------------------------------------------------------------+
| PAGE 3: FAILURE PREDICTION & MAINTENANCE SCHEDULE                                                 |
+---------------------------------------------------------------------------------------------------+
| [HEADER BAR] Predictive Maintenance & Root Cause Analysis | Slicer: [ Date Range: 2025 YTD v ]    |
+---------------------------------------------------------------------------------------------------+
| [KPI 1: Failures YTD]  | [KPI 2: Total Downtime] | [KPI 3: Repair Costs]  | [KPI 4: MTTR]            |
|       36 Events        |       642.0 Hours       |       $142,800         |    17.8 Hours/Failure    |
+------------------------+-------------------------+------------------------+-----------------------+
| [VISUAL 1: Pareto Chart - Failure Root Causes]    | [VISUAL 2: Maintenance Cost Trend]            |
| Combined Column & Line Chart:                     | Stacked Area Chart:                           |
|  - Columns: Downtime Hours per Failure Cause      |  - Unplanned Repair Costs vs                  |
|  - Line: Cumulative % Breakdown (80/20 Rule)      |  - Predictive Overhaul Costs                  |
+---------------------------------------------------+-----------------------------------------------+
| [VISUAL 3: Proactive Servicing Schedule & Work Order Matrix] (Matrix Visual)                      |
| Equipment ID | Failure Root Cause | Last Maint Date | Downtime (Hrs) | Cost ($) | Priority Rank   |
| PUMP-105     | Bearing Deg.       | 2025-08-14      | 32.0           | $7,200   | P1 - High Risk  |
| MTR-202      | Thermal Overload   | 2025-09-02      | 28.5           | $6,500   | P1 - High Risk  |
| PIPE-301     | Micro-Leak         | 2025-10-18      | 14.0           | $3,100   | P2 - Medium     |
+---------------------------------------------------------------------------------------------------+
```

#### Detailed Page 3 Specs:
1. **KPI Summary Cards**:
   - `Failures YTD`: DAX Measure `[Failures YTD]`.
   - `Total Downtime Hours`: DAX Measure `[Total Unplanned Downtime Hours]`.
   - `Cumulative Maintenance Cost`: DAX Measure `[Cumulative Maintenance Cost]`.
   - `MTTR`: DAX Measure `[MTTR (Mean Time To Repair)]`.
2. **Visual 1 (Pareto Analysis - Root Cause Breakdown)**:
   - Line & Clustered Column Chart.
   - Shared Axis: `Dim_Maintenance_Logs[Failure_Root_Cause]`.
   - Column Values: `[Total Downtime Hours (All)]`.
   - Line Values: Pareto Cumulative % calculation. Demonstrates to engineering leadership that ~80% of facility downtime originates from Bearing Degradation and Thermal Overload.
3. **Visual 2 (Maintenance ROI Trend)**:
   - Area Chart: X-Axis = `Dim_Calendar[MonthName]`, Y-Axis = `[Cumulative Maintenance Cost]`, Legend = `Dim_Maintenance_Logs[Maintenance_Type]`.
   - Visualizes cost savings achieved when switching from Unplanned Repairs to Predictive Overhauls.
4. **Visual 3 (Proactive Servicing Work Order Schedule)**:
   - Matrix Visual: Grouped by `Equipment_ID` and `Failure_Root_Cause`. Shows total downtime, repair costs, and technician notes for proactive work order planning.

---

### 3. Power BI Interactivity & Tooltip Strategy

1. **Custom Report Page Tooltips**:
   - Create a hover tooltip page `Tooltip_Asset_Summary` (Size: 320 x 240 px).
   - When hovering over an asset in Page 1 or Page 3, displays miniature sparkline charts of its recent 30-day vibration trend and last service technician note.
2. **Cross-Filtering & Sync Slicers**:
   - Enable `Sync Slicers` for `Plant_Zone` and `Date` across all 3 pages.
   - Configure Drill-Through from Page 1 (Fleet Overview) directly to Page 2 (Equipment Deep-Dive) passing the selected `Equipment_ID`.
