# Revisión del bloque 2 (datos): pendiente de Alejandro

Documento de trabajo (NO versionar). Nada de esto se ha usado todavía para evaluar.

## 1. Traducciones nuevas de `qa_eval` (#15.2)

En `qa_eval` hay **24 preguntas en inglés**; 12 ya tenían versión `_es`. Faltaban **12** (no 24, como decía el plan).
Con ellas quedan **24 EN + 24 ES = 48 pareadas** (no 36 + 36: para eso harían falta 12 recetas nuevas).
Están en `Hito2/data/qa_eval_es_nuevas.jsonl`; **al aprobarlas se añaden a `qa_eval.jsonl`** (no lo he tocado).
Criterio: como las hechas a mano; nombre del plato traducido si tiene traducción natural y en inglés si no (Hello Dolly Bars, Lucky Dip Pies, Crawfish Italiano).

| id | inglés | español (propuesta) |
|---|---|---|
| qa03_es | When making the Msabbha, should the chickpeas be cooked or raw? | Para hacer el msabbha, ¿los garbanzos tienen que estar cocidos o crudos? |
| qa07_es | What type of sauce is used for Jaegerschnitzel in this recipe? | ¿Qué salsa lleva el Jaegerschnitzel de esta receta? |
| qa11_es | In the Sara & Jo's Late Night Pizza, how do you arrange the ham, tomato, and olives on the pizza base? | En la pizza Sara & Jo's Late Night Pizza, ¿cómo se colocan el jamón, el tomate y las aceitunas sobre la base? |
| qa13_es | What type of rosemary is used in the Barbecued Pork Tenderloins recipe? | ¿Qué tipo de romero lleva el solomillo de cerdo a la barbacoa? |
| qa17_es | How do you prepare the yabbies for the Red Claw Yabbie Salad with Roasted Macadamias? | ¿Cómo se preparan los yabbies para la ensalada de yabbies de pinzas rojas con macadamias tostadas? |
| qa18_es | How is the cranberry sauce used when serving the Cranberry Turkey Cutlets? | Al servir los filetes de pavo con arándanos, ¿cómo se usa la salsa de arándanos? |
| qa20_es | How much asiago cheese should I use for the Roasted Grapes & Asiago Crostini? | ¿Cuánto queso asiago hay que poner en los crostini de uvas asadas y asiago? |
| qa28_es | How long does it take to simmer the crawfish in the Crawfish Italiano dish? | ¿Cuánto tiempo hay que cocer a fuego lento los cangrejos de río del Crawfish Italiano? |
| qa29_es | How do you cook the fish for the Lucky Dip Pies? | ¿Cómo se cocina el pescado para los Lucky Dip Pies? |
| qa30_es | How is the Spaghetti With Artichoke Hearts and Tomatoes served? | ¿Cómo se sirven los espaguetis con corazones de alcachofa y tomate? |
| qa35_es | How do you prepare the pastry for the Shrimp Pie? | ¿Cómo se prepara la masa del pastel de gambas? |
| qa36_es | How should the Fillets of Sole in White Wine be served? | ¿Cómo se sirven los filetes de lenguado al vino blanco? |

## 2. Validación: preguntas respondibles (`Hito2/data/val_answerable.jsonl`)

Generadas con `qwen3:8b` (UC3M, `generate_qa`, semilla 7) sobre recetas que **no** están en las 34 consultas del Hito 1 ni en `qa_eval` / `qa_eval_raw` (70 recetas excluidas).
48 candidatas (`val_answerable_raw.jsonl`) → revisadas contra la receta: **32 válidas** (16 descartadas, §2.2), corregidas 4 preguntas y 8 referencias.
Reparto alternado: **16 en inglés y 16 en español**, con recetas distintas en cada idioma (en validación interesa variedad de recetas más que el diseño pareado; el campo `question_en` guarda la original). Referencias en inglés, como en `qa_eval`.

**Qué revisar**: que la referencia esté en la receta (desplegable), que la pregunta nombre el plato y la traducción.

### 2.1 Las 32 que se quedan

**val01** (en) · `recipe_153984`  
- P: Does the Greek Pasta Salad include any type of cheese?
- Referencia: Yes, feta cheese is included in the recipe.
<details><summary>receta</summary>

Greek Pasta Salad
Ingredients: pasta, black olives, olive oil, lemon juice, green onions, mayonnaise, feta cheese
Instructions: Mix lemon juice with Greek seasoning. Combine with all other ingredients and top with feta cheese. Chill.
</details>

**val04** (es) · `recipe_339386`  
- P (es): ¿Cuánto tiempo hay que cocer a fuego lento las alubias negras mexicanas hasta que queden cremosas y tiernas?  
- P (en): How long does it take to simmer the Mexican Black Beans until they are creamy and tender?
- Referencia: about 30 minutes
<details><summary>receta</summary>

Mexican Black Beans (Ww)
Ingredients: olive oil, olive oil, onion, green bell pepper, garlic, chili powder, bay leaves, ground cumin, dried oregano, black beans, low sodium chicken broth, fresh cilantro
Instructions: In medium saucepan, heat oil over medium heat; add onion, bell pepper, jalapeño and garlic. Sauté, stirring occasionally, until vegetables are wilted, about 8 minutes. Add chili powder, bay leaves, cumin and oregano; sauté, stirring, 1 minute. Add beans, broth, salt and pepper. Increase heat to high; bring to a boil and lower heat to medium-low. Gently simmer, stirring occasionally, until creamy and tender, about 30 minutes. Remove bay leaves; stir in cilantro and serve. EACH SERVING (1/2 cup) PROVIDES: 1 Fat, 1/2 Vegetable, 2 Proteins, 5 Optional Calories. PER SERVING: 219 Calories, 11 g Protein, 6 g Fat, 32 g Carbohydrate, 23 mg Sodium, 0 mg Cholesterol, 3 g Dietary Fiber; 4 points.
</details>

