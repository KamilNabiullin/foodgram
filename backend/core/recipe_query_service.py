from recipes.models import Recipe


class RecipeQueryService:
    def get_recipe(self, recipe_id: int) -> Recipe:
        return Recipe.objects.select_related("author").prefetch_related(
            "tags", "ingredients"
        ).get(id=recipe_id)

    def get_recipes_queryset(self):
        return Recipe.objects.select_related("author").prefetch_related(
            "tags", "ingredients"
        ).all()


recipe_query_service = RecipeQueryService()
