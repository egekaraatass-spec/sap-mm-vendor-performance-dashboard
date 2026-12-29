import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# 1. LFA1 - Tedarikçi Ana Verisi (50 Tedarikçi)
n_vendors = 50
vendors = []
risk_profiles = ['A_Guvenilir'] * 25 + ['B_Orta'] * 15 + ['C_Riskli'] * 10
random.shuffle(risk_profiles)

cities = ['İstanbul', 'Bursa', 'Kocaeli', 'İzmir', 'Ankara', 'Gaziantep', 'Manisa', 'Konya']
payment_terms = ['Z030', 'Z045', 'Z060', 'Z090']

for i in range(1, n_vendors + 1):
    lifnr = f"1000{str(i).zfill(2)}"
    vendors.append({
        'LIFNR': lifnr,
        'NAME1': f"Tedarikci_{i}_{random.choice(cities)}",
        'ORT01': random.choice(cities),
        'ZTERM': random.choice(payment_terms),
        'RISK_PROFILE': risk_profiles[i - 1]
    })

# 2. EKKO (Başlık), EKPO (Kalem), EKES (Teyit/Teslimat)
ekko_rows = []
ekpo_rows = []
ekes_rows = []

start_date = datetime(2025, 1, 1)
materials = [f"MAT-{str(m).zfill(4)}" for m in range(1, 31)]

for po_idx in range(1, 1001):
    ebeln = f"4500{str(po_idx).zfill(6)}"
    vendor = random.choice(vendors)
    bedat = start_date + timedelta(days=random.randint(0, 700))

    ekko_rows.append({
        'EBELN': ebeln,
        'BUKRS': '1000',
        'BSTYP': 'F',
        'LIFNR': vendor['LIFNR'],
        'BEDAT': bedat.strftime('%Y-%m-%d'),
        'WAERS': 'TRY',
        'ZTERM': vendor['ZTERM']
    })

    n_items = random.randint(1, 3)
    for item_idx in range(1, n_items + 1):
        ebelp = f"{str(item_idx * 10).zfill(5)}"
        matnr = random.choice(materials)
        menge = random.randint(50, 500)
        netpr = round(random.uniform(100, 1500), 2)
        lead_time_plan = random.randint(7, 21)
        eindt = bedat + timedelta(days=lead_time_plan)

        profile = vendor['RISK_PROFILE']
        if profile == 'A_Guvenilir':
            delay_days = random.choices([0, -1, 1, 2], weights=[60, 20, 15, 5])[0]
            qty_ratio = random.choices([1.0, 0.98], weights=[92, 8])[0]
            defect_rate = random.uniform(0.000, 0.005)
            price_var = random.uniform(-0.01, 0.01)
        elif profile == 'B_Orta':
            delay_days = random.choices([0, 2, 4, 7], weights=[40, 30, 20, 10])[0]
            qty_ratio = random.choices([1.0, 0.92, 0.85], weights=[70, 20, 10])[0]
            defect_rate = random.uniform(0.005, 0.025)
            price_var = random.uniform(-0.02, 0.04)
        else:  # C_Riskli
            delay_days = random.choices([0, 5, 10, 18], weights=[20, 30, 30, 20])[0]
            qty_ratio = random.choices([1.0, 0.80, 0.65], weights=[40, 35, 25])[0]
            defect_rate = random.uniform(0.02, 0.07)
            price_var = random.uniform(0.00, 0.12)

        actual_price = round(netpr * (1 + price_var), 2)
        actual_date = eindt + timedelta(days=delay_days)
        delivered_qty = int(round(menge * qty_ratio))
        rejected_qty = int(round(delivered_qty * defect_rate))

        ekpo_rows.append({
            'EBELN': ebeln,
            'EBELP': ebelp,
            'MATNR': matnr,
            'MENGE': menge,
            'NETPR': netpr,
            'ACTUAL_PRICE': actual_price,
            'EINDT': eindt.strftime('%Y-%m-%d')
        })

        ekes_rows.append({
            'EBELN': ebeln,
            'EBELP': ebelp,
            'ETENS': '0001',
            'EINDT_ACTUAL': actual_date.strftime('%Y-%m-%d'),
            'MENGE_DELIVERED': delivered_qty,
            'MENGE_REJECTED': rejected_qty
        })

def write_csv(filename, fieldnames, rows):
    with open(filename, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

# CSV olarak dışa aktarma
lfa1_clean = [{k: v for k, v in row.items() if k != 'RISK_PROFILE'} for row in vendors]
write_csv('SAP_LFA1_Vendors.csv', ['LIFNR', 'NAME1', 'ORT01', 'ZTERM'], lfa1_clean)
write_csv('SAP_EKKO_Header.csv', ['EBELN', 'BUKRS', 'BSTYP', 'LIFNR', 'BEDAT', 'WAERS', 'ZTERM'], ekko_rows)
write_csv('SAP_EKPO_Items.csv', ['EBELN', 'EBELP', 'MATNR', 'MENGE', 'NETPR', 'ACTUAL_PRICE', 'EINDT'], ekpo_rows)
write_csv('SAP_EKES_Delivery.csv', ['EBELN', 'EBELP', 'ETENS', 'EINDT_ACTUAL', 'MENGE_DELIVERED', 'MENGE_REJECTED'], ekes_rows)

print("Veriler basariyla uretildi: SAP_LFA1_Vendors.csv, SAP_EKKO_Header.csv, SAP_EKPO_Items.csv, SAP_EKES_Delivery.csv")

