import dataclasses


@dataclasses.dataclass
class GeoObject:
    longitude: float
    latitude: float
    width: float
    height: float


def get_coords(geo_obj: dict) -> GeoObject:
    boundedBy = geo_obj['boundedBy']['Envelope']
    long, lat = map(float, geo_obj['Point']['pos'].split())
    long1, lat1 = map(float, boundedBy['lowerCorner'].split())
    long2, lat2 = map(float, boundedBy['upperCorner'].split())
    spn_w = abs(long2 - long1) % 180.0
    spn_h = abs(lat2 - lat1) % 90.0
    return GeoObject(longitude=long, latitude=lat, width=spn_w, height=spn_h)
