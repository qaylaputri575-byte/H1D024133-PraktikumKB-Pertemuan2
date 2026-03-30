# ==========================================
# SISTEM LOGIKA FUZZY - KIPAS ANGIN
# ==========================================
# Input  : Suhu (0-40), Kelembapan (0-100)
# Output : Kecepatan Kipas (0-100)
# Library: scikit-fuzzy
# ==========================================

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ==========================================
# 1. DEFINISI VARIABEL
# ==========================================
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# ==========================================
# 2. MEMBERSHIP FUNCTION
# ==========================================

# SUHU
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 15])
suhu['sejuk'] = fuzz.trimf(suhu.universe, [10, 20, 25])
suhu['hangat'] = fuzz.trimf(suhu.universe, [20, 28, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# KELEMBAPAN
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 30])
kelembapan['normal'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# KECEPATAN
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 40])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [60, 80, 100])
kecepatan['maksimal'] = fuzz.trimf(kecepatan.universe, [80, 100, 100])

# ==========================================
# 3. RULE FUZZY
# ==========================================

rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['dingin'] & kelembapan['lembap'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['sejuk'] & kelembapan['normal'], kecepatan['sedang'])
rule4 = ctrl.Rule(suhu['hangat'] & kelembapan['kering'], kecepatan['sedang'])
rule5 = ctrl.Rule(suhu['hangat'] & kelembapan['lembap'], kecepatan['cepat'])
rule6 = ctrl.Rule(suhu['panas'] & kelembapan['normal'], kecepatan['cepat'])
rule7 = ctrl.Rule(suhu['panas'] & kelembapan['lembap'], kecepatan['maksimal'])

# ==========================================
# 4. SISTEM KONTROL
# ==========================================
fan_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5, rule6, rule7
])

fan_sim = ctrl.ControlSystemSimulation(fan_ctrl)

# ==========================================
# 5. INPUT USER
# ==========================================
print("=== SISTEM KIPAS ANGIN FUZZY ===")

suhu_input = float(input("Masukkan suhu (0-40): "))
kelembapan_input = float(input("Masukkan kelembapan (0-100): "))

fan_sim.input['suhu'] = suhu_input
fan_sim.input['kelembapan'] = kelembapan_input

# ==========================================
# 6. PROSES
# ==========================================
fan_sim.compute()

# ==========================================
# 7. OUTPUT
# ==========================================
hasil = fan_sim.output['kecepatan']

print("\n=== HASIL ===")
print(f"Suhu       : {suhu_input} °C")
print(f"Kelembapan : {kelembapan_input} %")
print(f"Kecepatan  : {hasil:.2f}")

# ==========================================
# 8. VISUALISASI
# ==========================================
suhu.view()
kelembapan.view()
kecepatan.view(sim=fan_sim)

import matplotlib.pyplot as plt
plt.show()

