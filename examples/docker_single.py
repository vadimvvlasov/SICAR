"""
    State: Enumeration representing Sicar polygons.
        - AREA_PROPERTY: Perímetros dos imóveis (Property perimeters) -> DEFAULT
        - APPS: Área de Preservação Permanente (Permanent preservation area)
        - NATIVE_VEGETATION: Remanescente de Vegetação Nativa (Native Vegetation Remnants)
        - CONSOLIDATED_AREA: Área Consolidada (Consolidated Area)
        - AREA_FALL: Área de Pousio (Fallow Area)
        - HYDROGRAPHY: Hidrografia (Hydrography)
        - RESTRICTED_USE: Uso Restrito (Restricted Use)
        - ADMINISTRATIVE_SERVICE: Servidão Administrativa (Administrative Servitude)
        - LEGAL_RESERVE: Reserva Legal (Legal reserve)

docker run -i -v $(pwd):/sicar urbanogilson/sicar - < ./examples/docker_single.py
"""

import os
from SICAR import Sicar, Polygon, State
from SICAR.drivers import Tesseract
from zipfile import is_zipfile

# Create Sicar instance
car = Sicar(driver=Tesseract)

# Download APPS polygons for the Roraima state
state = "DF"
# Polygon.AREA_PROPERTY by default
polygon = Polygon.APPS

zip_path = f"SICAR/data/{state}_{polygon}.zip"
is_downloaded = os.path.exists(zip_path)
is_zip = is_zipfile(zip_path)

if not is_downloaded or not is_zip:
    try:
        if not is_zip:
            print(f"State: {state}, not zip file")
        car.download_state(state=state, polygon=polygon, folder="SICAR/data")
    except Exception as e:
        print(f"Error downloading state: {state}, {e}")
else:
    print(f"State {state} already downloaded")
