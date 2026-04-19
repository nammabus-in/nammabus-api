from fastapi import APIRouter
from typing import List
from pydantic import BaseModel

router = APIRouter()

class District(BaseModel):
    id: str
    name: str
    nearbyDistricts: List[str]

TN_DISTRICTS = [
    District(id="erode",       name="Erode",       nearbyDistricts=["Salem","Namakkal","Coimbatore","Tiruppur"]),
    District(id="coimbatore",  name="Coimbatore",  nearbyDistricts=["Erode","Tiruppur","Nilgiris"]),
    District(id="chennai",     name="Chennai",     nearbyDistricts=["Kanchipuram","Tiruvallur","Chengalpattu"]),
    District(id="madurai",     name="Madurai",     nearbyDistricts=["Dindigul","Sivaganga","Virudhunagar","Theni"]),
    District(id="trichy",      name="Trichy",      nearbyDistricts=["Thanjavur","Perambalur","Karur","Pudukkottai"]),
    District(id="salem",       name="Salem",       nearbyDistricts=["Erode","Namakkal","Dharmapuri"]),
    District(id="tirunelveli", name="Tirunelveli", nearbyDistricts=["Thoothukudi","Kanyakumari","Virudhunagar"]),
    District(id="vellore",     name="Vellore",     nearbyDistricts=["Tiruvannamalai","Ranipet","Krishnagiri"]),
    District(id="namakkal",    name="Namakkal",    nearbyDistricts=["Salem","Erode","Karur","Dharmapuri"]),
    District(id="dindigul",    name="Dindigul",    nearbyDistricts=["Madurai","Theni","Karur","Kodaikanal"]),
]

@router.get("/", response_model=List[District])
def get_all_districts():
    return TN_DISTRICTS
