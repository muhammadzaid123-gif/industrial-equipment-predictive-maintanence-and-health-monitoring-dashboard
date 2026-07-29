# Star Schema Data Model Specification
## Industrial Predictive Maintenance Analytics Engine

### 1. Data Model Architecture Overview

The relational architecture is designed strictly following **Star Schema (Kimball Methodology)** principles for high-performance Power BI VertiPaq tabular model storage. 

```
                          +--------------------+
                          |    Dim_Calendar    |
                          +--------------------+
                          | PK: Date           |
                          +--------------------+
                                   | (1)
                                   |
                                   | (N)
  +--------------------+  (1)  +-------------------------+  (N)  +-----------------------+
  |   Dim_Equipment    |-------| Fact_Sensor_Telemetries |-------| Dim_Maintenance_Logs  |
  +--------------------+       +-------------------------+       +-----------------------+
  | PK: Equipment_ID   |       | PK: Telemetry_ID        |       | PK: Log_ID            |
  +--------------------+       | FK: Equipment_ID        |       | FK: Equipment_ID      |
            |                  | FK: Date                |       | FK: Event_Date        |
            | (1)              +-------------------------+       +-----------------------+
            |                              | (N)
            +------------------------------+
```

---

### 2. Table Specifications & Schema Definitions

#### A. `Fact_Sensor_Telemetries` (Fact Table - High-Frequency IoT Sensor Logs)
* **Grain**: 1 row per equipment per hour (131,400 total rows for 15 assets over 365 days).
* **Storage Mode**: Import Mode (VertiPaq columnar compressed) or DirectQuery for live streaming IoT hubs.

| Column Name | Data Type | Key Type | Description / Constraint |
| :--- | :--- | :--- | :--- |
| `Telemetry_ID` | `BigInt` | Primary Key | Unique surrogate key for each log row |
| `Timestamp` | `DateTime` | Non-Key | Exact sensor timestamp (`YYYY-MM-DD HH:MM:SS`) |
| `Date` | `Date` | Foreign Key | Connects to `Dim_Calendar[Date]` |
| `Equipment_ID` | `VarChar(20)` | Foreign Key | Connects to `Dim_Equipment[Equipment_ID]` |
| `Plant_Zone` | `VarChar(50)` | Non-Key | Facility zone designation |
| `Vibration_mm_s` | `Decimal(5,2)`| Measure | RMS Vibration velocity (ISO 10816 limit: 7.5 mm/s) |
| `Temperature_C` | `Decimal(5,2)`| Measure | Bearing/Motor Operating Temperature (°C) |
| `Pressure_PSI` | `Decimal(6,2)`| Measure | Fluid/Hydraulic System Pressure (PSI) |
| `Operational_RPM`| `Decimal(6,1)`| Measure | Rotational Shaft Velocity (RPM) |
| `Current_Amperes`| `Decimal(5,2)`| Measure | Electrical Load Current (Amperes) |
| `Anomaly_Flag` | `Int` (0 or 1)| Metric | Binary indicator (1 = Exceeds Safety Thresholds) |
| `Failure_Type` | `VarChar(50)` | Attribute | Active anomaly classification mode |

---

#### B. `Dim_Equipment` (Dimension Table - Asset Metadata)
* **Grain**: 1 row per physical industrial asset (15 assets total).

| Column Name | Data Type | Key Type | Description / Constraint |
| :--- | :--- | :--- | :--- |
| `Equipment_ID` | `VarChar(20)` | Primary Key | Unique asset code (`PUMP-101`, `MTR-201`, etc.) |
| `Equipment_Name` | `VarChar(100)`| Attribute | Human-readable asset name |
| `Category` | `VarChar(50)` | Attribute | Category (`Centrifugal Pump`, `Electric Motor`, `Industrial Pipeline`) |
| `Model` | `VarChar(50)` | Attribute | OEM Model classification |
| `Plant_Zone` | `VarChar(50)` | Attribute | Geographic / Physical Location |
| `Install_Date` | `Date` | Attribute | Commissioning date |
| `Criticality_Rating`| `VarChar(20)`| Attribute | Asset criticality (`Critical`, `High`, `Medium`, `Low`) |
| `Max_RPM_Rating` | `Int` | Attribute | Manufacturer rated speed limit |