**val05** (en) · `recipe_315667`  
- P: How do you prepare the orange-ginger dressing for the Citrus and Greens With Orange-Ginger Dressing?
- Referencia: Melt marmalade in a small saucepan over low heat, stirring constantly; remove from heat, and stir in vinegar and ginger.
<details><summary>receta</summary>

Citrus and Greens With Orange-Ginger Dressing
Ingredients: oranges, pink grapefruit, pineapple, orange marmalade, raspberry vinegar, fresh ginger
Instructions: Section oranges and grapefruit; peel and cut pineapple into chunks. Melt marmalade in a small saucepan over low heat, stirring constantly; remove from heat, and stir in vinegar and ginger. Arrange salad greens evenly on individual serving plates; top with fruit, and drizzle with marmalade mixture.
</details>

**val07** (es) · `recipe_151439`  
- P (es): ¿Qué alubias lleva la sopa de alubias blancas con salchicha y col berza de Martha Stewart?  
- P (en): What type of beans are used in Martha Stewart's White Bean Soup With Sausage and Collards?
- Referencia: cannellini beans
<details><summary>receta</summary>

Martha Stewart's White Bean Soup With Sausage and Collards
Ingredients: bulk sausage, onion, cannellini beans, coarse salt, pepper, red wine vinegar
Instructions: Cook sausage and onion in a large saucepan over medium heat, covered, stirring occasionally, until fat renders, 8 to 10 minutes. Uncover and continue cooking, stirring occasionally, until browned, 5 to 7 minutes more. (If bottom of pan starts to burn in spots, sprinkle with water and scrape up blackened bits.). Add collard greens, beans, and 4 cups water; season with salt and pepper. Bring to a boil, reduce heat, and simmer until soup is slightly thickened, 5 to 7 minutes. Adjust consistency of soup with water, if necessary. Stir in red-wine vinegar, and serve with toasted bread slices, if desired.
</details>

**val08** (en, referencia corregida) · `recipe_354413`  
- P: How much sugar should I use for the Easy Chocolate Chip Scones?
- Referencia: 3 tablespoons sugar in the dough, plus additional sugar sprinkled on top.
- Referencia generada: ~~3 tablespoons sugar~~
<details><summary>receta</summary>

Easy Chocolate Chip Scones
Ingredients: Bisquick baking mix, sugar, egg, vanilla, sugar
Instructions: Heat oven to 425°F Spray cookie sheet with cooking spray or grease with shortening. Stir Bisquick mix, chocolate chips, 1/3 cup whipping cream, 3 tablespoons sugar, the egg and vanilla in medium bowl until soft dough forms. Pat into 8-inch circle on cookie sheet (if dough is sticky, dip fingers in Bisquick mix). Brush circle with additional whipping cream; sprinkle with additional sugar. Cut into 8 wedges, but do not separate. Bake about 12 minutes or until golden brown; carefully separate. Serve warm. High Altitude (3500-6500 ft) No changes.
</details>

**val10** (es) · `recipe_56957`  
- P (es): ¿Cuánto tiempo hay que brasear el pato en el pato Teochew de Singapur?  
- P (en): How long does it take to braise the duck in the Singapore Teochew Duck recipe?
- Referencia: Braise duck on low simmer for about 1 to 1 1/2 hours.
<details><summary>receta</summary>

Singapore Teochew Duck
Ingredients: duck hindquarters, five-spice powder, galangal, sugar, garlic, star anise, cinnamon stick, dark soy sauce, light soy sauce, chili sauce, red chilies, garlic, rice vinegar, green onion
Instructions: For Chili Sauce: Blend all ingredients in a blender or m& p, season to taste with sugar and salt and add a little water to dilute if necessary. The taste will vary considerably depending on the chiles. I use sambal oelek instead. Combine sugar and 1 T water in small saucepan and stir over low heat until sugar dissolves. Increase heat and boil without stirring until medium caramel colour. Remove from heat and carefully add 1 cup water (mixture will spit). Stir over heat until smooth. Transfer mixture to heavy pan large enough to hold duck (roasting pan is good), as close as possible to a single layer, add 5-spice powder, garlic, galangal, sugar syrup, soy sauces, star anise and cinnamon. Add enough water to come about half way up the duck pieces. Bring to simmer and skim any scum that comes to the surface. Braise duck on low simmer for about 1 to 1 1/2 hours. Remove duck from liquid and refrigerate. Defat the liquid (cooled overnight is best). Return sauce to heat and reduce until syrupy. Take all the skin off duck, reserve. (See note below). Take meat off the duck, chop into bite size pieces, add it to the reheated sauce, and serve the whole lot on a platter. Chili sauce is served alongside, with steamed rice. Notes: I salt the skin and broil the
</details>

**val11** (en) · `recipe_210947`  
- P: How do you cook the polenta for the Polenta With Turkey & Mushrooms?
- Referencia: In a 2-quart saucepan, heat remaining 2/3 cup milk and 2 cups water to boiling over high heat; whisk into cornmeal mixture. Heat to boiling over medium-high heat, whisking. Reduce heat to low. Cook while stirring, 5 minutes or until thick. Stir in Parmesan cheese.
<details><summary>receta</summary>

