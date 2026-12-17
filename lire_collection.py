import xml.etree.ElementTree as ET
from collections import Counter

arbre = ET.parse("data/rekordbox.xml")
tracks = arbre.getroot().find("COLLECTION").findall("TRACK")
print(f"{len(tracks)} morceaux trouvés\n")

for t in tracks[:10]:
    print(f"{t.get('Artist')} - {t.get('Name')} | {t.get('AverageBpm')} BPM | {t.get('Tonality')} | {t.get('Genre')}")

genres = Counter(t.get("Genre") or "(vide)" for t in tracks)
print("\nGenres actuels :")
for g, n in genres.most_common(10):
    print(f"  {g} : {n}")