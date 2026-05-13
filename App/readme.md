#cloner le projet
#installer les dépendances
#lancer la commande uvicorn App.main:App --reload
#ouvir l'url http://127.0.0.1:8000/docs dans le navigateur 
#cliquer sur /predict en suit sur try it out puis saisir un json par exemple
{
    "tenure_months": 24,
    "tontine_participation_count": 28,
    "kyc_status": "complete",
    "avg_monthly_deposits": 400.00,
    "avg_monthly_withdrawals": 300.00,
    "balance_flow_ratio": 0.25,
    "tx_velocity_30d": 18.2,
    "engagement_score": 98,
    "total_past_loans": 4,
    "paid_loans_count": 4,
    "active_loans_count": 0,
    "loan_repayment_rate": 100.0,
    "active_loan_ratio": 0.0
}
