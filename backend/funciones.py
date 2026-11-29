from datetime import datetime, timedelta
from constantes import HORA_INICIO_NOCTURNA, HORA_FIN_NOCTURNA, MAX_HORAS_ORDINARIAS_DIARIAS, RECARGOS
import holidays
from decimal import Decimal, ROUND_HALF_UP, getcontext

def valor_por_hora(salario_base):

    salario_dec = Decimal(str(salario_base))
    divisor = Decimal('182')
    hora = (salario_dec/divisor).quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)

    return hora

def clasificar_horas_turno(fecha_str,hora_inicio_str, hora_salida_str):

    if isinstance(fecha_str, datetime):
        fecha_str = fecha_str.strftime("%Y-%m-%d")

# Importamos la libreria de festivos Colombia y creamos un objeto con todas las fechas festivas de Colombia

    festivos_colombia = holidays.CO()

# A traves de datetime.strptime, tomamos la fecha en str y la convertimos en objetos de fecha y hora reales     
    ingreso_dt = datetime.strptime(f"{fecha_str} {hora_inicio_str}", "%Y-%m-%d %H:%M")
    salida_dt = datetime.strptime(f"{fecha_str} {hora_salida_str}", "%Y-%m-%d %H:%M")

# Este bucle es un ajuste para las horas nocturnas. Si la hora de entrada es mayor a la hora de salida
# Suma un dia completo para ajustar la linea de tiempo

    if salida_dt < ingreso_dt:
        salida_dt = salida_dt + timedelta(days=1)

# Resta la hora de almuerzo no paga
    salida_dt = salida_dt -timedelta(hours=1)

# Definimos los contadores de cada una de las posibles horas que puede haber en los turnos
    horas_diurnas = 0
    horas_nocturnas = 0
    horas_diurnas_festivas = 0
    horas_nocturnas_festivas = 0
    hora_extra_diurna = 0
    hora_extra_nocturna= 0
    extra_diurna_dominical = 0
    extra_nocturna_dominical = 0
    horas_trabajadas_acumuladas = 0
    hora_actual = ingreso_dt

# Definimos el bucle para hacer el conteo de las diferentes horas que componen el turno    

    while hora_actual < salida_dt:

# Definimos los variables para las horas extraordinarias

        es_nocturna =(hora_actual.hour >= HORA_INICIO_NOCTURNA or hora_actual.hour < HORA_FIN_NOCTURNA)
# Si la fecha cae domingo o esta dentro del calendario de estivos de festivos_colombia, dicha hora se toma como un domingo        
        es_domingo =(hora_actual.weekday() == 6) or (hora_actual.date() in festivos_colombia)
        es_extra = (horas_trabajadas_acumuladas >= MAX_HORAS_ORDINARIAS_DIARIAS)

# Definimos las condiciones para que se agregue una hora al contador adecuado    
        if es_domingo:
            if es_nocturna and es_extra:
                extra_nocturna_dominical +=1
            elif es_nocturna:
                horas_nocturnas_festivas += 1
            elif es_extra:
                extra_diurna_dominical +=1
            else:
                horas_diurnas_festivas +=1

        elif es_extra:
            if es_nocturna:
                hora_extra_nocturna +=1
            else:
                hora_extra_diurna +=1
        
        elif es_nocturna:
            horas_nocturnas += 1
        
        else:
            horas_diurnas += 1

        horas_trabajadas_acumuladas +=1
        hora_actual += timedelta(hours=1)


    return {
            "diurnas": horas_diurnas,
            "nocturnas": horas_nocturnas,
            "diurnas_dominicales": horas_diurnas_festivas,
            "nocturnas_dominicales": horas_nocturnas_festivas,
            "extra_diurna": hora_extra_diurna,
            "extra_nocturna": hora_extra_nocturna,
            "extra_diurna_dominical": extra_diurna_dominical,
            "extra_nocturna_dominical": extra_nocturna_dominical,
            }


def cargos_por_hora(salario_usuario, fecha, inicio, salida):

#Definir el valor de la hora y los recargos que aplican por tunrnos

    valor_de_la_hora = valor_por_hora(salario_usuario)

    horas = clasificar_horas_turno(fecha, inicio, salida)

