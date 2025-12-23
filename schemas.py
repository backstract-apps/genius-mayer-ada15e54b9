from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    goal_calories: Optional[int]=None
    goal_macros_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    goal_calories: Optional[int]=None
    goal_macros_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    user_id: Optional[int]=None
    is_custom: Optional[int]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    user_id: Optional[int]=None
    is_custom: Optional[int]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity_g: Optional[float]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity_g: Optional[float]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_servings: Optional[float]=None
    meal_type: Optional[str]=None
    log_date_dt: Optional[datetime.date]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_servings: Optional[float]=None
    meal_type: Optional[str]=None
    log_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostRecipeIngredients(BaseModel):
    recipe_id: int = Field(...)
    food_item_id: int = Field(...)
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    goal_calories: Optional[int]=None
    goal_macros_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    goal_calories: Optional[int]=None
    goal_macros_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_servings: Optional[Any]=None
    meal_type: Optional[str]=None
    log_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_servings: Optional[Any]=None
    meal_type: Optional[str]=None
    log_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    user_id: Optional[int]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    user_id: Optional[int]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: int = Field(...)
    food_item_id: int = Field(...)
    quantity_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    serving_count: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