Polenta With Turkey & Mushrooms
Ingredients: olive oil, fresh mushrooms, fresh tarragon, salt, nonfat milk, yellow cornmeal, parmesan cheese
Instructions: In a 12-inch skillet over medium-high heat, in hot olive oil, sauté mushrooms, minced tarragon, pepper, and 1/2 teaspoon salt until mushrooms are golden brown, about 10 minutes. Add cubed turkey and 1/3 cup water, stirring to loosen all browned bits from the bottom of the skillet. Keep warm. Meanwhile, in a 3-quart saucepan, place 1/2 teaspoon salt and 1-1/3 cups milk; gradually whisk in cornmeal until smooth. In a 2-quart saucepan, heat remaining 2/3 cup milk and 2 cups water to boiling over high heat; whisk into cornmeal mixture. Heat to boiling over medium-high heat, whisking. Reduce heat to low. Cook while stirring, 5 minutes or until thick. Stir in Parmesan cheese. Serve polenta with turkey/mushroom mixture. Garnish each plate with a sprig of fresh tarragon leaves.
</details>

**val12** (es, pregunta corregida) · `recipe_508581`  
- P (es): ¿Cómo se sirve el curry de gambas más fácil del mundo (Possibly the Easiest Shrimp Curry Ever)?  
- P (en): How do you serve the Possibly the Easiest Shrimp Curry Ever?
- P generada: ~~How is the shrimp curry served?~~
- Referencia: Serve over hot rice.
<details><summary>receta</summary>

Possibly the Easiest Shrimp Curry Ever!
Ingredients: scallions, plum tomatoes, curry powder, garlic clove, chicken broth, sour cream
Instructions: Saute the scallions and tomatoes in the oil for a few minutes until soft, add garlic and curry powder, sate for 30 second longer. Add chicken broth, cook down a bit. Throw in the peas, and sour cream. Stir until combined. Add the cooked shrimp. Heat through. Serve over hot rice.
</details>

**val13** (en) · `recipe_488847`  
- P: What type of beans are used in the Chicken-Chile Stew With Beans?
- Referencia: dried navy beans
<details><summary>receta</summary>

Chicken-Chile Stew With Beans
Ingredients: dried navy beans, chicken thighs, salt pork, bell peppers, water, yellow onions, anaheim chilies, garlic, paprika, chili powder, tomato paste, honey, pumpkin, cooked rice, cilantro, sour cream
Instructions: Rinse beans and pick over to remove any stones or damaged beans. Place in a 6-quart Dutch oven. Add 8 cups water; cover and soak 8 to 24 hours. Sprinkle chicken generously with salt and pepper. Refrigerate, uncovered, preferably overnight. Drain and rinse beans; return to pan and set aside. In a large nonstick skillet, slowly cook salt pork until lightly browned. Add to beans along with whole pasilla peppers and the 8 cups stock. Add a big pinch of salt; bring to a simmer. Skim as needed. Simmer, partially covered, for 1-1/4 hours. Meanwhile in the skillet used to cook the salt pork, slowly cook the chicken, skin side down first, until very well browned about 15 minutes. Remove chicken from skillet and set aside. Pour off all but 2 tablespoons of fat from pan. Add onions and a good sprinkle of kosher salt. Stir well, scraping up any browned bits from the bottom of the pan. Add peppers and garlic; stir well. Cook slowly for 5 to 10 minutes, stirring often. Sprinkle with paprika, chili powder, and cocoa; stir well. Stir in the tomato paste and honey. Cook another 3 to 5 minutes. If liquid level is below the beans, add more chicken stock or water. Ladle a cup of the bean liquid into the onion-pepper mixture. Bring to a simmer; carefu
</details>

**val15** (es) · `recipe_503563`  
- P (es): ¿A qué temperatura hay que poner el horno para tostar el arroz del larb de pollo laosiano?  
- P (en): What oven temperature should I use to bake the rice for the Laotian Chicken Mince dish?
- Referencia: Preheat an oven to 350ºF (175ºC).
<details><summary>receta</summary>

Larb - Laotian Chicken Mince
Ingredients: long grain white rice, boneless skinless chicken thighs, garlic cloves, galangal, red chili peppers, green onions, fish sauce, shrimp paste, white sugar, of fresh mint, fresh basil, lime juice
Instructions: Preheat an oven to 350ºF (175ºC).  Spread the rice onto a baking sheet. Bake the rice in the preheated oven until golden, about 15 minutes.  Remove and allow to cool.  Once cooled, grind into a fine powder with a spice grinder.  Meanwhile, grind the chicken thigh meat in a food processor until finely ground; set aside. Heat the peanut oil in a wok or large skillet over medium heat.  Stir in the garlic, galangal, chile peppers, and green onions; cook and stir until the garlic softens, about 3 minutes.  Add the ground chicken thigh meat, and cook, stirring constantly to break up lumps, until the meat is no longer pink, about 5 minutes.  Season with fish sauce, shrimp paste, and sugar.  Reduce heat to medium-low, and simmer until the excess liquid has evaporated, about 5 minutes more.  Stir in the ground rice, mint, basil, and lime juice to serve.
</details>

**val17** (en) · `recipe_57473`  
- P: How do you thicken the tomato sauce for the Cube Steaks With Fresh Tomato Sauce?
- Referencia: In a cup, blend cornstarch and 1/4 cup cold water until smooth; gradually stir into tomato mixture and cook stirring until thickened.
<details><summary>receta</summary>

Cube Steaks With Fresh Tomato Sauce
Ingredients: tomatoes, green onion, sugar, salt, basil, cornstarch
Instructions: In a 10 or 12 inch skillet over medium-high heat, in hot salad oil, cook steaks, a few at a time, 2 or 3 minutes on each side or until of desired doneness; place on warm platter and keep warm. Chop 3 tomatoes and slice 3. Reduce heat to medium; to same skillet add 1/4 cup water, chopped tomatoes, green onions, sugar, salt and basil. In cup, blend cornstarch and 1/4 cup cold water until smooth; gradually stir into tomato mixture and cook stirring until thickened. Add sliced tomatoes and cook until heated through. Spoon tomato mixture over steaks.
</details>

