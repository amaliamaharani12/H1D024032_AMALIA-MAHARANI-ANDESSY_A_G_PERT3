import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan     = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga_per_item = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_per_item')
profit         = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')

stok_makanan = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

barang_terjual['rendah']  = fuzz.trimf(barang_terjual.universe, [0,  0,  50])
barang_terjual['sedang']  = fuzz.trimf(barang_terjual.universe, [20, 50, 80])
barang_terjual['tinggi']  = fuzz.trimf(barang_terjual.universe, [50, 100, 100])

permintaan['rendah']  = fuzz.trimf(permintaan.universe, [0,   0,   150])
permintaan['sedang']  = fuzz.trimf(permintaan.universe, [50,  150, 250])
permintaan['tinggi']  = fuzz.trimf(permintaan.universe, [150, 300, 300])

harga_per_item['murah']   = fuzz.trimf(harga_per_item.universe, [0,      0,      50000])
harga_per_item['sedang']  = fuzz.trimf(harga_per_item.universe, [20000,  50000,  80000])
harga_per_item['mahal']   = fuzz.trimf(harga_per_item.universe, [50000,  100000, 100000])

profit['rendah']  = fuzz.trimf(profit.universe, [0,       0,       2000000])
profit['sedang']  = fuzz.trimf(profit.universe, [500000,  2000000, 3500000])
profit['tinggi']  = fuzz.trimf(profit.universe, [2000000, 4000000, 4000000])

stok_makanan['sedang']  = fuzz.trimf(stok_makanan.universe, [0,   500, 800])
stok_makanan['banyak']  = fuzz.trimf(stok_makanan.universe, [500, 1000, 1000])

rules = [
    ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['tinggi'],
              stok_makanan['banyak']),

    ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['sedang'],
              stok_makanan['sedang']),

    ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga_per_item['murah'] & profit['sedang'],
              stok_makanan['sedang']),

    ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['sedang'],
              stok_makanan['sedang']),

    ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['tinggi'],
              stok_makanan['banyak']),

    ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga_per_item['sedang'] & profit['sedang'],
              stok_makanan['sedang']),
]

sistem   = ctrl.ControlSystem(rules)
simulasi = ctrl.ControlSystemSimulation(sistem)

simulasi.input['barang_terjual'] = 80
simulasi.input['permintaan']     = 255
simulasi.input['harga_per_item'] = 25000
simulasi.input['profit']         = 3500000

simulasi.compute()

hasil = simulasi.output['stok_makanan']

print("=" * 55)
print("   HASIL PERHITUNGAN - STUDI KASUS 1 (TOKO HEWAN)")
print("=" * 55)
print(f"  Barang Terjual : 80 unit")
print(f"  Permintaan     : 255 unit")
print(f"  Harga per Item : Rp 25.000")
print(f"  Profit         : Rp 3.500.000")
print("-" * 55)
print(f"  Stok Makanan   : {round(hasil, 2)} unit")

if hasil < 500:
    kategori = "Sedang"
else:
    kategori = "Banyak"

print(f"  Kategori       : {kategori}")
print("=" * 55)

barang_terjual.view(sim=simulasi)
plt.title("Barang Terjual")

permintaan.view(sim=simulasi)
plt.title("Permintaan")

harga_per_item.view(sim=simulasi)
plt.title("Harga per Item")

profit.view(sim=simulasi)
plt.title("Profit")

stok_makanan.view(sim=simulasi)
plt.title("Stok Makanan (Output)")

plt.show()