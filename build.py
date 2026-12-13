# The JSON experiment definitions are the source of truth.
# Regenerate the standalone HTML and JS model after editing them.
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).with_name('sync.py')))
