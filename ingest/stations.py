"""Stations we collect, chosen to cover DART, Commuter and Intercity lines.

Codes come from the Irish Rail getAllStationsXML endpoint.
"""

STATIONS = {
    # Dublin city centre (DART and Commuter hubs)
    "CNLLY": "Dublin Connolly",
    "PERSE": "Dublin Pearse",
    "TARA": "Tara Street",
    "HSTON": "Dublin Heuston",
    # DART line ends and busy stops
    "BRAY": "Bray",
    "DLERY": "Dun Laoghaire",
    "HOWTH": "Howth",
    "MHIDE": "Malahide",
    # Commuter lines
    "MYNTH": "Maynooth",
    "DGHDA": "Drogheda",
    "KDARE": "Kildare",
    # Intercity
    "CORK": "Cork",
    "GALWY": "Galway",
    "LMRCK": "Limerick",
}
