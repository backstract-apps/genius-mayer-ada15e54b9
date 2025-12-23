from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    goal_calories = Column(Integer, primary_key=False )
    goal_macros_json = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class FoodItems(Base):
    __tablename__ = 'food_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    calories = Column(Integer, primary_key=False )
    protein_g = Column(Float, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    is_custom = Column(Integer, primary_key=False )


class Recipes(Base):
    __tablename__ = 'recipes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    serving_count = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class RecipeIngredients(Base):
    __tablename__ = 'recipe_ingredients'
    recipe_id = Column(Integer, primary_key=True )
    food_item_id = Column(Integer, primary_key=True )
    quantity_g = Column(Float, primary_key=False )


class MealLogs(Base):
    __tablename__ = 'meal_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    food_item_id = Column(Integer, primary_key=False )
    quantity_servings = Column(Float, primary_key=False )
    meal_type = Column(String, primary_key=False )
    log_date_dt = Column(Date, primary_key=False )


