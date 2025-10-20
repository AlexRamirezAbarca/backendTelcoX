from dataclasses import dataclass, asdict
from datetime import datetime
import random

@dataclass
class CustomerData:
    customerName: str
    balance: float
    dataUsed: float
    dataLimit: int
    minutesUsed: int
    minutesLimit: int
    lastUpdated: str

def get_customer_data():
    data = CustomerData(
        customerName="Alex Ramirez",
        balance=round(random.uniform(10, 100), 2),
        dataUsed=round(random.uniform(0, 10), 1),
        dataLimit=10,
        minutesUsed=random.randint(0, 300),
        minutesLimit=300,
        lastUpdated=datetime.now().isoformat()
    )
    
    return {
        "code": 200,
        "message": "Datos obtenidos correctamente",
        "data": asdict(data)
    }
