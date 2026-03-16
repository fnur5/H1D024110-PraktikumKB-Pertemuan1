import datetime
import math

# Struktur Data
cuaca_harian = [
    {"hari": "Senin", "suhu": 27, "kelembaban": 70},
    {"hari": "Selasa", "suhu": 30, "kelembaban": 60},
    {"hari": "Rabu", "suhu": 26, "kelembaban": 80},
    {"hari": "Kamis", "suhu": 28, "kelembaban": 67}
]

hari_ini = datetime.date.today().strftime("%A") # Library datetime
print("KALKULATOR CUACA HARIAN")
print("=" * 30)
print(f"Hari ini: {hari_ini.upper()}")

i = 0
while i < len(cuaca_harian):
    data = cuaca_harian[i]
    suhu = data["suhu"]
    
    if suhu > 32:
        kondisi = "Panas Terik"
    elif suhu > 28:
        kondisi = "Hangat"
    elif suhu > 25:
        kondisi = "Sedang"
    else:
        kondisi = "Dingin"
    
    # Library math
    indeks_kenyamanan = math.floor((100 - data["kelembaban"]) / 2)
    print(f"{data['hari']}: Suhu {suhu}°C, Kelembaban {data['kelembaban']}%, Kondisi: {kondisi}, Kenyamanan: {indeks_kenyamanan}/100")
    
    i += 1

print("\nRATA-RATA MINGGUAN:")
total_suhu = 0
for data in cuaca_harian:
    total_suhu += data["suhu"]
rata_suhu = total_suhu / len(cuaca_harian)
print(f"Rata-rata suhu: {rata_suhu:.1f}°C")
if rata_suhu > 28:
    print("Minggu ini cenderung panas!")