---

#### C. `Dim_Maintenance_Logs` (Dimension/Fact Table - Work Orders & Repair History)
* **Grain**: 1 row per maintenance servicing or repair event.

| Column Name | Data Type | Key Type | Description / Constraint |
| :--- | :--- | :--- | :--- |
| `Log_ID` | `VarChar(20)` | Primary Key | Unique work order ID (`LOG-1001`) |
| `Equipment_ID` | `VarChar(20)` | Foreign Key | Connects to `Dim_Equipment[Equipment_ID]` |
| `Event_Date` | `Date` | Foreign Key | Connects to `Dim_Calendar[Date]` |
| `Maintenance_Type`| `VarChar(50)`| Attribute | Event type (`Unplanned Repair`, `Predictive Overhaul`, `Preventative Servicing`) |
| `Downtime_Hours` | `Decimal(5,2)`| Metric | Asset offline time (Hours) |
| `Repair_Cost_USD` | `Decimal(10,2)`| Metric | Labor + Component repair expense ($) |
| `Failure_Root_Cause`| `VarChar(100)`| Attribute | Identified root cause (`Bearing Degradation`, `Thermal Overload`, etc.) |
| `Technician_Notes` | `VarChar(255)`| Attribute | Engineering notes |

---

#### D. `Dim_Calendar` (Dimension Table - Time Intelligence)
* **Grain**: 1 row per calendar day (365 rows per year).

| Column Name | Data Type | Key Type | Description |
| :--- | :--- | :--- | :--- |
| `Date` | `Date` | Primary Key | Calendar Date (`YYYY-MM-DD`) |
| `Year` | `Int` | Attribute | Calendar Year (`2025`) |
| `Quarter` | `VarChar(5)` | Attribute | Quarter label (`Q1`, `Q2`, `Q3`, `Q4`) |
| `Month` | `Int` | Attribute | Month number (1 - 12) |
| `MonthName` | `VarChar(20)` | Attribute | Full Month (`January`, `February`, etc.) |
| `MonthShort` | `VarChar(3)` | Attribute | Short Month (`Jan`, `Feb`, etc.) |
| `Day` | `Int` | Attribute | Day of Month (1 - 31) |
| `DayOfWeek` | `VarChar(15)` | Attribute | Day name (`Monday`, `Tuesday`, etc.) |
| `WeekOfYear` | `Int` | Attribute | ISO Week number |
| `IsWorkingDay` | `Int` | Attribute | Flag (1 = Mon-Fri, 0 = Sat-Sun) |

---

### 3. Relationships & Cardinality Specification

1. **`Dim_Equipment` $\rightarrow$ `Fact_Sensor_Telemetries`**:
   - **Primary Key**: `Dim_Equipment[Equipment_ID]`
   - **Foreign Key**: `Fact_Sensor_Telemetries[Equipment_ID]`
   - **Cardinality**: `1-to-Many (1:N)`
   - **Cross Filter Direction**: `Single (Dim_Equipment filters Fact_Sensor_Telemetries)`

2. **`Dim_Calendar` $\rightarrow$ `Fact_Sensor_Telemetries`**:
   - **Primary Key**: `Dim_Calendar[Date]`
   - **Foreign Key**: `Fact_Sensor_Telemetries[Date]`
   - **Cardinality**: `1-to-Many (1:N)`
   - **Cross Filter Direction**: `Single (Dim_Calendar filters Fact_Sensor_Telemetries)`

3. **`Dim_Equipment` $\rightarrow$ `Dim_Maintenance_Logs`**:
   - **Primary Key**: `Dim_Equipment[Equipment_ID]`
   - **Foreign Key**: `Dim_Maintenance_Logs[Equipment_ID]`
   - **Cardinality**: `1-to-Many (1:N)`
   - **Cross Filter Direction**: `Single`

