from decimal import Decimal

# Horas semanales vigentes según la ley colombiana
HORAS_SEMANALES_LEGALES = 42
MAX_HORAS_ORDINARIAS_DIARIAS = 8

# Franja nocturna (7:00 p.m. a 6:00 a.m.)
HORA_INICIO_NOCTURNA = 19  # 7:00 p.m.
HORA_FIN_NOCTURNA = 6      # 6:00 a.m.

# Multiplicadores de recargos sobre la hora ordinaria
RECARGOS = {
    "diurnas":Decimal('0.00') ,
    "nocturnas": Decimal('0.35'),              
    "diurnas_dominicales":Decimal('0.75'),             
    "nocturnas_dominicales":Decimal('1.10'),    
    "extra_diurna":Decimal('0.25'),                  
    "extra_nocturna":Decimal('0.75'),                
    "extra_diurna_dominical":Decimal('1.00'),        
    "extra_nocturna_dominical":Decimal('1.50'),      
}

# Deducciones obligatorias de ley (4% Salud + 4% Pensión)
DEDUCCION_SALUD = Decimal ('0.04')
DEDUCCION_PENSION = Decimal ('0.04')
