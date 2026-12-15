import csv
import os

files = [
    "aggregated_transaction.csv",
    "aggregated_user.csv",
    "map_transaction.csv",
    "map_user.csv",
    "top_transaction.csv",
    "top_user.csv"
]

os.makedirs("cleaned_data", exist_ok=True)

state_map = {
    "andaman-&-nicobar-islands": "Andaman & Nicobar Island",
    "andaman & nicobar islands": "Andaman & Nicobar Island",
    "dadra-&-nagar-haveli-&-daman-&-diu": "Dadra and Nagar Haveli and Daman and Diu",
    "dadra and nagar haveli and daman and diu": "Dadra and Nagar Haveli and Daman and Diu",
    "jammu-&-kashmir": "Jammu & Kashmir",
    "jammu and kashmir": "Jammu & Kashmir",
    "odisha": "Odisha",
    "orissa": "Odisha",
    "telangana": "Telangana",
    "delhi": "NCT of Delhi"
}

def clean_state(val):
    if not val or val.strip().lower() == "nan":
        return val
    s = val.strip().lower()
    if s in state_map:
        return state_map[s]
    return s.replace("-", " ").title()

all_states = set()
all_periods = set()

for f in files:
    if os.path.exists(f):
        with open(f, mode="r", encoding="utf-8", newline="") as infile:
            reader = csv.reader(infile)
            raw_headers = next(reader, None)
            if not raw_headers:
                continue

            headers = [c.strip().lower().replace(" ", "_") for c in raw_headers]
            if "states" in headers:
                headers[headers.index("states")] = "state"
            state_idx = headers.index("state") if "state" in headers else None

            year_idx = headers.index("year") if "year" in headers else None
            quarter_idx = headers.index("quarter") if "quarter" in headers else None
            has_period = (year_idx is not None and quarter_idx is not None)

            out_headers = headers + (["period"] if has_period else [])
            seen = set()
            cleaned_rows = []

            for row in reader:
                if not row:
                    continue
                if state_idx is not None and state_idx < len(row):
                    row[state_idx] = clean_state(row[state_idx])
                    if row[state_idx]:
                        all_states.add(row[state_idx])
                if has_period and year_idx < len(row) and quarter_idx < len(row):
                    y = row[year_idx].strip()
                    q = row[quarter_idx].strip()
                    period_val = f"{y}-Q{q}"
                    row.append(period_val)
                    if y.isdigit() and q.isdigit():
                        all_periods.add((int(y), int(q), period_val))

                row_tuple = tuple(row)
                if row_tuple not in seen:
                    seen.add(row_tuple)
                    cleaned_rows.append(row)

        out_path = os.path.join("cleaned_data", f)
        with open(out_path, mode="w", encoding="utf-8", newline="") as outfile:
            writer = csv.writer(outfile)
            writer.writerow(out_headers)
            writer.writerows(cleaned_rows)
        print(f"Cleaned {f}: {len(cleaned_rows)} rows")
    else:
        print(f"Missing file: {f}")

with open(os.path.join("cleaned_data", "dim_state.csv"), mode="w", encoding="utf-8", newline="") as f_state:
    writer = csv.writer(f_state)
    writer.writerow(["state"])
    for s in sorted(all_states):
        writer.writerow([s])

with open(os.path.join("cleaned_data", "dim_period.csv"), mode="w", encoding="utf-8", newline="") as f_period:
    writer = csv.writer(f_period)
    writer.writerow(["year", "quarter", "period"])
    for p in sorted(all_periods):
        writer.writerow(list(p))

print("All cleaned files and dimension tables saved in cleaned_data folder!")