
import pandas as pd
 
BASE = "/Volumes/workspace/de_course/raw"
 
 
def read_in_chunks(path, chunk_rows=5000):
    """A generator: yields one DataFrame at a time instead of loading everything."""
    for chunk in pd.read_csv(path, chunksize=chunk_rows):
        yield chunk
 
 
total_rows, total_qty = 0, 0
for chunk in read_in_chunks(f"{BASE}/order_items.csv"):
    total_rows += len(chunk)
    total_qty += chunk["quantity"].sum()
print(total_rows, int(total_qty))
