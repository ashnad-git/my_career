import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from pipeline import run_batch, SEARCH_TERMS, LOCATIONS

site = sys.argv[1] if len(sys.argv) > 1 else "indeed"
results = int(sys.argv[2]) if len(sys.argv) > 2 else 60
# 3rd arg: hours_old. First sweep uses the default 1200 (about 50 days). Later sweeps pass 72 to 240 for new postings only.
hours = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
run_batch(SEARCH_TERMS, [site], LOCATIONS, results=results, hours=hours)
