import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

info    = ctrl.Antecedent(np.arange(0, 101, 1), 'info')
syarat  = ctrl.Antecedent(np.arange(0, 101, 1), 'syarat')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')

kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

for var in [info, syarat, petugas, sarpras]:
    var['tidak']      = fuzz.trimf(var.universe, [0,   0,   75])
    var['cukup']      = fuzz.trimf(var.universe, [0,   75,  100])
    var['memuaskan']  = fuzz.trimf(var.universe, [75,  100, 100])

kepuasan['tidak']   = fuzz.trimf(kepuasan.universe, [0,   0,   100])
kepuasan['kurang']  = fuzz.trimf(kepuasan.universe, [50,  100, 175])
kepuasan['cukup']   = fuzz.trimf(kepuasan.universe, [100, 175, 275])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [175, 275, 350])
kepuasan['sangat']  = fuzz.trimf(kepuasan.universe, [275, 400, 400])

rules = [
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['tidak'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['cukup'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['memuaskan'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['tidak'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['cukup'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['memuaskan'],
              kepuasan['cukup']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['tidak'],
              kepuasan['tidak']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['cukup'],
              kepuasan['cukup']),
    ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['memuaskan'],
              kepuasan['cukup']),
    ctrl.Rule(info['cukup'] & syarat['cukup'] & petugas['cukup'] & sarpras['memuaskan'],
              kepuasan['memuaskan']),
    ctrl.Rule(info['cukup'] & syarat['cukup'] & petugas['memuaskan'] & sarpras['memuaskan'],
              kepuasan['memuaskan']),
    ctrl.Rule(info['cukup'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'],
              kepuasan['sangat']),
    ctrl.Rule(info['memuaskan'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'],
              kepuasan['sangat']),
]

sistem   = ctrl.ControlSystem(rules)
simulasi = ctrl.ControlSystemSimulation(sistem)

simulasi.input['info']    = 80
simulasi.input['syarat']  = 60
simulasi.input['petugas'] = 50
simulasi.input['sarpras'] = 90

simulasi.compute()

hasil = simulasi.output['kepuasan']

print("=" * 58)
print("  HASIL PERHITUNGAN - STUDI KASUS 2 (PELAYANAN MASYARAKAT)")
print("=" * 58)
print(f"  Kejelasan Informasi    : 80")
print(f"  Kejelasan Persyaratan  : 60")
print(f"  Kemampuan Petugas      : 50")
print(f"  Ketersediaan Sarpras   : 90")
print("-" * 58)
print(f"  Tingkat Kepuasan       : {round(hasil, 2)}")

if hasil < 100:
    kategori = "Tidak Memuaskan"
elif hasil < 175:
    kategori = "Kurang Memuaskan"
elif hasil < 275:
    kategori = "Cukup Memuaskan"
elif hasil < 350:
    kategori = "Memuaskan"
else:
    kategori = "Sangat Memuaskan"

print(f"  Kategori               : {kategori}")
print("=" * 58)

info.view(sim=simulasi)
plt.title("Kejelasan Informasi")

syarat.view(sim=simulasi)
plt.title("Kejelasan Persyaratan")

petugas.view(sim=simulasi)
plt.title("Kemampuan Petugas")

sarpras.view(sim=simulasi)
plt.title("Ketersediaan Sarpras")

kepuasan.view(sim=simulasi)
plt.title("Kepuasan Pelayanan (Output)")

plt.show()