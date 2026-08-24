from sqlalchemy.orm import Session

from app.models import Customer

from app.schemas import CustomerCreate

from app.logger import logger

from sqlalchemy import text


def get_customers(
    db: Session,
    skip: int = 0,
    limit: int = 10
):

    logger.info("Fetching customers")

    return (
        db.query(Customer)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_customer(
    db: Session,
    customer_id: int
):

    logger.info(f"Fetching customer {customer_id}")

    return (
        db.query(Customer)
        .filter(Customer.customerNumber == customer_id)
        .first()
    )


def create_customer(
    db: Session,
    customer: CustomerCreate
):

    logger.info("Creating customer")

    db_customer = Customer(
        **customer.model_dump()
    )

    db.add(db_customer)

    db.commit()

    db.refresh(db_customer)

    logger.info("Customer created successfully")

    return db_customer


def update_customer(
    db: Session,
    customer_id: int,
    updated_data: dict
):

    logger.info(f"Updating customer {customer_id}")

    customer = (
        db.query(Customer)
        .filter(Customer.customerNumber == customer_id)
        .first()
    )

    if customer is None:
        return None

    for key, value in updated_data.items():
        setattr(customer, key, value)

    db.commit()

    db.refresh(customer)

    logger.info("Customer updated successfully")

    return customer


def delete_customer(
    db: Session,
    customer_id: int
):

    logger.info(f"Deleting customer {customer_id}")

    customer = (
        db.query(Customer)
        .filter(Customer.customerNumber == customer_id)
        .first()
    )

    if customer is None:
        return None

    db.delete(customer)

    db.commit()

    logger.info("Customer deleted successfully")

    return customer




def get_customers_count(db):

    logger.info("Counting customers")

    result = db.execute(
        text("SELECT COUNT(*) FROM customers")
    )

    count = result.scalar() or 0

    logger.info(f"Customers count: {count}")

    return count


def get_orders_count(db):

    logger.info("Counting orders")

    result = db.execute(
        text("SELECT COUNT(*) FROM orders")
    )

    count = result.scalar() or 0

    logger.info(f"Orders count: {count}")

    return count


def get_products_count(db):

    logger.info("Counting products")

    result = db.execute(
        text("SELECT COUNT(*) FROM products")
    )

    count = result.scalar() or 0

    logger.info(f"Products count: {count}")

    return count


def get_employees_count(db):

    logger.info("Counting employees")

    result = db.execute(
        text("SELECT COUNT(*) FROM employees")
    )

    count = result.scalar() or 0

    logger.info(f"Employees count: {count}")

    return count


def get_offices_count(db):

    logger.info("Counting offices")

    result = db.execute(
        text("SELECT COUNT(*) FROM offices")
    )

    count = result.scalar() or 0

    logger.info(f"Offices count: {count}")

    return count


def get_payments_count(db):

    logger.info("Counting payments")

    result = db.execute(
        text("SELECT COUNT(*) FROM payments")
    )

    count = result.scalar() or 0

    logger.info(f"Payments count: {count}")

    return count


def get_orderdetails_count(db):

    logger.info("Counting orderdetails")

    result = db.execute(
        text("SELECT COUNT(*) FROM orderdetails")
    )

    count = result.scalar() or 0

    logger.info(f"Orderdetails count: {count}")

    return count


def get_productlines_count(db):

    logger.info("Counting productlines")

    result = db.execute(
        text("SELECT COUNT(*) FROM productlines")
    )

    count = result.scalar() or 0

    logger.info(f"Productlines count: {count}")

    return count