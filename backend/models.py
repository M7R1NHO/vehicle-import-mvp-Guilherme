from pydantic import BaseModel
from typing import Optional


class Vehicle(BaseModel):
    id: Optional[int] = None

    brand: str
    model: str
    version: Optional[str] = None

    year: int
    mileage: int

    fuel: Optional[str] = None
    transmission: Optional[str] = None

    engine: Optional[str] = None
    power: Optional[int] = None
    co2: Optional[int] = None

    purchase_price: float
    currency: str = "EUR"

    origin_country: str


class ImportCosts(BaseModel):
    # Aquisição
    auction_country_fee: float = 0
    auction_fee: float = 0
    paper_invoice: float = 0
    document_copy: float = 0

    # Transporte
    transport: float = 0
    optimum_service: float = 0

    # Legalização / Espanha
    reduced_certificate: float = 0
    itv: float = 0
    registration_tax: float = 0
    agency: float = 0
    registration: float = 0
    college_registration_fee: float = 0
    ivtm_management: float = 0
    courier_service: float = 0
    registration_tax_exemption: float = 0
    traffic_registration_fee: float = 0
    ivtm: float = 0
    washing: float = 0

    # IVA
    supported_vat: float = 0

    # Venda
    sale_price_without_vat: float = 0

    # Garantia
    customer_warranty: float = 0
    warranty_cost: float = 0