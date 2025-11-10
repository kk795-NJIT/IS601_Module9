# main.py

from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field, field_validator
from fastapi.exceptions import RequestValidationError
from sqlalchemy.orm import Session
from typing import List, Optional
from app.operations import add, subtract, multiply, divide
from app.database import get_db, init_db, User, Calculation
import uvicorn
import logging
import sys

# Setup comprehensive logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

app = FastAPI(title="FastAPI Calculator with Database", version="2.0.0")

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    logger.info("Starting up - Initializing database")
    init_db()
    logger.info("Database initialized successfully")

# Setup templates directory
templates = Jinja2Templates(directory="templates")

# Pydantic model for request data
class OperationRequest(BaseModel):
    a: float = Field(..., description="The first number")
    b: float = Field(..., description="The second number")
    user_id: Optional[int] = Field(1, description="User ID (defaults to 1 for alice)")

    @field_validator('a', 'b')
    def validate_numbers(cls, value):
        if not isinstance(value, (int, float)):
            raise ValueError('Both a and b must be numbers.')
        return value

# Pydantic model for successful response
class OperationResponse(BaseModel):
    result: float = Field(..., description="The result of the operation")
    saved: bool = Field(..., description="Whether the calculation was saved to database")
    calculation_id: Optional[int] = Field(None, description="ID of saved calculation")

# Pydantic model for calculation history
class CalculationHistory(BaseModel):
    id: int
    operation: str
    operand_a: float
    operand_b: float
    result: float
    timestamp: str
    username: str

    class Config:
        from_attributes = True

# Pydantic model for error response
class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")

# Custom Exception Handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTPException on {request.url.path}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Extracting error messages
    error_messages = "; ".join([f"{err['loc'][-1]}: {err['msg']}" for err in exc.errors()])
    logger.error(f"ValidationError on {request.url.path}: {error_messages}")
    return JSONResponse(
        status_code=400,
        content={"error": error_messages},
    )

@app.get("/")
async def read_root(request: Request):
    """
    Serve the index.html template.
    """
    logger.info("GET / - Serving homepage")
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/add", response_model=OperationResponse, responses={400: {"model": ErrorResponse}})
async def add_route(operation: OperationRequest, db: Session = Depends(get_db)):
    """
    Add two numbers and save to database.
    """
    logger.info(f"POST /add - Adding {operation.a} + {operation.b}")
    try:
        result = add(operation.a, operation.b)
        
        # Save to database
        calc = Calculation(
            operation="add",
            operand_a=operation.a,
            operand_b=operation.b,
            result=result,
            user_id=operation.user_id
        )
        db.add(calc)
        db.commit()
        db.refresh(calc)
        
        logger.info(f"Add operation successful and saved: {operation.a} + {operation.b} = {result} (ID: {calc.id})")
        return OperationResponse(result=result, saved=True, calculation_id=calc.id)
    except Exception as e:
        logger.error(f"Add Operation Error: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/subtract", response_model=OperationResponse, responses={400: {"model": ErrorResponse}})
async def subtract_route(operation: OperationRequest, db: Session = Depends(get_db)):
    """
    Subtract two numbers and save to database.
    """
    logger.info(f"POST /subtract - Subtracting {operation.a} - {operation.b}")
    try:
        result = subtract(operation.a, operation.b)
        
        # Save to database
        calc = Calculation(
            operation="subtract",
            operand_a=operation.a,
            operand_b=operation.b,
            result=result,
            user_id=operation.user_id
        )
        db.add(calc)
        db.commit()
        db.refresh(calc)
        
        logger.info(f"Subtract operation successful and saved: {operation.a} - {operation.b} = {result} (ID: {calc.id})")
        return OperationResponse(result=result, saved=True, calculation_id=calc.id)
    except Exception as e:
        logger.error(f"Subtract Operation Error: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/multiply", response_model=OperationResponse, responses={400: {"model": ErrorResponse}})
async def multiply_route(operation: OperationRequest, db: Session = Depends(get_db)):
    """
    Multiply two numbers and save to database.
    """
    logger.info(f"POST /multiply - Multiplying {operation.a} * {operation.b}")
    try:
        result = multiply(operation.a, operation.b)
        
        # Save to database
        calc = Calculation(
            operation="multiply",
            operand_a=operation.a,
            operand_b=operation.b,
            result=result,
            user_id=operation.user_id
        )
        db.add(calc)
        db.commit()
        db.refresh(calc)
        
        logger.info(f"Multiply operation successful and saved: {operation.a} * {operation.b} = {result} (ID: {calc.id})")
        return OperationResponse(result=result, saved=True, calculation_id=calc.id)
    except Exception as e:
        logger.error(f"Multiply Operation Error: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/divide", response_model=OperationResponse, responses={400: {"model": ErrorResponse}})
async def divide_route(operation: OperationRequest, db: Session = Depends(get_db)):
    """
    Divide two numbers and save to database.
    """
    logger.info(f"POST /divide - Dividing {operation.a} / {operation.b}")
    try:
        result = divide(operation.a, operation.b)
        
        # Save to database
        calc = Calculation(
            operation="divide",
            operand_a=operation.a,
            operand_b=operation.b,
            result=result,
            user_id=operation.user_id
        )
        db.add(calc)
        db.commit()
        db.refresh(calc)
        
        logger.info(f"Divide operation successful and saved: {operation.a} / {operation.b} = {result} (ID: {calc.id})")
        return OperationResponse(result=result, saved=True, calculation_id=calc.id)
    except ValueError as e:
        logger.error(f"Divide Operation Error: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Divide Operation Internal Error: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal Server Error")

# New endpoints for database operations
@app.get("/calculations", response_model=List[CalculationHistory])
async def get_all_calculations(db: Session = Depends(get_db)):
    """
    Get all calculations with user information.
    """
    logger.info("GET /calculations - Retrieving all calculations")
    calculations = db.query(Calculation).join(User).all()
    
    result = [
        CalculationHistory(
            id=calc.id,
            operation=calc.operation,
            operand_a=calc.operand_a,
            operand_b=calc.operand_b,
            result=calc.result,
            timestamp=calc.timestamp.isoformat(),
            username=calc.user.username
        )
        for calc in calculations
    ]
    
    logger.info(f"Retrieved {len(result)} calculations")
    return result

@app.get("/calculations/user/{user_id}", response_model=List[CalculationHistory])
async def get_user_calculations(user_id: int, db: Session = Depends(get_db)):
    """
    Get all calculations for a specific user.
    """
    logger.info(f"GET /calculations/user/{user_id} - Retrieving calculations for user {user_id}")
    
    # Check if user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")
    
    calculations = db.query(Calculation).filter(Calculation.user_id == user_id).all()
    
    result = [
        CalculationHistory(
            id=calc.id,
            operation=calc.operation,
            operand_a=calc.operand_a,
            operand_b=calc.operand_b,
            result=calc.result,
            timestamp=calc.timestamp.isoformat(),
            username=user.username
        )
        for calc in calculations
    ]
    
    logger.info(f"Retrieved {len(result)} calculations for user {user.username}")
    return result

@app.get("/users")
async def get_users(db: Session = Depends(get_db)):
    """
    Get all users with their calculation count.
    """
    logger.info("GET /users - Retrieving all users")
    users = db.query(User).all()
    
    result = [
        {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "created_at": user.created_at.isoformat(),
            "calculation_count": len(user.calculations)
        }
        for user in users
    ]
    
    logger.info(f"Retrieved {len(result)} users")
    return result

if __name__ == "__main__":
    logger.info("Starting FastAPI Calculator Application")
    uvicorn.run(app, host="127.0.0.1", port=8000)
