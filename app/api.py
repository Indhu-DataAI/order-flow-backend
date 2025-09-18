# app/api.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from .dummy_data import dummy_orders, dummy_status
from typing import List, Dict, Any

router = APIRouter()

class MonitorEmailsRequest(BaseModel):
    emailIds: List[str]

class ExtractOrderDataRequest(BaseModel):
    emailContent: str
    pdfContent: str

class ValidateOrderDataRequest(BaseModel):
    orderData: Dict[str, Any]
    referenceDocuments: List[str]
    acceptanceCriteria: Dict[str, Any]

class SendOrderToERPRequest(BaseModel):
    orderData: Dict[str, Any]

class EscalateDiscrepancyRequest(BaseModel):
    orderId: str
    discrepancyDetails: str

class OrderStatusResponse(BaseModel):
    orderId: str
    status: str

@router.post("/emails/monitor")
async def monitor_emails(request: MonitorEmailsRequest):
    # Dummy implementation
    return {"status": "success", "message": "Emails monitored and isolated."}

@router.post("/orders/extract")
async def extract_order_data(request: ExtractOrderDataRequest):
    # Dummy implementation
    return {"orderData": dummy_orders}

@router.post("/orders/validate")
async def validate_order_data(request: ValidateOrderDataRequest):
    # Dummy implementation
    return {"status": "validated", "errors": []}

@router.post("/orders/send")
async def send_order_to_erp(request: SendOrderToERPRequest):
    # Dummy implementation
    return {"status": "success", "message": "Order sent to ERP."}

@router.post("/orders/escalate")
async def escalate_discrepancy(request: EscalateDiscrepancyRequest):
    # Dummy implementation
    return {"status": "escalated", "message": "Discrepancy escalated to supervisor."}

@router.get("/orders/status")
async def get_order_status(orderId: str):
    # Dummy implementation
    if orderId in dummy_status:
        return {"orderId": orderId, "status": dummy_status[orderId]}
    raise HTTPException(status_code=404, detail="Order not found")