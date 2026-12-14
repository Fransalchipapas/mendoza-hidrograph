import pandas as pd
import geopandas as gpd
from shapely import wkt

df = pd.read_csv("colectoresaluvionales(1).csv")

df["geometry"] = df["the_geom"].apply(wkt.loads)

gdf = gpd.GeoDataFrame(
    df,
    geometry="geometry",
    crs="EPSG:4326"
)

gdf.to_file(
    "../static/data/colectores.geojson",
    driver="GeoJSON"
)

print("GeoJSON generado correctamente")