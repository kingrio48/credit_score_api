from pydantic import BaseModel

class ModelInput(BaseModel):
    tenure_months: int
    tontine_participation_count: int
    kyc_status: str  
    avg_monthly_deposits: float
    avg_monthly_withdrawals: float
    balance_flow_ratio: float
    tx_velocity_30d: float
    engagement_score: int
    total_past_loans: int
    paid_loans_count: int
    active_loans_count: int
    loan_repayment_rate: float
    active_loan_ratio: float