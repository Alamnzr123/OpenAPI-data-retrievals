from fastapi import APIRouter, Depends, status, Response, Query, Form, HTTPException, Body
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.db import get_session
from app.containers import Container
from app.models.models import Payload, BodyRecord
from app.schemas.schemas import FileProcessResponse, FileProcessErrorResponse, BodyError, PaginatedBooksResponse, BookModel
from app.db import Base, engine
from app.auth import get_current_user
import re
from datetime import datetime

router = APIRouter()

Base.metadata.create_all(bind=engine)

def validate_and_parse_payload(payload: str):
    lines = [line for line in payload.strip().split("\n") if line]
    issues = []
    processed_body_count = 0

    # Header validation
    if not lines or not lines[0].startswith("1|"):
        return False, "Header record missing or invalid.", 0, 0, []

    header_parts = [p.strip() for p in lines[0].split("|")]
    if len(header_parts) < 3:
        return False, "Header record format invalid.", 0, 0, []
    # Validate amount
    try:
        amount = float(header_parts[1])
        if amount <= 0:
            return False, "Header amount must be greater than 0.", 0, 0, []
    except Exception:
        return False, "Header amount invalid.", 0, 0, []
    # Validate timestamp
    timestamp = header_parts[2]
    if not re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", timestamp):
        return False, "Header timestamp format invalid (expected YYYY-MM-DD HH:MM:SS).", 0, 0, []

    # Trailer validation
    if not lines[-1].startswith("99|"):
        return False, "Trailer record missing or invalid.", 0, 0, []

    # Body records
    body_lines = lines[1:-1]
    try:
        trailer_count = int(lines[-1].split("|")[1])
    except Exception:
        return False, "Trailer count invalid.", 0, 0, []

    if len(body_lines) != trailer_count:
        return False, "Body record count does not match trailer.", len(body_lines), 0, []

    for idx, line in enumerate(body_lines, start=2):
        parts = [p.strip() for p in line.split("|")]
        if parts[0] != "2" or len(parts) < 3:
            issues.append(BodyError(
                line_number=idx,
                raw_data=line,
                reason="Invalid body record format."
            ))
            continue
        title = parts[1]
        author = parts[2]
        publish_date = parts[3] if len(parts) > 3 else None
        # Validate publish_date if present
        if publish_date:
            if not re.match(r"^\d{4}-\d{2}-\d{2}( \d{2}:\d{2}:\d{2})?$", publish_date):
                issues.append(BodyError(
                    line_number=idx,
                    raw_data=line,
                    reason="Invalid publish date format."
                ))
                continue
        processed_body_count += 1

    return True, None, processed_body_count, len(issues), issues

@router.post(
    "/interface/001",
    response_model=FileProcessResponse,
    responses={
        400: {"model": FileProcessErrorResponse},
        500: {"model": FileProcessErrorResponse},
    },
    summary="Create Record"
)
def create_record_interface_001(
    payload: str = Body(..., media_type="text/plain"),
    db: Session = Depends(get_session)
):
    valid, reason, processed_body_count, body_with_issues, issues = validate_and_parse_payload(payload)
    status_str = "success" if valid else "error"

    # Persist payload
    payload_obj = Payload(raw_text=payload, status=status_str, error_reason=reason)
    db.add(payload_obj)
    db.commit()
    db.refresh(payload_obj)

    # Persist body records
    lines = [line for line in payload.strip().split("\n") if line]
    body_lines = lines[1:-1]
    for idx, line in enumerate(body_lines, start=2):
        parts = [p.strip() for p in line.split("|")]
        if parts[0] == "2" and len(parts) >= 3:
            title = parts[1]
            author = parts[2]
            publish_date = parts[3] if len(parts) > 3 else None
            if publish_date:
                try:
                    # Try parsing full timestamp, fallback to date only
                    if " " in publish_date:
                        publish_date_obj = datetime.strptime(publish_date, "%Y-%m-%d %H:%M:%S")
                    else:
                        publish_date_obj = datetime.strptime(publish_date, "%Y-%m-%d")
                except Exception:
                    publish_date_obj = None
            else:
                publish_date_obj = None

            db.add(BodyRecord(
                payload_id=payload_obj.id,
                title=title,
                author=author,
                publish_date=publish_date_obj,
                status="success",
                error_reason=None
            ))
    db.commit()

    if not valid:
        return JSONResponse(
            status_code=400,
            content=FileProcessErrorResponse(
                status="error",
                reason=reason,
                processed_body_count=processed_body_count,
                body_with_issues=body_with_issues,
                issues=issues if issues else None
            ).dict()
        )

    return FileProcessResponse(
        status="success",
        processed_body_count=processed_body_count,
        body_with_issues=body_with_issues,
        issues=issues if issues else None
    )

@router.get(
    "/interface/001",
    response_model=PaginatedBooksResponse,
    summary="List Item with pagination"
)
def list_books_interface_001_get(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of records to return"),
    db: Session = Depends(get_session),
    user: dict = Depends(get_current_user)
):
    # Query books from DB (adjust table/fields as needed)
    total = db.query(BodyRecord).count()
    records = db.query(BodyRecord).offset(skip).limit(limit).all()
    items = [
        BookModel(
            id=record.id,
            book_title=record.title,
            author=record.author,
            publish_date=record.publish_date
        )
        for record in records
    ]
    return PaginatedBooksResponse(
        total=total,
        skip=skip,
        limit=limit,
        items=items
    )

@router.post("/token")
def login(username: str = Form(...), password: str = Form(...)):
    # Replace with real authentication
    if username == "administrator" and password == "abcd1234":
        return {"access_token": "administrator_token", "token_type": "bearer"}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Incorrect username or password",
        headers={"WWW-Authenticate": "Bearer"},
    )

def get_routes():
    return router