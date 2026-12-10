# """
# Rural Health Assistant - Symptom Guidance & Triage Routes
# Handles POST /api/triage for educational symptom guidance.
# """

# import logging
# from fastapi import APIRouter, HTTPException, status
# from schemas.triage import TriageRequest, TriageResponse
# from services.triage_service import process_triage

# router = APIRouter(prefix="/api", tags=["Symptom Guidance"])
# logger = logging.getLogger("rural_health_assistant.routes.triage")

# @router.post("/triage", response_model=TriageResponse, status_code=status.HTTP_200_OK)
# def triage_endpoint(request: TriageRequest):
#     """
#     Evaluates user symptoms with optional duration and severity.
#     Returns structured, safe educational guidance or immediate emergency alert.
#     """
#     try:
#         result = process_triage(
#             symptoms=request.symptoms,
#             duration=request.duration,
#             severity=request.severity,
#             language=request.language
#         )
#         return TriageResponse(**result)
#     except Exception as e:
#         logger.error("Triage processing failed (%s).", type(e).__name__)
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Symptom guidance is temporarily unavailable. Please try again, and seek urgent care if symptoms may be serious."
#         )
"""
Rural Health Assistant - Symptom Guidance & Triage Routes
Handles POST /api/triage for educational symptom guidance.
"""

import logging
from fastapi import APIRouter, HTTPException, status
from schemas.triage import TriageRequest, TriageResponse
from services.triage_service import process_triage

router = APIRouter(prefix="/api", tags=["Symptom Guidance"])
logger = logging.getLogger("rural_health_assistant.routes.triage")

@router.post("/triage", response_model=TriageResponse, status_code=status.HTTP_200_OK)
def triage_endpoint(request: TriageRequest):
    """
    Evaluates user symptoms with optional duration, severity, and patient age.
    Returns structured, safe educational guidance or immediate emergency alert.
    """
    try:
        result = process_triage(
            symptoms=request.symptoms,
            duration=request.duration,
            severity=request.severity,
            age=request.age,
            language=request.language
        )
        return TriageResponse(**result)
    except Exception as e:
        logger.error("Triage processing failed (%s).", type(e).__name__)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Symptom guidance is temporarily unavailable. Please try again, and seek urgent care if symptoms may be serious."
        )