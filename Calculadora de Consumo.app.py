# Calculadora de Consumo de Energia Elétrica

print(" Calculadora de Consumo de Energia\n")

aparelho = input("Nome do aparelho: ")
potencia = float(input("Potência (em watts): "))
horas_dia = float(input("Horas de uso por dia: "))

# Cálculo do consumo mensal em kWh
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Cálculo do custo estimado (R$ 0,75 por kWh)
custo_kwh = 0.75
custo_estimado = consumo_mensal * custo_kwh

print("\n📊 Resultado")
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_estimado:.2f}")