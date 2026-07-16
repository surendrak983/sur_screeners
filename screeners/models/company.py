
from dataclasses import dataclass

@dataclass
class Company:
    security_code: int | None = None
    company_name: str | None = None
    sector: str | None = None
