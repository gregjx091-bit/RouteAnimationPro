from pyproj import Transformer

# WGS84 -> Web Mercator
_transformer = Transformer.from_crs(
    "EPSG:4326",
    "EPSG:3857",
    always_xy=True,
)


def project(lon, lat):
    """
    Convert longitude/latitude
    to Web Mercator meters.
    """

    return _transformer.transform(lon, lat)
    