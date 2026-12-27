# City service-area maps

The local SVG maps are simplified from the 2013 local authority district and
electoral ward boundary snapshots in [UK-GeoJSON](https://github.com/martinjc/UK-GeoJSON).
They illustrate recruitment coverage, not current electoral boundaries or branch locations.
London uses all 32 boroughs and the City of London; Greater Manchester uses its
ten boroughs. Birmingham, Leeds and Edinburgh use generalised historical local
areas. Accompanying text includes major neighbourhoods and wider service areas.

Contains Ordnance Survey, Office of National Statistics, National Records Scotland
and LPS Intellectual Property data © Crown copyright and database right [2016].
Data licensed under the terms of the
[Open Government Licence v3](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
Ordnance Survey data covered by OS OpenData Licence.

Source paths under https://raw.githubusercontent.com/martinjc/UK-GeoJSON/master/:

- json/administrative/gb/lad.json
- json/electoral/eng/wards_by_lad/E08000025.json
- json/electoral/eng/wards_by_lad/E08000035.json
- json/electoral/sco/wards_by_lad/S12000036.json

`tools/build_city_map_assets.py` converts downloaded snapshots into compact saved
paths in `tools/data/city-map-paths.json`. Normal page builds do not need network
access, Shapely or the large source datasets. Geographic names are used to help
employers identify the workplace; they are not separate keyword landing pages.
