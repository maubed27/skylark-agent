from dataclasses import dataclass
from datetime import date
from typing import List, Optional


@dataclass
class Pilot:
    id: str
    name: str
    skills: List[str]
    certifications: List[str]
    location: str
    status: str
    daily_rate: float


@dataclass
class Drone:
    id: str
    model: str
    capabilities: List[str]
    weather_rating: str
    location: str
    status: str
    maintenance_due: Optional[str]


@dataclass
class Mission:
    id: str
    location: str
    required_skills: List[str]
    start_date: date
    end_date: date
    weather: str
    budget: float
    priority: str
