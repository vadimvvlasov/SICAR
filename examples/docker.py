import os
from SICAR import Sicar, Polygon, State
from SICAR.drivers import Tesseract
from zipfile import is_zipfile

# Create Sicar instance
car = Sicar(driver=Tesseract)

# Download APPS polygons for the Roraima state
for state in State:
    # for state in ["RS"]:
    zip_path = f"SICAR/data/{state}_AREA_IMOVEL.zip"
    is_downloaded = os.path.exists(zip_path)
    is_zip = is_zipfile(zip_path)

    if not is_downloaded or not is_zip:
        try:
            if not is_zip:
                print(f"State: {state}, not zip file")
            car.download_state(
                state=state, polygon=Polygon.AREA_PROPERTY, folder="SICAR/data"
            )
        except Exception as e:
            print(f"Error downloading state: {state}, {e}")
