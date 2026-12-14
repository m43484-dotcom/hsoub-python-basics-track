import json
import re
from pathlib import Path

class RecordProcessor:
    """Base class demonstrating OOP, data structures, regex, and file handling."""
    EMAIL_PATTERN = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
    PHONE_PATTERN = re.compile(r"\+?\d[\d\s-]{8,14}\d")

    def __init__(self, source_name: str):
        self.source_name = source_name
        self._records: list[dict] = []

    def parse_raw_lines(self, lines: list[str]) -> list[dict]:
        """Extract structured contact records using Regular Expressions & Comprehensions."""
        cleaned_lines = [line.strip() for line in lines if line.strip()]
        for line in cleaned_lines:
            emails = self.EMAIL_PATTERN.findall(line)
            phones = self.PHONE_PATTERN.findall(line)
            if emails or phones:
                self._records.append({
                    "raw": line,
                    "email": emails[0] if emails else None,
                    "phone": phones[0].strip() if phones else None,
                })
        return self._records

    def unique_domains(self) -> set[str]:
        """Return unique email domains using Set comprehension."""
        return {r["email"].split("@")[1] for r in self._records if r.get("email")}

    def export_json(self, output_path: Path) -> None:
        """Write structured data to a JSON file."""
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as f:
            json.dump({"source": self.source_name, "count": len(self._records), "records": self._records}, f, ensure_ascii=False, indent=2)
