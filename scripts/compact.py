"""Two opposite height profiles with one shared vertical transition each."""
import json
from pathlib import Path

fixed = [(2,-2,0),(2,2,0),(2,2,4),(2,-2,4)]
linked = [(0,0,0),(0,0,2),(4,0,2),(4,0,-2),(8,0,-2),(8,0,0),
          (8,4,0),(8,4,2),(4,4,2),(4,4,-2),(0,4,-2),(0,4,0)]
split = [(x,y,-z) for x,y,z in linked]
Path('docs/compact.json').write_text(json.dumps(dict(fixed=fixed,linked=linked,split=split),indent=1)+'\n')
