from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUTPUTS_DIR = BASE_DIR / "outputs"

DATASET_ID = "jbjy-vk9h"
DATASET_URL = f"https://www.datos.gov.co/resource/{DATASET_ID}.csv"
SOURCE_PAGE_URL = (
    "https://www.datos.gov.co/Estad-sticas-Nacionales/"
    "SECOP-II-Contratos-Electr-nicos/jbjy-vk9h"
)
DEFAULT_RECORD_LIMIT = 50000
DATASET_FILE = DATA_DIR / "secop_contracts_sample.csv"

SELECTED_COLUMNS = [
    "nombre_entidad",
    "nit_entidad",
    "departamento",
    "ciudad",
    "orden",
    "sector",
    "rama",
    "entidad_centralizada",
    "proceso_de_compra",
    "id_contrato",
    "estado_contrato",
    "codigo_de_categoria_principal",
    "descripcion_del_proceso",
    "tipo_de_contrato",
    "modalidad_de_contratacion",
    "justificacion_modalidad_de",
    "fecha_de_firma",
    "fecha_de_inicio_del_contrato",
    "fecha_de_fin_del_contrato",
    "condiciones_de_entrega",
    "tipodocproveedor",
    "documento_proveedor",
    "proveedor_adjudicado",
    "es_grupo",
    "es_pyme",
    "habilita_pago_adelantado",
    "liquidaci_n",
    "obligaci_n_ambiental",
    "obligaciones_postconsumo",
    "reversion",
    "valor_del_contrato",
    "valor_de_pago_adelantado",
    "valor_facturado",
    "valor_pendiente_de_pago",
    "valor_pagado",
    "valor_amortizado",
    "valor_pendiente_de_ejecucion",
    "saldo_cdp",
    "saldo_vigencia",
    "destino_gasto",
    "origen_de_los_recursos",
    "fecha_inicio_liquidacion",
    "fecha_fin_liquidacion",
]

DATE_COLUMNS = [
    "fecha_de_firma",
    "fecha_de_inicio_del_contrato",
    "fecha_de_fin_del_contrato",
    "fecha_inicio_liquidacion",
    "fecha_fin_liquidacion",
]

NUMERIC_COLUMNS = [
    "nit_entidad",
    "valor_del_contrato",
    "valor_de_pago_adelantado",
    "valor_facturado",
    "valor_pendiente_de_pago",
    "valor_pagado",
    "valor_amortizado",
    "valor_pendiente_de_ejecucion",
    "saldo_cdp",
    "saldo_vigencia",
]
