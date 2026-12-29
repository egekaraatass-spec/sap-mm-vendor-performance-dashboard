# SAP MM Vendor Performance & Risk Scoring Dashboard (Power BI)

End-to-end Business Intelligence and Procurement Analytics project simulating **SAP S/4HANA Materials Management (MM)** purchasing data to evaluate supplier performance, quality defects, price variance, and operational risk.

![Dashboard Preview](./dashboard_preview.png)

 Business Problem
Procurement teams need real-time visibility into vendor reliability to minimize production delays, reduce defect costs, and control price inflation. This dashboard consolidates PO delivery, quality inspection, and invoice pricing metrics into a single **Vendor Risk Score (0–100)**.

 Data Architecture (Star Schema)
* **Fact Table:** `Fact_PurchaseOrders` (PO line items, ordered/delivered/rejected quantities, planned vs. actual delivery dates, net vs. actual prices)
* **Dimension Tables:**
  * `Dim_Vendor` (`LIFNR`, `NAME1`, `ORT01`, `ZTERM`)
  * `Dim_Date` (Calendar hierarchy for time-intelligence filtering)

Key Metrics (DAX Measures)
All measures are centralized in a dedicated `_Measures` table:
* **Total Order Amount (`Toplam Siparis Tutari`)** – `SUMX` over delivered quantities and actual unit prices.
* **OTIF % (On-Time In-Full)** – Percentage of PO items delivered on or before the planned date (`EINDT`) with full quantity.
* **Average Delay (`Ort. Gecikme (Gun)`)** – Mean delivery delay in days.
* **PPM (`PPM (Hata Orani)`)** – Defective Parts Per Million based on rejected vs. delivered quantities.
* **Price Variance % (`Fiyat Sapma %`)** – Deviation between actual invoice price and PO net price (`NETPR`).
* **Vendor Score (`Tedarikci Skoru`)** – Weighted composite score: `40% OTIF + 30% Quality (PPM) + 30% Price Variance`.
* **Risk Segment (`Segment`)** – Dynamic classification: `A - Güvenilir (≥80)`, `B - İzlenmeli (60–79)`, `C - Kritik Risk (<60)`.

 Dashboard Visuals
* **Executive KPI Cards:** Instant snapshot of spend, OTIF %, average delay, PPM, and price variance.
* **Interactive Slicers:** Filter by Year, City (`ORT01`), and Payment Terms (`ZTERM`).
* **Vendor Risk Scatter Plot:** Delay vs. PPM bubble chart sized by order volume and conditionally colored by Vendor Score.
* **Vendor Scorecard Table:** Detailed ranking with conditional data bars for quick risk prioritization.

Tech Stack
* **Python:** Synthetic SAP MM dataset generation (`pandas`)
* **Power Query (M):** ETL, data cleaning, and schema unification
* **Power BI Desktop & DAX:** Star Schema data modeling, composite scoring, and interactive reporting
