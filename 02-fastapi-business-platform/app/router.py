from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database import SessionLocal
import asyncio
import time
from app.schemas import (
    CustomerOut,
    CustomerCreate,
    CustomerUpdate
)

from app import crud

from app.logger import logger

router = APIRouter()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.get(
    "/customers",
    response_model=list[CustomerOut]
)

def read_customers(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    logger.info("/customers endpoint called")

    return crud.get_customers(
        db,
        skip=skip,
        limit=limit
    )


@router.get("/customers/count")
def customers_count(db: Session = Depends(get_db)):

    logger.info("/customers/count endpoint called")

    return {
        "customers": crud.get_customers_count(db)
    }


@router.get(
    "/customers/{customer_id}",
    response_model=CustomerOut
)

def read_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    logger.info(
        f"/customers/{customer_id} endpoint called"
    )

    customer = crud.get_customer(
        db,
        customer_id
    )

    if customer is None:

        logger.warning(
            f"Customer not found: {customer_id}"
        )

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.post(
    "/customers",
    response_model=CustomerOut
)

def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):

    logger.info("POST /customers called")

    return crud.create_customer(
        db,
        customer
    )


@router.put(
    "/customers/{customer_id}",
    response_model=CustomerOut
)

def update_customer(
    customer_id: int,
    customer: CustomerUpdate,
    db: Session = Depends(get_db)
):

    updated_customer = crud.update_customer(
        db,
        customer_id,
        customer.model_dump(exclude_unset=True)
    )

    if updated_customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return updated_customer


@router.delete(
    "/customers/{customer_id}"
)

def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    deleted_customer = crud.delete_customer(
        db,
        customer_id
    )

    if deleted_customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return {
        "message": "Customer deleted successfully"
    }










@router.get("/orders/count")
def orders_count(db: Session = Depends(get_db)):

    logger.info("/orders/count endpoint called")

    return {
        "orders": crud.get_orders_count(db)
    }


@router.get("/products/count")
def products_count(db: Session = Depends(get_db)):

    logger.info("/products/count endpoint called")

    return {
        "products": crud.get_products_count(db)
    }


@router.get("/employees/count")
def employees_count(db: Session = Depends(get_db)):

    logger.info("/employees/count endpoint called")

    return {
        "employees": crud.get_employees_count(db)
    }


@router.get("/offices/count")
def offices_count(db: Session = Depends(get_db)):

    logger.info("/offices/count endpoint called")

    return {
        "offices": crud.get_offices_count(db)
    }


@router.get("/payments/count")
def payments_count(db: Session = Depends(get_db)):

    logger.info("/payments/count endpoint called")

    return {
        "payments": crud.get_payments_count(db)
    }


@router.get("/orderdetails/count")
def orderdetails_count(db: Session = Depends(get_db)):

    logger.info("/orderdetails/count endpoint called")

    return {
        "orderdetails": crud.get_orderdetails_count(db)
    }


@router.get("/productlines/count")
def productlines_count(db: Session = Depends(get_db)):

    logger.info("/productlines/count endpoint called")

    return {
        "productlines": crud.get_productlines_count(db)
    }








@router.get("/overall_counts")
async def overall_counts(
    db: Session = Depends(get_db)
):

    logger.info("/overall_counts endpoint called")

    start_time = time.time()

    logger.info("Starting concurrent count queries")

    results = await asyncio.gather(

        asyncio.to_thread(
            crud.get_customers_count,
            db
        ),

        asyncio.to_thread(
            crud.get_orders_count,
            db
        ),

        asyncio.to_thread(
            crud.get_products_count,
            db
        ),

        asyncio.to_thread(
            crud.get_employees_count,
            db
        ),

        asyncio.to_thread(
            crud.get_offices_count,
            db
        ),

        asyncio.to_thread(
            crud.get_payments_count,
            db
        ),

        asyncio.to_thread(
            crud.get_orderdetails_count,
            db
        ),

        asyncio.to_thread(
            crud.get_productlines_count,
            db
        )
    )

    logger.info(
        "All concurrent tasks completed"
    )

    end_time = time.time()

    logger.info(
        f"Total response time: "
        f"{end_time - start_time:.4f} seconds"
    )

    return {
        "customers": results[0],
        "orders": results[1],
        "products": results[2],
        "employees": results[3],
        "offices": results[4],
        "payments": results[5],
        "orderdetails": results[6],
        "productlines": results[7]
    }