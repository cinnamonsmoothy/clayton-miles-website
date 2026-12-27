"""Create compact vector paths from the downloaded OGL boundary snapshots.

Inputs: tools/seo-preview/gb-lad-source.json and {city}-wards-source.json.
Source/licence details: docs/seo/city-map-sources.md.
Only needed when replacing the map assets; page builds use the saved JSON.
"""
import json
import math
from pathlib import Path
from shapely.geometry import shape
from shapely.ops import transform

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'tools/seo-preview'
lad = json.loads((SOURCE / 'gb-lad-source.json').read_text(encoding='utf-8'))['features']
manchester = ['Bolton', 'Bury', 'Manchester', 'Oldham', 'Rochdale', 'Salford', 'Stockport', 'Tameside', 'Trafford', 'Wigan']
groups = {
    'London': [(f['properties']['LAD13NM'], f['geometry']) for f in lad if f['properties']['LAD13CD'].startswith('E090')],
    'Manchester': [(f['properties']['LAD13NM'], f['geometry']) for f in lad if f['properties']['LAD13NM'] in manchester]
}
for city in ['Birmingham', 'Leeds', 'Edinburgh']:
    features = json.loads((SOURCE / f'{city.lower()}-wards-source.json').read_text(encoding='utf-8'))['features']
    groups[city] = [(f['properties']['WD13NM'], f['geometry']) for f in features]

output = {}
for city, features in groups.items():
    latitude = {'London':51.5, 'Manchester':53.5, 'Birmingham':52.5, 'Leeds':53.8, 'Edinburgh':55.95}[city]
    factor = math.cos(math.radians(latitude))
    shapes = [(name, transform(lambda x,y,z=None:(x*factor,-y), shape(geo)).simplify(0.00035,preserve_topology=True)) for name, geo in features]
    xmin = min(g.bounds[0] for _,g in shapes)
    ymin = min(g.bounds[1] for _,g in shapes)
    xmax = max(g.bounds[2] for _,g in shapes)
    ymax = max(g.bounds[3] for _,g in shapes)
    scale = min(540/(xmax-xmin),440/(ymax-ymin))
    dx,dy = (600-(xmax-xmin)*scale)/2,(500-(ymax-ymin)*scale)/2
    paths=[]
    for name,g in sorted(shapes):
        polygons = [g] if g.geom_type == 'Polygon' else list(g.geoms)
        chunks=[]
        for polygon in polygons:
            for ring in [polygon.exterior,*polygon.interiors]:
                chunks.append('M'+'L'.join(f'{(x-xmin)*scale+dx:.1f},{(y-ymin)*scale+dy:.1f}' for x,y in ring.coords)+'Z')
        paths.append({'name':name,'path':''.join(chunks)})
    output[city]=paths
target=ROOT/'tools/data/city-map-paths.json'
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(output,ensure_ascii=True,separators=(',',':')),encoding='utf-8')
print('Created',target.name, target.stat().st_size,'bytes;', {city:len(paths) for city,paths in output.items()})