4. **`Dim_Calendar` $\rightarrow$ `Dim_Maintenance_Logs`**:
   - **Primary Key**: `Dim_Calendar[Date]`
   - **Foreign Key**: `Dim_Maintenance_Logs[Event_Date]`
   - **Cardinality**: `1-to-Many (1:N)`
   - **Cross Filter Direction**: `Single`

---

### 4. SQL DDL Implementation Scripts (PostgreSQL / SQL Server)

```sql
-- Create Staging Database Schema
CREATE SCHEMA IF NOT EXISTS predictive_maintenance;

-- Dim_Equipment Table
CREATE TABLE predictive_maintenance.Dim_Equipment (
    Equipment_ID VARCHAR(20) PRIMARY KEY,
    Equipment_Name VARCHAR(100) NOT NULL,
    Category VARCHAR(50) NOT NULL,
    Model VARCHAR(50) NOT NULL,
    Plant_Zone VARCHAR(50) NOT NULL,
    Install_Date DATE NOT NULL,
    Criticality_Rating VARCHAR(20) CHECK (Criticality_Rating IN ('Low', 'Medium', 'High', 'Critical')),
    Max_RPM_Rating INT DEFAULT 0
);

-- Dim_Calendar Table
CREATE TABLE predictive_maintenance.Dim_Calendar (
    Date DATE PRIMARY KEY,
    Year INT NOT NULL,
    Quarter VARCHAR(5) NOT NULL,
    Month INT NOT NULL,
    MonthName VARCHAR(20) NOT NULL,
    MonthShort VARCHAR(3) NOT NULL,
    Day INT NOT NULL,
    DayOfWeek VARCHAR(15) NOT NULL,
    WeekOfYear INT NOT NULL,
    IsWorkingDay INT CHECK (IsWorkingDay IN (0, 1))
);

-- Dim_Maintenance_Logs Table
CREATE TABLE predictive_maintenance.Dim_Maintenance_Logs (
    Log_ID VARCHAR(20) PRIMARY KEY,
    Equipment_ID VARCHAR(20) REFERENCES predictive_maintenance.Dim_Equipment(Equipment_ID),
    Event_Date DATE REFERENCES predictive_maintenance.Dim_Calendar(Date),
    Maintenance_Type VARCHAR(50) NOT NULL,
    Downtime_Hours NUMERIC(5,2) NOT NULL,
    Repair_Cost_USD NUMERIC(10,2) NOT NULL,
    Failure_Root_Cause VARCHAR(100) NOT NULL,
    Technician_Notes VARCHAR(255)
);

-- Fact_Sensor_Telemetries Table
CREATE TABLE predictive_maintenance.Fact_Sensor_Telemetries (
    Telemetry_ID BIGINT PRIMARY KEY,
    Timestamp TIMESTAMP NOT NULL,
    Date DATE REFERENCES predictive_maintenance.Dim_Calendar(Date),
    Equipment_ID VARCHAR(20) REFERENCES predictive_maintenance.Dim_Equipment(Equipment_ID),
    Plant_Zone VARCHAR(50) NOT NULL,
    Vibration_mm_s NUMERIC(5,2) NOT NULL,
    Temperature_C NUMERIC(5,2) NOT NULL,
    Pressure_PSI NUMERIC(6,2) NOT NULL,
    Operational_RPM NUMERIC(6,1) NOT NULL,
    Current_Amperes NUMERIC(5,2) NOT NULL,
    Anomaly_Flag INT CHECK (Anomaly_Flag IN (0, 1)),
    Failure_Type VARCHAR(50) NOT NULL
);

-- Optimization Indexes for Power BI DirectQuery / SQL Queries
CREATE INDEX idx_telemetry_eq_date ON predictive_maintenance.Fact_Sensor_Telemetries (Equipment_ID, Date);
CREATE INDEX idx_telemetry_timestamp ON predictive_maintenance.Fact_Sensor_Telemetries (Timestamp);
CREATE INDEX idx_maintenance_eq_date ON predictive_maintenance.Dim_Maintenance_Logs (Equipment_ID, Event_Date);
```
