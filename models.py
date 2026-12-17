from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
  user_id: int
  email: str
  password: str
  role: str = "TENANT"

@dataclass
class House:
  house_id: int
  owner_user_id: int
  owner_name: str
  house_name: str
  house_address: str
  monthly_rent: float
  bedrooms: int
  bathrooms: int
  house_type: str
  date_added: str
  availability: str = "AVAILABLE"
  image_filename: str = ""
  
@dataclass
class Rental:
  rental_id: int
  house_id: int
  user_id: int
  renter_name: str
  contact_num: str
  date_rented: str
  duration_months: int
  status: str = "ACTIVE"
  closed_date: Optional[str] = None
  cancel_reason: Optional[str] = None