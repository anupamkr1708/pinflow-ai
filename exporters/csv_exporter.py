import csv
import config

def export(rows):
    with open(config.OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "description", "image_path", "link", "style"])
    
        writer.writerows(rows)

    print("✅ CSV ready:", config.OUTPUT_CSV)
