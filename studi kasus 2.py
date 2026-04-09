import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

info = ctrl.Antecedent(np.arange(0, 101, 1), 'info')
syarat = ctrl.Antecedent(np.arange(0, 101, 1), 'syarat')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')

kepuasan = ctrl.Consequent(np.arange(0, 101, 1), 'kepuasan')

for var in [info, syarat, petugas, sarpras]:
    var['tidak'] = fuzz.trimf(var.universe, [0, 0, 50])
    var['cukup'] = fuzz.trimf(var.universe, [25, 50, 75])
    var['memuaskan'] = fuzz.trimf(var.universe, [50, 100, 100])

kepuasan['tidak'] = fuzz.trimf(kepuasan.universe, [0, 0, 25])
kepuasan['kurang'] = fuzz.trimf(kepuasan.universe, [0, 25, 50])
kepuasan['cukup'] = fuzz.trimf(kepuasan.universe, [25, 50, 75])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 75, 100])
kepuasan['sangat'] = fuzz.trimf(kepuasan.universe, [75, 100, 100])

rules = [

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['tidak'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['cukup'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['memuaskan'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['tidak'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['cukup'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['cukup'] & sarpras['memuaskan'], kepuasan['cukup']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['tidak'], kepuasan['tidak']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['cukup'], kepuasan['cukup']),

ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['cukup']),

ctrl.Rule(info['cukup'] & syarat['cukup'] & petugas['cukup'] & sarpras['memuaskan'], kepuasan['memuaskan']),

ctrl.Rule(info['cukup'] & syarat['cukup'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan']),

ctrl.Rule(info['cukup'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat']),

ctrl.Rule(info['memuaskan'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat'])

]

sistem = ctrl.ControlSystem(rules)
simulasi = ctrl.ControlSystemSimulation(sistem)

simulasi.input['info'] = 80
simulasi.input['syarat'] = 60
simulasi.input['petugas'] = 50
simulasi.input['sarpras'] = 90

simulasi.compute()

if 'kepuasan' in simulasi.output:
    print("Tingkat kepuasan pelayanan:", simulasi.output['kepuasan'])
else:
    print("Tidak ada rule yang aktif → sistem tidak menghasilkan output")

info.view(sim=simulasi)
syarat.view(sim=simulasi)
petugas.view(sim=simulasi)
sarpras.view(sim=simulasi)
kepuasan.view(sim=simulasi)

plt.show()