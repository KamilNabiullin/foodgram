from typing import Any

from django.conf import settings

from api.serializers import RecipeSerializer
from core.cache.cache_keys import recipe_detail_key, recipe_list_key
from core.cache.cache_manager import cache_manager
from core.recipe_query_service import recipe_query_service


class CachedRecipeQueryService:
    def get_recipe_data(self, recipe_id: int, context: dict[str, Any]) -> tuple[dict[str, Any], bool]:
        key = recipe_detail_key(recipe_id)
        cached = cache_manager.get(key)
        if cached is not None:
            return cached, True
        recipe = recipe_query_service.get_recipe(recipe_id)
        data = RecipeSerializer(recipe, context=context).data
        cache_manager.set(key, data, ttl=settings.REDIS_RECIPE_DETAIL_TTL)
        return data, False

    def get_recipe_list_data(self, queryset, serializer_class, context: dict[str, Any], page: Any, filters: dict[str, Any]) -> tuple[list[Any], bool]:
        key = recipe_list_key(page, filters)
        cached = cache_manager.get(key)
        if cached is not None:
            return cached, True
        data = serializer_class(queryset, many=True, context=context).data
        cache_manager.set(key, data, ttl=settings.REDIS_RECIPE_LIST_TTL)
        return data, False


cached_recipe_query_service = CachedRecipeQueryService()
