from pathlib import Path
from src.processor import RecordProcessor

def main():
    sample_lines = [
        "Ahmed Ali | ahmed.ali@example.com | +966 50 123 4567",
        "Sara Omar | sara.omar@tech.sa | +966 55 987 6543",
        "Invalid line without contact info",
    ]
    processor = RecordProcessor("Hsoub_Python_Basics_Demo")
    records = processor.parse_raw_lines(sample_lines)
    print(f"Extracted {len(records)} records | Domains: {processor.unique_domains()}")
    processor.export_json(Path("output/cleaned_records.json"))

if __name__ == "__main__":
    main()