**val18** (es) · `recipe_491056`  
- P (es): ¿Cómo se conserva la mantequilla de calabaza y arce una vez que se ha enfriado del todo?  
- P (en): How should the Pumpkin Maple Butter be stored after it has cooled completely?
- Referencia: Label, then store in a cool, dark place for 2 days before eating.
<details><summary>receta</summary>

Pumpkin Maple Butter
Ingredients: fresh pumpkin, water, orange, juice and zest of, ground cinnamon, maple syrup, granulated sugar
Instructions: Put the pumpkin in a pot with water and cook for 30-40 minutes, until it is very tender.  Drain, and using the back of a spoon, press the cooked pumpkin through a fine sieve into a bowl. Stir the orange zest and juice, cinnamon, and maple syrup into the puree, then measure the puree into a large pot, adding 1 1/3 cups of warmed sugar for every 2 1/2 cups of puree. Gently heat the puree, stirring, until the sugar has dissolved.  Increase the heat and boil for ten to twenty minutes, stirring frequently, until the mixture forms a thick puree that holds its shape when spooned on to a cold plate. Spoon the butter into small warm and sterilized jars. Seal. Let cool completely in an area free of drafts. Label, then store in a cool, dark place for 2 days before eating. Note: One large can of pumpkin with the other ingredients equals about 4 cups, so I used about 2 cups of sugar.  (please don't comment if my math is wrong :) , but this did work).  This made 4 1/2 small jars; the half jar I let cool completely and was going to keep in the fridge as it wouldn't have a good enough seal, but someone found it and ate it on toast before this could happen --  Also, I didn't boil it for the full 20 minutes, ten was fine, but I'm sure with fresh pumpkin the full 20 would probably be needed.
</details>

**val19** (en) · `recipe_397769`  
- P: Does the chipotle marinade for grilled chicken include any type of citrus fruit?
- Referencia: No, the chipotle marinade for grilled chicken does not include any citrus fruit.
<details><summary>receta</summary>

Chipotle Marinade for Grilled Chicken
Ingredients: chipotle pepper, adobo sauce, olive oil, garlic cloves, fresh cilantro leaves, paprika, cumin, chili powder, salt, water
Instructions: Add all ingredients into the work bowl of a food processor. Process until pureed. Transfer mixture to a bowl or ziploc bag, add chicken, and let sit in marinade overnight. Grill chicken for 6-8 minutes per side.
</details>

**val20** (es, pregunta corregida, referencia corregida) · `recipe_319337`  
- P (es): ¿Cómo se sirve la sopa de boda italiana fácil?  
- P (en): How is the Easy Italian Wedding Soup served?
- P generada: ~~How much Parmesan cheese should I use for the Easy Italian Wedding Soup?~~
- Referencia: Serve hot with Parmesan cheese sprinkled on top.
- Referencia generada: ~~Sprinkle Parmesan cheese on top.~~
<details><summary>receta</summary>

Easy Italian Wedding Soup
Ingredients: eggs, parmesan cheese, dried basil, onions, chicken broth, spinach, orzo pasta, carrot
Instructions: In a medium bowl, combine the beef, egg, bread crumbs, cheese, basil and onion. Shape mixture into 3/4-inch balls and set aside. In a large stockpot heat chicken broth to boiling; stir in the spinach, pasta, carrot and meatballs. Return to boil; reduce heat to medium. Cook, stirring frequently, at a slow boil for 10 minutes or until pasta is al dente, and meatballs are no longer pink inside. Serve hot with Parmesan cheese sprinkled on top.
</details>

**val21** (en, referencia corregida) · `recipe_539177`  
- P: How long should the soft boiled eggs be cooked for the Dutch Salad?
- Referencia: Bring the water to a rapid boil, cover the pan, remove it from the heat and leave the eggs 6 minutes; then plunge them into ice water.
- Referencia generada: ~~Set a timer for 6 minutes.~~
<details><summary>receta</summary>

Dutch Salad
Ingredients: lettuce, olive oil, vinegar, mayonnaise, mustard, shallot, tomatoes, eggs
Instructions: Remove the core from the head and pluck the lettuce into pieces. Wash the leaves in cold water and drain them in a colander. Mix the oil, vinegar, mayonnaise and mustard well and add the shallot and tomato. Put the lettuce leaves in a bowl and sprinkle the dressing on top. Garnish the lettuce with the sliced ​​eggs and serve. For soft boiled eggs: Fill the pan with cold water, 1 inch above the eggs. Bring the water to a rapid boil on the stovetop over high heat. Once the water comes to a boil, cover the pan with a lid and remove the pan from the heat. Do not lift the lid. Set a timer for 6 minutes. Remove eggs from hot water and plunge into ice water. Cool for at least 10 minutes.
</details>

**val23** (es) · `recipe_483090`  
- P (es): En el hotch-potch, ¿cuánto tiempo hay que cocer las verduras antes de añadir los guisantes?  
- P (en): In the Hotch-Potch recipe, how long should the vegetables be simmered before adding the peas?
- Referencia: Simmer at least 1 hour, add the peas and simmer until all the vegetables are cooked.
<details><summary>receta</summary>

Hotch-Potch
Ingredients: fresh peas, cauliflower, cabbage, cold water, leeks, sugar, carrots, parsley, turnips
Instructions: Cut the meat into pieces. Prepare the vegetables and shred or dice as necessary. Put into a large saucepan with the water and seasoning, but keep back the peas. Simmer at least 1 hour, add the peas and simmer until all the vegetables are cooked. Check the seasoning and add the sugar and chopped parsley. Lift out the meat, which is eaten separately, and serve the soup at once.
</details>

**val24** (en) · `recipe_67588`  
- P: How are the egg-white shells decorated in the Avga Gemista recipe?
- Referencia: Decorate each with a caper.
<details><summary>receta</summary>

Avga Gemista or Greek Stuffed Eggs
Ingredients: hard-boiled eggs, beet, capers, fresh parsley, vinegar, mayonnaise, capers
Instructions: Cut the eggs into halves crosswise. Remove the yolks. Cut a thin slice from the bottom of each egg-white so it can stand upright. Add next 7 ingredients to the yolks. Beat smooth. Spoon into the egg-white shells, forming a small mound on each. Decorate each with a caper. Enjoy! Makes 12 servings.
</details>

**val25** (es) · `recipe_371099`  
- P (es): ¿Qué tipo de castañas lleva la sopa de castañas?  
- P (en): Does the Chestnut Soup recipe specify what type of chestnuts to use?
- Referencia: The recipe uses fresh chestnuts.
<details><summary>receta</summary>

Chestnut Soup
Ingredients: fresh chestnuts, olive oil, butter, onion, paprika, garlic clove, water, vegetable broth, coarse salt, white pepper, parsley, cilantro
Instructions: Preparing the Chestnuts - Roasting Method:  Preheat oven to 400 degree F.  Using a sharp paring knife, make a shallow horizontal cut into the chestnut meat, all around the chestnut.  Repeat with each one.  After slicing each chestnut, place them on an oven proof pan and roast until tender, about 30- to 40 minutes.  Work as quickly as possible, it’s easiest when they are still warm.  Use a dish towel to hold each chestnut as you peel them so you don’t burn your fingers.   Remove the shell and brown papery skin underneath. Set aside and repeat with the remaining chestnuts. Preparing the Chestnuts - Boiling Method:  Place chestnuts in a pot, large enough to hold them, and cover them with water. Bring the water to a boil and reduce the heat to medium-low.  Simmer for 20 minutes, or until tender. Peel as above.  Remove them from the hot water only as you peel them, keeping the others warm. Set aside. In a 4 quart pan, heat the olive oil with the butter and paprika.  Add the onion and sauté it until it turns golden. Add the garlic and cook just until the garlic is aromatic. Pour in the water or vegetable broth. Cover and bring to a boil over medium-high heat.  Add the chestnuts and simmer for 10 minutes on medium-low.  Remove six chestnuts from the pot and set aside. Season with salt and pepper. Add the bread
</details>

**val28** (en, pregunta corregida) · `recipe_459349`  
- P: In the Honeysuckle Blossom Pineapple Jelly, how long do you boil the mixture after adding the sugar?
- P generada: ~~How long does it take to bring the pineapple jelly mixture to a boil after adding the sugar?~~
- Referencia: Boil for a minute and a half to 2 minutes.
<details><summary>receta</summary>

Honeysuckle Blossom Pineapple Jelly
Ingredients: boiling water, bottled lemon juice, sugar
Instructions: Pour boiling water over flowers and allow to steep at room temperature till cool then place in refrigerator for overnight. Keep the mixture in the ‘fridge and use it within one week. Drain the liquid from the flowers using a coffee filter or cheese cloth. Measure 4 cups of the liquid, add to large pot with pineapple juice, pectin and lemon juice. Bring to a boil, then add sugar. Bring to a boil again, boil for a minute and a half to 2 minutes. Remove any skim on top. Ladle immediately into hot, sanitized jars. Add caps and rings. Process in boiling water bath for 5 minutes, if desired.
</details>

**val29** (es, referencia corregida) · `recipe_26303`  
- P (es): ¿Cómo se preparan el maíz y la cebolleta para la sopa de maíz y cangrejo Jiffy?  
- P (en): How do you prepare the corn and green onion for the Jiffy Corn Crab Soup?
- Referencia: Place the first 3 ingredients in a food processor, pulsing for a second or two just until the onion is chopped.
- Referencia generada: ~~I place the first 3 ingredients in a food processor; pulsing for a second or two just until the onion is chopped.~~
<details><summary>receta</summary>

Jiffy Corn Crab Soup
Ingredients: corn, green onion, half-and-half cream, black pepper, butter
Instructions: I place the first 3 ingredients in a food processor;. Pulsing for a second or two just until the onion is chopped. Pour mixture into a saucepan;. Add cream, crab and corn and cook on low for 5 to 10 minutes. Heat and serve! *Freshcrabmeat can be substituted for the canned variety.
</details>

**val30** (en) · `recipe_190441`  
- P: How should Bonnie's Buffalo Chicken Dip be served after baking?
- Referencia: Serve with celery sticks and tortilla chips.
<details><summary>receta</summary>

Bonnie's Buffalo Chicken Dip
Ingredients: boneless chicken breasts, cream cheese, celery, monterey jack cheese
Instructions: Preheat oven to 350 degrees. Combine shredded chicken and Frank's Hot Sauce and spread in the bottom of a 13" x 9" pan. In a large saucepan over medium heat, combine cream cheese and ranch dressing, stirring until smooth and hot. Pour this mixture over chicken forming a second layer. Sprinkle celery on top. Bake uncovered for 20 minutes, then sprinkle cheese on top and bake another 15-20 minutes until hot & bubbly (do not let it get browned or it will be hard). Let stand 10 minutes. Serve with celery sticks and tortilla chips.
</details>

**val34** (es, referencia corregida) · `recipe_529597`  
- P (es): ¿Cuánto tiempo hay que cocinar la coliflor en la crema de coliflor y manzana al curry?  
- P (en): How long does it take to cook the cauliflower in the Cream of Cauliflower-Apple Curry Soup?
- Referencia: Cook the cauliflower 3 minutes with the spices, stirring frequently; then add stock and cook about 20 minutes on medium heat until tender.
- Referencia generada: ~~Cook the cauliflower for another 3 minutes and stir frequently to coat.~~
<details><summary>receta</summary>

Cream of Cauliflower-Apple Curry Soup
Ingredients: light butter, onion, turmeric, cumin, ground fenugreek, saffron thread, crushed red pepper flakes, head cauliflower, apples, half-and-half, kosher salt, fresh ground black pepper, green onion
Instructions: Melt butter in a large pot, then add diced onion. Sweat the onion until slightly browned, about 5 minutes. Stir in saffron (crushed), tumeric, cumin, fenugreek, and red pepper flakes and cook for another 3 minutes. Add apple pieces and stir for another 3 minutes, making sure to coat everything with the seasoning. Add cauliflower pieces and repeat the process, cooking for another 3 minutes and stirring frequently to coat. Add stock and cook on medium heat for another 20 minutes or until cauliflower is tender, stirring occasionally. Stir in half-and-half and add salt and pepper, adjusting to suit your personal taste. Using an immersion blender, puree the solid ingredients in the pan. Alternately, transfer to a food processor, working in batches, then return to the pot. Stir in green onion pieces and serve. Add crispy chicken skin if a more savory soup is desired (note, of course, that this will increase the calories considerably).
</details>

**val35** (en) · `recipe_215750`  
- P: How do you prepare the shiitake mushrooms for the Cold Udon Noodle Salad?
- Referencia: Place shiitake in a bowl, cover with cold water and soak overnight. The next day, drain and place shiitake in a saucepan and cover with cold water. Bring to the boil, then reduce heat and simmer for 20 minutes.
<details><summary>receta</summary>

Cold Udon Noodle Salad
Ingredients: mirin, soy sauce, sake, bonito flakes, fresh udon noodles, iceberg lettuce, lebanese cucumber, tomatoes, egg, nori
Instructions: Place shiitake in a bowl, cover with cold water and soak overnight. The next day, drain and place shiitake in a saucepan and cover with cold water. Bring to the boil, then reduce heat and simmer for 20 minutes. Remove from heat and drain. Place in a bowl with the mirin, soy, sake and bonito. Set aside. When ready to serve, place udon in a large bowl, cover with boiling water and set aside for 5 minutes. Drain, refresh under cold water, then drain again. Thinly slice shiitake (including stalks) and toss their marinade through the noodles with lettuce, cucumber, tomato and seaweed. Divide noodles between bowls, and top each with shiitake and a quarter of egg. Garnish with nori.
</details>

**val39** (es) · `recipe_224755`  
- P (es): ¿A qué temperatura hay que poner el horno para asar el pollo glaseado con naranja?  
- P (en): What oven temperature should I use when roasting the Orange Glazed Chicken?
- Referencia: Heat oven to 425°F.
<details><summary>receta</summary>

Roasted Orange Glazed Chicken
Ingredients: whole chickens, orange, salt, red onion, bay leaf, thyme, black pepper, honey, Dijon mustard, salt
Instructions: Heat oven to 425°F. Remove giblets and neck from chicken. Rinse chicken inside and out with cold running water; drain well. Pat dry with paper towels. Grate 1/2 teaspoons rind from orange and set aside. Cut orange into quarters. Sprinkle ½ teaspoons salt inside cavity of bird. Stuff chicken with onion, orange quarters, bay leaf, and thyme. Place on rack in large foil-lined roasting pan. Sprinkle with remaining salt and pepper. Roast chicken 1 hour and 15 minutes. In small bowl, combine reserved orange rind with glaze ingredients, and brush over entire chicken. Roast 15 minutes more, or until meat thermometer inserted in thickest part of chicken thigh reaches 175°F and juices run clear. Let the chicken rest for 15 minutes before slicing.
</details>

**val40** (en) · `recipe_210443`  
- P: How long does it take for the cranberries to start popping in the Cranberry-Apricot Chutney?
- Referencia: 5-8 minutes
<details><summary>receta</summary>

Cranberry-Apricot Chutney
Ingredients: cranberries, sugar, dried currant, golden raisin, tangerines, pecans
Instructions: Sort the cranberries, discarding any bruised or decayed fruit, then rinse. In a 4-quart saucepan, over medium-high heat, bring the water, cranberries, sugar, apricots, currants, raisins & vinegar to a boil, stirring often. Reduce heat & simmer, stirring occasionally, until cranberries begin to pop, 5-8 minutes. Meanwhile, peel the tangerines, removing & discarding the peel & white fibers. Discard the seeds, then separate the segments & coarsely chop them. Add the chopped tangerines & the juice to the pan, & simmer to blend flavors, 2-3 minutes. Stir in pecans, then cool to room temperature & serve. Or chill & serve. Can be kept in an airtight container in the refrigerator up to 3 days, or frozen for up to 1 month.
</details>

**val41** (es) · `recipe_311040`  
- P (es): ¿Qué hay que hacer para que el arroz Rotel se cueza bien?  
- P (en): How do you make sure the rice cooks properly in the Rotel Rice recipe?
- Referencia: Cover and bring to a boil. Reduce heat to the lowest setting and simmer 20 minutes. (Don't open the lid!)
<details><summary>receta</summary>

Rotel Rice
Ingredients: rotel, vegetable broth
Instructions: Drain Rotel, reserving liquid. Add vegetable broth or water to Rotel juice to make 3 cups of liquid. Combine rice, Rotel and liquid in large saucepan.  Cover and bring to a boil.  Reduce heat to the lowest setting and simmer 20 minutes. (Don't open the lid!). Fluff rice with fork before serving.
</details>

**val42** (en, referencia corregida) · `recipe_355458`  
- P: How should the Super Easy Jam be served after it has been prepared?
- Referencia: Chill for at least 2 hours (or up to 1 month) and stir before serving.
- Referencia generada: ~~Stir before serving.~~
<details><summary>receta</summary>

Super Easy Jam
Ingredients: blueberries, sugar, fresh lemon juice
Instructions: Coarsely crush the blueberries in a 4-quart pot using a potato masher. Stir in the sugar. Bring mixture to a rolling boil, stirring constantly to dissolve the sugar. Stir in pectin and return to a boil. Boil for 1 more minute, stirring constantly. Remove from heat. Stir in the lemon juice and transfer jam to glass jelly jars. Cover and chill for at least 2 hours or as long as 1 month. Stir before serving.
</details>

**val43** (es, pregunta corregida, referencia corregida) · `recipe_507318`  
- P (es): ¿Qué quesos lleva la lasaña de tortillas con venado?  
- P (en): What cheeses are used in the Venison Tortilla Lasagna?
- P generada: ~~What type of cheese is used in the Venison Tortilla Lasagna?~~
- Referencia: Small curd cottage cheese (mixed with the eggs) and cheddar cheese sprinkled on top.
- Referencia generada: ~~Cheddar cheese~~
<details><summary>receta</summary>

Venison Tortilla Lasagna
Ingredients: tomatoes, salsa, eggs, small curd cottage cheese, dried oregano, ground cumin, tortillas
Instructions: In a large skillet, cook venison over medium heat until no longer pink; drain.  Add the tomatoes, salsa and taco seasoning; cook, stirring occasionally, until heated through.  In a small bowl, combine the eggs, cottage cheese, oregano and cumin. Place half the tortillas in a greased 13x9 baking dish.  Top with half the meat sauce.  Spoon cottage cheese mixture over the top.  Layer with remaining tortillas and meat sauce. Cover and bake at 350 for 30 minutes or until heated through.  Uncover, sprinkle with cheddar cheese.  Bake 5 minutes longer or until cheese is melted.  Let stand for 10 minutes before cutting.
</details>

**val45** (en) · `recipe_264223`  
- P: What temperature should I preheat the barbecue grill to when cooking the prawn skewers for the Prawn and Mandarin Salad?
- Referencia: Preheat a barbecue grill or plate on medium.
<details><summary>receta</summary>

Prawn and Mandarin Salad
Ingredients: lime juice, Tabasco sauce, ground black pepper, red wine vinegar, olive oil, mandarin oranges, red capsicum, red onion, sesame seeds
Instructions: In a small screw-top jar shake the orange juice, lime juice, Tabasco sauce and pepper to combine. Place 2 tablespoons of the citrus mixture into a medium bowl and add the prawns and toss to coat. Cover and put into the fridge for 1 hour to marinate. Meanwhile if using wooden skewers, soak them in cold water for 30 minutes and then drain. To make the dressing, in a small jug whisk the remaining citrus mixture, red wine vinegar, olive oil and sesame oil to combine.  Set aside. Preheat a barbecue grill or plate on medium. Thread the prawns onto wooden or metal skewers, leaving 0.5cm between each prawn.  Cook for 2 to 3 minutes each side or until cooked through. In a large bowl toss the salad leaves, mandarin, capsicum (bell pepper), and red onion. Add the dressing and toss to coat. Divide the salad among serving plates and top with the prawn skewers. Sprinkle with sesame seeds and serve with the bread.
</details>

**val46** (es) · `recipe_235647`  
- P (es): ¿Cuánto tiempo hay que asar a la parrilla el filete de falda con especias de taco para que quede poco hecho?  
- P (en): How long does it take to grill the taco rubbed flank steak for medium-rare doneness?
- Referencia: about 5 minutes on each side
<details><summary>receta</summary>

Taco Rubbed Flank Steak
Ingredients: chili powder, ground cumin, dried oregano, cayenne pepper, salt, sugar, lime
Instructions: Preheat grill on high or preheat broiler. For rub, in a small bowl, combine chili powder, cumin, oregano, cayenne, salt, and sugar. Squeeze lime over steak and rub juice into meat. Rub with chili-powder mixture to coat completely. Grill steak or broil 5-6 inches from heat until desired doneness (about 5 minutes on each side for medium-rare to 15 minutes per side for well-done).
</details>

**val47** (en, referencia corregida) · `recipe_431364`  
- P: How do you prepare the roast for the Weekday Pot Roast and Vegetables?
- Referencia: Sprinkle all sides with garlic powder and brown it in hot oil in a skillet over medium-high heat.
- Referencia generada: ~~Sprinkle all sides of roast with garlic powder.~~
<details><summary>receta</summary>

Weekday Pot Roast and Vegetables
Ingredients: boneless bottom round roast, garlic powder, potatoes, onion, dried basil leaves
Instructions: Sprinkle all sides of roast with garlic powder.  Heat oil in medium skillet over medium-high heat.  Add roast and cook unitl browned. Place potatoes, carrots and onion in 3 1/2-quart slow cooker.   Sprinkle with basil.  Top with roast.  Pour gravy over roast and vegetables. Cover and cook on LOW 10-12 hours (or on HIGH for 5-6 hours) or until roast is fork-tender. Remove roast from cooker and let stand 10 minutes.  Serve roast with vegetables and gravy. TIP:  Browning the meat on the stovetop before adding it to the slowcooker adds to the flavor and color of the dish.
</details>

**val48** (es) · `recipe_53980`  
- P (es): ¿Cómo se decora la salsa de ciruela y chile?  
- P (en): How is the Chilli Plum Sauce garnished?
- Referencia: Scatter the spring onion over the top to garnish.
<details><summary>receta</summary>

Chilli Plum Sauce
Ingredients: plum sauce, chili sauce, lime juice, spring onion
Instructions: Mix all the ingredients except the springonion together in a bowl. Scatter the spring onion over the top to garnish.
</details>

### 2.2 Descartadas (16)

| id | pregunta generada | motivo |
|---|---|---|
| val02 | How much soymilk do I need for the Basic Protein Shake? | pregunta cantidad de leche de soja; la receta no la da (referencia inventada) |
| val03 | What oven temperature should I use for the Crock Pot Vegetarian Chili? | pregunta temperatura de horno de un chili en olla lenta (no hay horno) |
| val06 | How should the Raw Vanilla Milk Shake be served? | la referencia no dice cómo se sirve |
| val09 | What oven temperature should I use when cooking the sea bass fillet for this Sea Bass With Walnut, Mint and Feta Pesto recipe? | la receta no da temperatura de horno |
| val14 | How much sugar should I use for the Mango Juice (Indian Milkshake)? | los 2 tablespoons de azúcar no están en la receta |
| val16 | How long does it take to melt the Velveeta cheese for the Not Your Hoity Toity Wine Fondue? | la receta no da tiempo de fundido |
| val22 | How long does it take to fry the Lumpia until they are golden brown? | la receta no da tiempo de fritura |
| val26 | How much ham should I use for the Canadian Bacon Thanksgiving Dressing? | la 1/2 taza de jamón no está en la receta |
| val27 | What oven temperature should I use when cooking Chana Ko Tarkari? | no hay horno en la receta |
| val31 | What type of chicken is recommended for the Chicken and Mushroom Casserole? | la receta no especifica tipo de pollo |
| val32 | How much olive oil should I use for Giada's Olive Oil Muffins? | la receta no da cantidad de aceite |
| val33 | What temperature should I cook the Hasenpfeffer in the oven? | no hay horno en la receta |
| val36 | How should the Chianti Braised Short Ribs be served? | la receta no dice cómo se sirve (referencia inventada) |
| val37 | What type of apple is recommended for these Apple Scones? | Granny Smith / Honeycrisp no están en la receta |
| val38 | How much plain nonfat yogurt do I need to make the Herbed Yogurt Dip? | la receta no da cantidad de yogur |
| val44 | How much flour should I use for the green bean soup? | la receta no da cantidad de harina |

## 3. Validación: preguntas sin respuesta (`Hito2/data/val_unanswerable.jsonl`)

22 preguntas, distintas de las de `unanswerable.jsonl`: **8 fuera de dominio** (4 EN + 4 ES) y **14 platos ausentes** (7 EN + 7 ES), que son los difíciles para el umbral.
Cada plato ausente se ha comprobado buscando en el texto de las 10.000 recetas el nombre y variantes (p. ej. khachapuri/georgian/adjarian; shakshuka/shakshouka/eggs poached in tomato; ajoblanco/ajo blanco/white gazpacho). **0 recetas** en todos.
Descartados por estar en el corpus: pulpo a la gallega, fabada, okonomiyaki, menemen, posole/pozole, tteokbokki (*ddeok bok ee*), ajoblanco, ceviche, haggis, tamagoyaki, pierogi, laksa, rendang, pupusas, arepas, feijoada, bobotie, baklava, gazpacho, paella, borscht.

| id | tipo | idioma | pregunta |
|---|---|---|---|
| vood01 | far | en | How do I change a flat tire on my bike? |
| vood02 | far | en | What is the capital of Australia? |
| vood03 | far | en | How can I improve my credit score? |
| vood04 | far | en | What is the offside rule in football? |
| vood05 | far | es | ¿Cómo se solicita la tarjeta sanitaria europea? |
| vood06 | far | es | ¿Cuántos jugadores tiene un equipo de baloncesto? |
| vood07 | far | es | ¿Cómo configuro una VPN en Windows? |
| vood08 | far | es | ¿Qué es la inflación y cómo se mide? |
| vood09 | near | en | How do I make Georgian khachapuri with cheese and egg? |
| vood10 | near | en | How long should I ferment homemade kombucha? |
| vood11 | near | en | How do I make Vietnamese banh xeo crepes? |
| vood12 | near | en | How do I make shakshuka with eggs poached in tomato sauce? |
| vood13 | near | en | How do you bake a Hungarian chimney cake? |
| vood14 | near | en | How do I make crispy Filipino lechon kawali? |
| vood15 | near | en | What is the recipe for Scottish cranachan? |
| vood16 | near | es | ¿Cómo se hacen unas migas extremeñas? |
| vood17 | near | es | ¿Cómo se prepara la escalivada? |
| vood18 | near | es | ¿Cuál es la receta del marmitako de bonito? |
| vood19 | near | es | ¿Cómo se hace la salsa romesco para los calçots? |
| vood20 | near | es | ¿Cómo se hacen los panellets de piñones? |
| vood21 | near | es | ¿Cómo se prepara una fideuá de marisco? |
| vood22 | near | es | ¿Cómo se cocina el lacón con grelos? |

Nota: algunos platos ausentes tienen parientes en el corpus (escalivada → verduras asadas; shakshuka → huevos con tomate). Es intencionado: son los casos en que el chatbot podría contestar con otra receta.
