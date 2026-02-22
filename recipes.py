
# generate random recipe button

# create web app or site to get some user interface

# structure it in different folders?

# add more recipes

from dataclasses import dataclass, field


@dataclass
class Recipe:
    site_link: str
    name: str
    ingredients: list[str]


@dataclass
class RecipeList:
    recipes: list[Recipe] = field(default_factory=list)

    def add_recipe(self, recipe: Recipe):
        self.recipes.append(recipe)

    def remove_recipe(self, name: str):
        self.recipes = [r for r in self.recipes if r.name != name]

    def search(self, keyword: str) -> list[Recipe]:
        keyword = keyword.lower()
        return [r for r in self.recipes if keyword in [i.lower() for i in r.ingredients] or keyword in r.name.lower()]


recipe_list = RecipeList()

recipe_list.add_recipe(
    Recipe(
        "https://www.instagram.com/p/CVTO8fhoYSC/",
        "Laxpasta - Mackans kost",
        ["pasta", "lax"]
    )
)

recipe_list.add_recipe(
    Recipe(
        "https://www.instagram.com/reel/Co7IshkDZjp/",
        "Tacopastagratäng - Mackans kost",
        ["taco", "pasta", "gratäng", "vegofärs", "grädde"]
    )
)

recipe_list.add_recipe(
    Recipe(
        "https://undertian.com/recept/spenatpasta-med-tomattopping/",
        "Spenatpasta - Portionen under tian",
        ["spenat", "pasta", "soltorkad tomat"]
    )
)

recipe_list.add_recipe(
    Recipe(
        "https://www.valjvego.se/recept/vegansk-jordnotsgryta-med-tofu",
        "Jordnötsgryta med tofu - Portionen under tian",
        ["jordnötssås", "tofu", "ris", "kokosmjölk", "curry"]
    )
)

recipe_list.add_recipe(
    Recipe(
        "https://www.instagram.com/reel/DRw2zA-CG0H/",
        "Sweetchiliwok - Mackans kost",
        ["sweetchili", "tofu", "ris", "soja"]
    )
)



search_results = recipe_list.search("pasta")
for r in search_results:
    print(r.name, r.site_link)



    