# Se crea un diccionario vacio para almacenar las horas y sus valores    

    desglose_pago = {}

# Se utiliza un bucle for para iterar el numero de horas trabajadas con sus respectivos recargos

    for categoria, cantidad in horas.items():
        calculo = Decimal(str(cantidad)) * valor_de_la_hora * RECARGOS[categoria].quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)
        valor = calculo.quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)
        desglose_pago[categoria] = valor

    total_acumulado = sum(desglose_pago.values(), Decimal('0'))
    desglose_pago["total_turno"] = total_acumulado.quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)

    return desglose_pago


def pago_quincenal(salario_base, fecha_inicio, fecha_fin, hora_inicio, hora_salida, dias_descanso, dias_ausencia):
  
  # Paso 1: Base quincenal estándar
  salario = Decimal(str(salario_base))
  base_salarial = salario / Decimal("2")

  # Paso 2: Generar turnos de la quincena
  inicio_quincena = datetime.fromisoformat(fecha_inicio)
  fin_quincena = datetime.fromisoformat(fecha_fin)
  intervalos = timedelta(days=1)

  lista_turno = []
  fecha_actual = inicio_quincena
  while fecha_actual <= fin_quincena:
    lista_turno.append(fecha_actual)
    fecha_actual += intervalos

  # Paso 3: Filtrar descansos y ausencias para obtener los días REALMENTE laborados
  lista_descansos = [datetime.fromisoformat(d) for d in dias_descanso]
  turnos_laborados = [dia for dia in lista_turno if dia not in lista_descansos]

  lista_ausencias = [datetime.fromisoformat(a) for a in dias_ausencia]
  dias_laborados = [dia for dia in turnos_laborados if dia not in lista_ausencias]

  # Paso 4: Acumular recargos exclusivamente de los días laborados
  total_recargos = Decimal("0")
  for turno in dias_laborados:
    recargo = cargos_por_hora(salario_base, turno, hora_inicio, hora_salida)
    if recargo["total_turno"] > Decimal("0"):
      total_recargos += Decimal(recargo["total_turno"])

  # Devengado bruto base (antes de descuentos por faltas)
  devengado_bruto_base = base_salarial + total_recargos

  # Paso 5: Calcular el valor del descuento por ausencias
  valor_del_dia = Decimal(salario_base) / Decimal("30")
  dias_ausentes_cant = Decimal(len(lista_ausencias))

  valor_neto_devengado = {}

  if dias_ausencia:
      descuento_justificado = valor_del_dia * dias_ausentes_cant
      descuento_injustificado = (valor_del_dia * Decimal("2")) * dias_ausentes_cant

      devengado_bruto_justificado = devengado_bruto_base - descuento_justificado
      devengado_bruto_injustificado = devengado_bruto_base - descuento_injustificado

      devengado_justificado_final = devengado_bruto_justificado - (devengado_bruto_justificado * Decimal('0.08'))
      devengado_injustificado_final = devengado_bruto_injustificado - (devengado_bruto_injustificado * Decimal('0.08'))

      valor_neto_devengado['devengado justificado'] = devengado_justificado_final.quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)
      valor_neto_devengado['devengado injustificado'] = devengado_injustificado_final.quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)
              
  else:
       devengado_final = devengado_bruto_base - (devengado_bruto_base * Decimal('0.08'))

       valor_neto_devengado['devengado final'] = devengado_final.quantize(Decimal('0.01'), rounding= ROUND_HALF_UP)

  
  return valor_neto_devengado 

# Escenarios de prueba

escenario1 = pago_quincenal(3520000,"2026-09-01","2026-09-15","07:00","16:00",["2026-09-05","2026-09-06","2026-09-12","2026-09-13"], [])
escenario2 = pago_quincenal(3520000,"2026-09-01","2026-09-15","21:00","06:00",["2026-09-05","2026-09-06","2026-09-12","2026-09-13"], [])
escenario3 = pago_quincenal(3520000,"2026-09-01","2026-09-15","07:00","16:00",["2026-09-19","2026-09-20","2026-09-26","2026-09-27"], ["2026-09-15","2026-09-16","2026-09-17","2026-09-18"])
