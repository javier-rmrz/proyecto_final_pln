# Comprobación manual del juez (Hito 2, §5.2)

Material para la revisión manual de la muestra de 15 respuestas: para cada una, la pregunta, la respuesta del chatbot y los fragmentos que tenía el LLM en el contexto. Criterios:

- **humano_fiel** = `si` si **todo** lo que afirma la respuesta está en los fragmentos del contexto (una traducción fiel cuenta como apoyada); `no` si afirma algo que no está o lo contradice.
- **humano_relevante** = `si` si la respuesta atiende a lo que se pregunta (aunque sea incompleta); `no` si habla de otra cosa o no responde.

Los veredictos están en `data/judge_check.csv` (columnas `humano_fiel`, `humano_relevante`, `revisor` y `comentario`). El del juez se guarda aparte, en `results/judge_sample.csv`, para que no influyera en la revisión. La §5.2 del notebook cruza ambos ficheros y cuenta las coincidencias.

La respuesta de referencia se incluyó solo como ayuda: la fidelidad se juzga contra el **contexto**, no contra la referencia.


---

## 1. qa02_es

**Pregunta:** ¿Cuánto tiempo hay que dejar los nuggets de mero en la nevera con el suero de mantequilla y la salsa picante?

**Respuesta del chatbot:**

> Dejar los nuggets de mero en la nevera con el suero de mantequilla y la salsa picante durante 30-60 minutos [recipe_102693_c00].

**Referencia (ayuda):** Refrigerate 30-60 minutes.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_102693_c00] Grouper Nuggets</summary>

Grouper Nuggets  
Ingredients: buttermilk, egg, black pepper, canola oil  
Instructions: Cut the grouper fillets in half lengthwise. Then cut into 1 inch strips.  (use scissors). Place nuggets of grouper in a bowl with the buttermilk and hot sauce. Refrigerate 30-60 minutes. Heat oil in a pot or heat your electric fryer. Using your hand, strain out the buttermilk and then crack the egg into the bowl. Mix the egg around. Put the crackers, garlic salt, and pepper into a food processor and process until pretty finely ground.  (not too fine). Put the crackers onto a plate and coat the nuggets one at a time, dropping into the hot oil as you go. These fry up really quick (in like 2 minutes). Serve with cocktail sauce.

</details>

<details><summary>[recipe_230287_c00] Mackerel With Fennel - Wales</summary>

Mackerel With Fennel - Wales  
Ingredients: fennel, butter  
Instructions: Clean the fish thoroughly and score across in two places.  Sprinkle with chopped fennel, leaving 1 teaspoon fennel for the sauce. Season with salt and pepper. Brush with melted butter.  Brush also some aluminum foil or grill pan with a little butter, so the fish doesn't stick while cooking. Place the fish under the grill, and cook for 5 - 6 minutes on each side, very near the grill to start with and further away when the skin is sealed and crisp. Serve with fennel sauce, which you make by adding 1 teaspoon chopped fennel to 1/2 pint white roux sauce.

</details>

<details><summary>[recipe_532669_c00] Tin Mackerel and Boiled Dumplings</summary>

Tin Mackerel and Boiled Dumplings  
Ingredients: all-purpose flour, salt, unsalted butter, fresh thyme, scotch bonnet pepper, onion, green bell pepper, scallion, plum tomato, ground black pepper  
Instructions: For the dumplings: Combine the flour, 1/2 teaspoon salt and 1 cup water in a bowl. Mix with your fingers until the water is incorporated and a shaggy dough forms. Do not overwork. Form into a log and roll between your hands until somewhat smooth. Set aside to rest. Bring a pot of water to a boil. Add a pinch of salt and a little bit of oil. Pull a golf ball-size piece of dough from the log. Form into a ball, then flatten into a disc with the palm of your hand. The center should have a dent and be slightly thinner than the edges. Repeat with the remaining dough to make more dumplings. Drop the dumplings into the water and simmer until the dumplings float to the surface, 30 to 40 minutes. Transfer to a plate with a slotted spoon. For the mackerel: While the dumplings are cooking, melt the butter in a large skillet over medium-high heat. Add the thyme, chiles, onions, bell peppers, scallions and tomatoes and sprinkle with black pepper and all-purpose seasoning. Cook, stirring often, until the vegetables are tender, 2 to 3 minutes. Stir in the mackerel and its sauce and cook until heated through, about 3 more minutes. Serve the mackerel with the dumplings.

</details>

<details><summary>[recipe_472609_c00] Moroccan-Style Mackerel</summary>

Moroccan-Style Mackerel  
Ingredients: lemon juice, tomatoes, onion, pepper, broad beans, couscous, apricots, parsley  
Instructions: Preheat the oven to 190C/170C Fan/Gas 5. Cut the heads off the mackerel by making a cut on one side, behind the gills, through to the back bone. Cut the other side in the same way. Cut through the bone and discard the head. Remove the fins using kitchen scissors. Rinse the fish under cold water, inside and out, and pat dry with kitchen paper. Using a small sharp knife, make diagonal cuts in the flesh on both sides of the fish. In a bowl, mix the Moroccan-style seasoning with the lemon juice to make a paste. Set half aside and, using a teaspoon, carefully press the rest into the cuts in the mackerel. Put the spiced fish in an ovenproof dish and bake in the oven for 25 minutes. Put the cherry tomatoes on a baking tray and cook on a different shelf for the last 10 minutes. Heat the oil in a pan and cook the onion until soft. Add the pepper and cook for another 2 minutes, then stir in the reserved seasoning. Add the broad beans and stock, then heat until boiling. Cover and simmer for 5 minutes. Add the couscous and apricots, and heat until simmering. Remove from the heat, cover the pan, and set aside for 10 minutes. Fluff up the couscous mixture with a fork and stir in the parsley. Serve with the fish.

</details>

<details><summary>[recipe_206475_c00] Lemon & Honey Marinated Mahi-Mahi W/ Glaze</summary>

Lemon & Honey Marinated Mahi-Mahi W/ Glaze  
Ingredients: mahi mahi fillets, honey, red wine vinegar, garlic cloves, lemon juice, hoisin sauce, olive oil, black pepper, salt, ginger powder  
Instructions: Butterfly cut the mahi-mahi fillets so that they are no more than 1/3 to 1/2 inches (80 to 125 mm) thick. In a small bowl combine the red wine vinegar, honey, garlic, and hoisin sauce. Stir until uniform. Place both the fish and sauce in a large bag and marinate in the fridge for no more than 20 minutes, making sure to coat the fillets evenly. *Marinating for longer than 20 minutes will start to break down the proteins in the fish.  Trust me, you want to avoid that. When the fillets are done marinating remove them from the bag and set them aside for now.  Reserve the marinade in the bag or a small bowl, you'll use it later. Heat a medium sized skillet or wok on medium-high heat for 30 seconds (or until a drop of water will instantly boil when added to the pan). Add the olive oil and coat the pan evenly. As soon as the pan's hot and coated add the fillets.  Then sprinkle half of the salt, black pepper, and ginger powder onto the fillets, making sure to cover as much of the meat as possible. Let the fillets cook undisturbed for about 30 seconds or until you notice the edges of the meat beginning to whiten. Cook the fillets until their bottom sides start to caramelize and turn a light golden color (1-2 minutes); flip. Sprinkle the remaining salt, black pepper, and ginger powder onto the fillets and continue cooking until each side is golden and each fillet flakes (2-4 minutes, depending on thickness). Remove the fillets to a serving plate and cover. Add the reserved marinade to the pan and simmer on low heat until the resulting glaze turns a light golden-brown (1-3 minutes).  *Make sure to scrape the bottom of the pan to add the fillet drippings to the glaze. Spoon the glaze over each fillet and serve.

</details>

---

## 2. qa03

**Pregunta:** When making the Msabbha, should the chickpeas be cooked or raw?

**Respuesta del chatbot:**

> The chickpeas should be hot, almost steaming [recipe_434826_c00]. This implies that they are cooked.

**Referencia (ayuda):** The chickpeas should be hot, almost steaming.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_434826_c00] Msabbha</summary>

Msabbha  
Ingredients: chickpeas, tahini, olive oil, parsley, salt, paprika, garlic  
Instructions: The chickpeas should be hot, almost steaming.  Mix the chickpeas and the hummous gently together and add the tahini. Spread into a plate and pour the olive oil all over, and scatter with the parsley, salt, paprika, and freshly minced garlic. Served with pita bread!

</details>

<details><summary>[recipe_305985_c00] Aromatic Chickpea Tagine (Tagine Bil Hummus)</summary>

Aromatic Chickpea Tagine (Tagine Bil Hummus)  
Ingredients: dried garbanzo beans, olive oil, saffron thread, paprika, ground cumin, ground ginger, ground cinnamon, tomatoes, red onion, cilantro, parsley  
Instructions: Cook the chickpeas in boiling water until tender. Drain, and peel if liked. *I may try this with 2 cans of cooked chickpeas. Heat the oil in a large saucepan, stir in the saffron and other spices and cook until fragrant. Add the tomatoes, onion, cilantro, parsley, chickpeas, and seasoning. Cover and heat through gently for about 15 minutes, stirring occasionally.

</details>

<details><summary>[recipe_221947_c00] Mazza's Hummus</summary>

Mazza's Hummus  
Ingredients: dried garbanzo beans, water, salt, garlic cloves, lemon juice, tahini sesame butter, olive oil  
Instructions: Place chickpeas in a large bowl. Cover with cold water and place in the refrigerator. Soak for at least 24 hours or until tender. (You should be able to bite through a pea.) Drain. Place in a large pot and cover with two to three inches of water. Add 1 teaspoon salt. Bring to a boil. Reduce heat and simmer 2 to 3 hours or more until peas are soft and there is about 1 inch of thick broth. Add boiling water during cooking if water level gets to low. (This cooking process works well in a slow cooker.) When peas are soft, drain, reserving cooking liquid. For one batch of hummus place 2 cups softened peas, garlic, lemon juice, and tahini in the bowl of a food processor. Process adding broth a little at a time until well combined and creamy. Season with salt. Taste, add more salt and/or lemon juice, if necessary. Scrape into a serving bowl and drizzle with a little bit of olive oil. If you plan to make the hummus ahead of time, it should be slightly thinner than you want, as it will firm up as it sits. Place remaining cooked peas in a container with a tight-fitting lid. Cover with some of the cooking broth. Place in the freezer for later use. Other tips from Mazza's owner: The key is to use the dried beans and soak them. Don't use canned. Use tahini purchased at a Middle Eastern market. It will probably be fresher than those found at a grocery store. And one final tip for getting the hummus the "creamy" consistency: start by mixing the drier ingredients first. Then slowly add cooking liquid until it reaches the texture you want.

</details>

<details><summary>[recipe_219899_c00] Ethiopian Chickpea Wat</summary>

Ethiopian Chickpea Wat  
Ingredients: extra virgin olive oil, red onion, carrots, potato, cayenne pepper, paprika, ginger, salt, black pepper, cumin, cardamom, tomato paste, chickpeas, water  
Instructions: Heat the oil in a large pot over medium heat. Add the onion, cover and cook until softened, about 5 minutes. Add the carrots and potato, cover and cook 10 minutes longer. Remove and cover and stir in cayenne, paprika, ginger, salt, pepper, cumin, cardamom and tomato paste. Add chickpeas and water and bring to a boil. Reduce heat to low and simmer, covered, until vegetables are tender and the flavor is developed, about 30 minutes, adding a bit more water if needed.  About 10 minutes before the stew is ready, stir in green peas and taste to adjust seasonings.

</details>

<details><summary>[recipe_133101_c00] Yeshimbra Assa -- Ethiopian Chickpea "fish" and Sauce</summary>

Yeshimbra Assa -- Ethiopian Chickpea "fish" and Sauce  
Ingredients: chickpea flour, salt, white pepper, water, onions, garlic, onions, berbere, garlic, water, salt  
Instructions: Sift the flour, 2 teaspoons of salt and the white pepper into a deep bowl. Make a well in the centre and combine 3/4 cup water, the onions and garlic in the well. Gradually stir the dry ingredients into the water and onions and, when blended, beat vigorously with a spoon or knead with your hands until the dough is smooth and can be gathered into a ball. If the dough crumbles, add up to 1/4 cup water, 1 teaspoon at a time, until the dough comes together. On a lightly floured surface, roll out the dough until it is about 1/4 inch thick. With a small sharp knife, cut the dough into fish shapes about 3 inches long and 1 inch wide. If you like, you can use the point of the knife to decorate the top of each "fish" with scales and fins. Pour oil into a deep fryer or a large, heavy saucepan to a depth of 2-3 inches. Heat until it reaches 350 F and fry the "fish" for 3-4 minutes, turning them frequently until they puff slightly and are golden brown. As they brown, transfer them to paper towels to drain. Once you are done the fish you can make the sauce. In a heavy 10-12 inch wide pan (it's best if it's non-stick), cook the chopped onions for 5-6 minutes until they are soft and dry. Pour in the 1/4 cup oil and when it's hot add the berbere and garlic and stir for a minute. Pour in the 1 1/2 cups water and cook until the sauce is slightly thickened. Season with salt and then place the "fish" in the skillet and baste them with the sauce. Lower the heat, cover the pan and simmer for 30 minutes. To serve, arrange the "fish" on a platter and pour the sauce over them.

</details>

---

## 3. qa04

**Pregunta:** How long does it take to fry the onion rings in the Fried Onion Rings recipe?

**Respuesta del chatbot:**

> Fry a few at a time for 1 to 1 1/2 minutes on each side or until golden brown [recipe_100134_c00].

**Referencia (ayuda):** Fry a few at a time for 1 to 1 1/2 minutes on each side or until golden brown.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_100134_c00] Fried Onion Rings</summary>

Fried Onion Rings  
Ingredients: sweet onion, all-purpose flour, cornmeal, baking powder, salt, baking soda, cayenne pepper, egg, buttermilk  
Instructions: Cut onion into 1/2 inch slices; separate into rings. In a bowl, combine the flour, cornmeal, baking powder, salt, baking soda and cayenne. Combine the egg and buttermilk; stir into dry ingredients just until moistened. In an electric skillet or deep-fat fryer, heat 1 inch of oil to 375°. Dip onion rings into batter. Fry a few at a time for 1 to 1 1/2 minutes on each side or until golden brown. Drain on paper towels (keep warm in a 300° oven).

</details>

<details><summary>[recipe_516608_c00] French Fried Onions</summary>

French Fried Onions  
Ingredients: flour, milk, salt, egg  
Instructions: Slice onions into rings, about 1/4 inch thick and separate into rings. Heat oven to 300. Heat oil about an inch deep in fryer to 375 degrees. Beat ingredients, except onions until smooth. Dip each ring into batter allowing excess to drip into bowl. Fry a few at a time in hot oil for about 2 minutes, turning once until golden brown; drain. Keep warm on cookie sheets in oven.

</details>

<details><summary>[recipe_135151_c00] Low-Fat Oven Fried Onion Rings</summary>

Low-Fat Oven Fried Onion Rings  
Ingredients: all-purpose flour, salt, fresh ground pepper, fat free egg substitute, onion  
Instructions: Adjust the oven racks to divide the oven in half.  Preheat oven to 400°F  Spray nonstick baking sheet with nonstick spray. On a sheet of wax paper, combine the flour, salt, and pepper.  Place the breadcrumbs on another sheet of wax paper.  Place the egg substitute in a shallow dish. Coat each double onion ring on both sides with flour mixture, shaking off the excess; dip the onion in the egg, then coat lightly with the bread crumbs.  Arrange the rings on the baking sheet and spray the tops with nonstick spray. Bake on the top oven rack until browned, 10 minutes.  Turn carefully and bake until browned, 5 minutes.

</details>

<details><summary>[recipe_345992_c00] Oven O-Rings (Onion Rings)</summary>

Oven O-Rings (Onion Rings)  
Ingredients: cornmeal, chili powder, all-purpose flour, buttermilk, onion  
Instructions: Preheat the oven to 425*F. Combine the cornmeal and chipotle powder in a shallow bowl.  Set up two more shallow bowls, filling one with the flour and the other with the buttermilk.  Dip the onion rings in the buttermilk, then dredge the rings in the flour, tossing them lightly in your hands to remove the excess.  Dip them once again in the buttermilk, and finally coat them fully with the cornmeal mixture.  Place the dredged rings on a cookie sheet and bake until crispy, 15 to 18 minutes.

</details>

<details><summary>[recipe_342938_c00] Oven Baked Onion Ranch Catfish Fillets</summary>

Oven Baked Onion Ranch Catfish Fillets  
Ingredients: catfish fillets, sour cream, mayonnaise  
Instructions: Combine sour cream, mayonnaise, and ranch dressing mix in a medium-size bowl.  Put half of the mixture in a flat dish, reserving the remaining mixture to serve as sauce. Finely crush the onion rings and place in another flat dish. Dip fillets in sour cream mixture and then roll in crushed onion rings. Place fish on an ungreased baking tray and bake at 350 degrees for 20-25 minutes, or until fish flakes easily.  Serve with reserved sauce.

</details>

---

## 4. qa05

**Pregunta:** How long should the Banana Nut Granola mixture be baked for?

**Respuesta del chatbot:**

> The Banana Nut Granola mixture should be baked at 225 degrees for 2 hours, stirring [recipe_32407_c00].

**Referencia (ayuda):** Bake at 225 degrees for 2 hours, stirring.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_32407_c00] Banana Nut Granola</summary>

Banana Nut Granola  
Ingredients: dates, water, bananas, vanilla, salt, rolled oats, coconut  
Instructions: Bring water and dates to a boil in a covered saucepan. Remove from heat. Let stand 5 minutes, then blend in blender with all but oats and seeds or coconut. Stir all ingredients together. Spread on two cookie sheets. Bake at 225 degrees for 2 hours, stirring. Put in a air tight container until ready to use.

</details>

<details><summary>[recipe_392566_c00] Granola</summary>

Granola  
Ingredients: rolled oats, cashews, sweetened coconut, dark brown sugar, dark brown sugar, maple syrup, maple syrup, salt  
Instructions: Combine ingredients. Bake at 250 degrees for 1 hour 15 minutes.  Stirring occasionally.

</details>

<details><summary>[recipe_269877_c00] Coconut and Macadamia Granola</summary>

Coconut and Macadamia Granola  
Ingredients: old fashioned oats, whole wheat pastry flour, coconut, salt, pure maple syrup, canola oil, vanilla extract  
Instructions: Preheat oven to 300°F. Blend the oats, flour, coconut, and salt together in a large bowl. In a separate bowl, whisk together until completely incorporated the maple syrup, oil, vanilla, and coconut extract. Add to the oat mixture, stirring well to coat. Place mixture on a large oiled or lightly sprayed baking tray. Bake for 30 minutes. Add the macadamia nuts, turning and stirring the granola to mix them inches Continue to bake an additional 30 minutes. Remove from oven and allow the granola to cool completely. Store in an airtight container in a cool dark place or in the refrigerator.

</details>

<details><summary>[recipe_394541_c00] Healthy Tasty Granola</summary>

Healthy Tasty Granola  
Ingredients: canola oil, honey, vanilla, peanut butter, oats, barley, sunflower seeds, pecans, flaked coconut, roasted soybeans, wheat germ, raisins  
Instructions: Mix oil, honey, vanilla, and peanut butter together. Pour the wet ingredients over the dry ingredients, (flakes, seeds, nuts, coconut, & wheat germ). Mix well until evenly coated. Pour mixture onto 2 large greased cookie sheets. Bake 250 degrees for 30 minutes. Stir well and bake for an additional 15 minutes or until golden brown. After baking mix in your choice of desired dried fruits. DO NOT BAKE with the fruits in the mixture or you will think you put rocks in your granola.

</details>

<details><summary>[recipe_242416_c00] Healthy Apricot Granola</summary>

Healthy Apricot Granola  
Ingredients: rolled oats, salt, vanilla, honey  
Instructions: In a large bowl, mix together thoroughly by hand. Spread mixture out on a large cookie sheet and bake at 350 for about 30 minutes or until it starts to brown, stirring every 5 minutes. Before baking you may add other ingredients as desired: wheat germ, sunflower seeds, cinnamon --   If you would like to add dried fruit such as dried apricots or raisins, add those after it is baked.

</details>

---

## 5. qa05_es

**Pregunta:** ¿Cuánto tiempo hay que hornear la granola de plátano y nueces?

**Respuesta del chatbot:**

> Se debe hornear durante 2 horas, con una temperatura de 225 grados Fahrenheit [recipe_32407_c00].

**Referencia (ayuda):** Bake at 225 degrees for 2 hours, stirring.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_32407_c00] Banana Nut Granola</summary>

Banana Nut Granola  
Ingredients: dates, water, bananas, vanilla, salt, rolled oats, coconut  
Instructions: Bring water and dates to a boil in a covered saucepan. Remove from heat. Let stand 5 minutes, then blend in blender with all but oats and seeds or coconut. Stir all ingredients together. Spread on two cookie sheets. Bake at 225 degrees for 2 hours, stirring. Put in a air tight container until ready to use.

</details>

<details><summary>[recipe_392566_c00] Granola</summary>

Granola  
Ingredients: rolled oats, cashews, sweetened coconut, dark brown sugar, dark brown sugar, maple syrup, maple syrup, salt  
Instructions: Combine ingredients. Bake at 250 degrees for 1 hour 15 minutes.  Stirring occasionally.

</details>

<details><summary>[recipe_394541_c00] Healthy Tasty Granola</summary>

Healthy Tasty Granola  
Ingredients: canola oil, honey, vanilla, peanut butter, oats, barley, sunflower seeds, pecans, flaked coconut, roasted soybeans, wheat germ, raisins  
Instructions: Mix oil, honey, vanilla, and peanut butter together. Pour the wet ingredients over the dry ingredients, (flakes, seeds, nuts, coconut, & wheat germ). Mix well until evenly coated. Pour mixture onto 2 large greased cookie sheets. Bake 250 degrees for 30 minutes. Stir well and bake for an additional 15 minutes or until golden brown. After baking mix in your choice of desired dried fruits. DO NOT BAKE with the fruits in the mixture or you will think you put rocks in your granola.

</details>

<details><summary>[recipe_269877_c00] Coconut and Macadamia Granola</summary>

Coconut and Macadamia Granola  
Ingredients: old fashioned oats, whole wheat pastry flour, coconut, salt, pure maple syrup, canola oil, vanilla extract  
Instructions: Preheat oven to 300°F. Blend the oats, flour, coconut, and salt together in a large bowl. In a separate bowl, whisk together until completely incorporated the maple syrup, oil, vanilla, and coconut extract. Add to the oat mixture, stirring well to coat. Place mixture on a large oiled or lightly sprayed baking tray. Bake for 30 minutes. Add the macadamia nuts, turning and stirring the granola to mix them inches Continue to bake an additional 30 minutes. Remove from oven and allow the granola to cool completely. Store in an airtight container in a cool dark place or in the refrigerator.

</details>

<details><summary>[recipe_464953_c00] Granola Bars (Gluten Free)</summary>

Granola Bars (Gluten Free)  
Ingredients: sugar, coconut oil, egg, honey, peanut butter, vanilla, flour, baking soda, salt, ground flax seeds, coconut, chocolate chips, berries  
Instructions: Preheat oven to 350°F. Mix sugar and oil. Add egg, and then honey, peanut butter, and vanilla. In a seperate bowl combine flour, baking soda, salt, ground flax, goji and acai. Combine together. Mix in rice cereal, fruit/nuts, coconut, chocolate chips. Oil a 9 x 13 pan. Press mixture into pan. Bake for 20 minutes.

</details>

---

## 6. qa07

**Pregunta:** What type of sauce is used for Jaegerschnitzel in this recipe?

**Respuesta del chatbot:**

> The gravy used for Jaegerschnitzel is made by sautéing bacon and onions until golden brown, then adding tomato paste and mushrooms. The wine, water, and seasonings are added, and it's let simmer for about 5 minutes. Stir in the sour cream. Pour over Schnitzel [recipe_2731_c00].

**Referencia (ayuda):** A gravy made with bacon, onions, mushrooms, tomato paste, red wine, water and seasonings, finished with sour cream and poured over the schnitzel.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_2731_c00] Jaegerschnitzel</summary>

Jaegerschnitzel  
Ingredients: eggs, bacon, onions, mushrooms, tomato paste, water, dry red wine, dried thyme, salt, pepper, paprika, parsley, sour cream  
Instructions: Preparation of meat:  pound cutlets and rub in salt and pepper. Let stand for about 10 minutes. Dip the cutlets in beaten egg and then in crumbs. Brown in a small amount of oil over a low heat for about 10 minutes on each side.  Preparation of gravy Whilemeat is browning, saute bacon and onions until golden brown. Add tomato paste and mushrooms, and saute over a low heat. Add wine, water and seasonings; let simmer for about 5 minutes. Stir in the sour cream. Pour over Schnitzel.

</details>

<details><summary>[recipe_7215_c00] Kalbsschnitzel Mit Joghurt (Veal Steaks with Yogurt)</summary>

Kalbsschnitzel Mit Joghurt (Veal Steaks with Yogurt)  
Ingredients: salt, pepper, apples, evaporated milk, yogurt  
Instructions: Rub veal steaks with salt and pepper. Heat oil and cook veal slices about 2 minutes on each side. Place veal in an ovenproof casserole. Add cored, sliced apples. Blend evaporated milk and yogurt together. Spread over apples. Place in a preheated 325 degree F. oven; cook just until bubbly, about 20 to 30 minutes.

</details>

<details><summary>[recipe_272992_c00] Cattleships Spaghetti Sauce</summary>

Cattleships Spaghetti Sauce  
Ingredients: tomato sauce, tomato sauce, tomato paste, lean ground beef, bay leaves, black olives, fresh garlic cloves, garlic powder, garlic powder, dry parsley flakes, fresh parsley, dry oregano, ground black pepper, green pepper, fresh carrot, Burgundy wine  
Instructions: Combine and mix well ground meat 1+1/2 tsp ea of Italian seasoning, dry parsley or fresh parsley, oregano, then 1/2 tsp pepper, and 1+1/2 tsp garlic powder in skillet and cook on medium heat until well combined and browned. While meat mixture is cooking, empty both cans of tomato sauce and the tomato paste into a 4+1/2 qt dutch oven covered on low heat. Add onion, green pepper, bay leaves, carrot, olives, wine crushed garlic cloves, and remainder of Italian seasoning, parsley, and oregano. Once meat mixture has browned, combine it with the tomato sauce in the Dutch oven, mix well, cover, and, let simmer on low for 3 hours (stirring occasionally).

</details>

<details><summary>[recipe_184323_c00] Schnitzel a La Holstein</summary>

Schnitzel a La Holstein  
Ingredients: all-purpose flour, eggs, margarine, capers, anchovy fillet, egg, lemon wedge  
Instructions: Coat the veal cutlets lightly with flour mixture, dip in the beaten. eggs, and then coat with bread crumbs.  Refrigerate for 30 minutes to. 2 hours.  Heat the butter in a large heavy skillet over moderate heat. and cook the cutlets 3 to 4 minutes per side, until browned, adding. more butter if necessary.  Top with capers, anchovy fillets, fried. eggs, and serve with lemon wedges. variations: If desired these combinations may be substituted. Sauteed onions & peppers. German brown meat sauce. Sauteed onions, peppers & tomatoes (my fave). **Pork loin or pork loin roast may be used instead of veal. Pounded flat**.

</details>

<details><summary>[recipe_471844_c00] Zurcher Geschnetzeltes (Zurich-Style Veal Strips in Cream Sauce)</summary>

Zurcher Geschnetzeltes (Zurich-Style Veal Strips in Cream Sauce)  
Ingredients: all-purpose flour, butter, olive oil, onion, garlic cloves, cremini mushrooms, fresh lemon zest, lemon juice, dry white wine, heavy cream, paprika, fresh parsley  
Instructions: Sprinkle the flour over the veal strips, and coat well. In a large frying pan over medium-high heat, melt half of the butter and half of the oil and as soon as the butter foams, immediately add the meat and quickly brown on all sides. Set aside meat to a dish and cover with foil to keep warm. Add remaining butter and oil to pan and sauté the onion and garlic for a couple of minutes. Now stir in the mushrooms and lemon zest and cook until mushrooms begin to soften, about 5 minutes. Add the wine to deglaze the bottom of the pan, using a wooden spoon to scrape up any browned bits. Stir in the veal (and juices!) and cook over low heat for another 10 minutes. Stir in the cream and season to taste with paprika, salt and pepper. Let bubble for a few minutes until hot, then stir in the lemon juice and serve sprinkled with fresh snipped parsley.

</details>

---

## 7. qa09

**Pregunta:** When making Strawberry Raspberry Jam, should the jars be sterilized before filling them?

**Respuesta del chatbot:**

> You will also need 6 (12 ounces) jelly or jam jars, boiled or washed in HOT soapy water, then rinsed in HOT water [recipe_100090_c00].

**Referencia (ayuda):** Yes, the jars should be boiled or washed in HOT soapy water, then rinsed in HOT water.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_259255_c00] Strawberry Jam</summary>

Strawberry Jam  
Ingredients: strawberries, white sugar  
Instructions: Wash, hull and chop strawberries. Cook slowly until soft. Do not add any water. Add warmed sugar and lemon juice, return slowly to boil, then boil rapidly until mixture sets, about 20 minutes. Bottle in sterilised jars. Don't chop berries, add them whole to pan, when beginning to soften simply mash with potato masher. This cuts first cooking to about half the time, and helps make a smooth jam.

</details>

<details><summary>[recipe_35192_c00] Raspberry Jam</summary>

Raspberry Jam  
Ingredients: raspberries, sugar  
Instructions: Use a very large pot. When the jam reaches a full rolling boil it will double in volume. Heat mashed berries until they reach a full rolling boil. Boil 2 minutes. Add sugar. Stir well. Bring to a boil, stirring constantly, boil for 2 minutes. Remove from heat. Beat with rotary beater for 4 minutes Pour in sterilized jars and seal.

</details>

<details><summary>[recipe_177644_c00] Banberry Jam</summary>

Banberry Jam  
Ingredients: strawberries, bananas, bottled lemon juice, sugar, unsalted butter  
Instructions: In an 8-quart pan, combine the strawberries, bananas, lemon juice, sugar and butter. Over medium-low heat, stirring constantly, heat the mixture until the sugar is completely dissolved. Increase the heat to medium-high and bring the mixture to a full rolling boil, stirring constantly. Stir in the entire contents of the pectin pouch. Return the mixture to a full rolling boil, stirring constantly. Boil, stirring constantly for 1 minute. Remove the pan from the heat. Skim off any foam. To prevent the jam from separating in the jars, allow the jam to cool 5 minutes before filling the jars. Gently stir the jam every minute or so to distribute the fruit. Ladle the hot jam into hot jars, leaving 1/4-inch headspace. Wipe the jar rims and threads with a clean, damp cloth. Cover with hot lids and apply screw rings. Process half pint jars in 200°F (93°C) water bath for 10 minutes, pint jars for 15 minutes.

</details>

<details><summary>[recipe_100090_c00] Strawberry Raspberry Jam</summary>

Strawberry Raspberry Jam  
Ingredients: frozen raspberries, frozen strawberries, water, sugar, brown sugar  
Instructions: You will also need 6 (12 ounces) jelly or jam jars, boiled or washed in HOT soapy water, then rinsed in HOT water Smash the raspberries and strawberries and place them in a large sauce pot with the water. Bring to a simmer over medium-high heat then add the sugars. Turn heat to high and bring to a rolling boil, stirring often. Quickly stir in the pectin and let boil for 1 minute, stirring constantly. Remove from the heat and ladle into the jars to about 1/2-inch from the top. Place the lids on tight and turn the jars upside-down for 15 minutes then turn them right side up. The jam will last for about 6 months in a cool, dark pantry and about 1 year in the refrigerator.

</details>

<details><summary>[recipe_293159_c00] Raspberry Jam With Chambord</summary>

Raspberry Jam With Chambord  
Ingredients: raspberries, granulated sugar, lemon juice, framboise liqueur  
Instructions: Combine berries, sugar and lemon juice in a very large stainless steel or enamel saucepan.  Let stand for 10 minutes. Place pan over high heat, bring to a full boil and boil hard for 2 minutes, stirring constantly.  Remove from heat; stir in pectin and liqueur.  Ladle into sterilized jars and process in a water bath for 5 minutes.

</details>

---

## 8. qa13

**Pregunta:** What type of rosemary is used in the Barbecued Pork Tenderloins recipe?

**Respuesta del chatbot:**

> Fresh rosemary [recipe_304995_c00].

**Referencia (ayuda):** Both fresh rosemary and dried rosemary are used.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_304995_c00] Barbecued Pork Tenderloins</summary>

Barbecued Pork Tenderloins  
Ingredients: soy sauce, honey, garlic cloves, fresh rosemary, dried rosemary, fresh ground pepper, salt  
Instructions: Place tenderloins in shallow noncorrosive pan.  Add orange juice, soy sauce, honey, garlic, rosemary, and a generous grinding of pepper.  Turn tenderloins over several times to mix marinade.  Refrigerate coverede, turning meat once or twice, at least 2 hours. Start charcoal or gas grill for grilling. When coals are very hot and covered with gray ash, or gas grill is preheated, brush grill rack with oil and place tenderloins on grill.  Sprinkle lightly with salt.  Grill, turning once, until brown and crusty on outside but still juicy inside, 20-25 minutes.  Let stand 10 minutes on serving platter fefore slicing.  Slice diagonally 1/2-inch thick.  Serve at once. Note:  Pork tenderloins can also be grilled under broiler.  Broil 6 inches from heat, turning once, about 20 minutes.

</details>

<details><summary>[recipe_207787_c00] Provencal Beef Tenderloin</summary>

Provencal Beef Tenderloin  
Ingredients: beef tenderloin, fresh parsley, fresh rosemary, Dijon mustard, garlic cloves, fresh oregano, fresh thyme, olive oil, fresh ground pepper  
Instructions: Place tenderloin on a sheet of plastic wrap. Combine the parsley, rosemary, mustard, garlic, organo, thyme, oil and pepper in a small bowl and blend together into a paste. Rub the meat with the paste and wrap it in the plastic and refrigerate 1 hour to blend the flavors. Preheat oven to 425 degrees F. Spray a baking dish or shallow roasting pan with cooking oil.  Remove meat from the plastic wrap and place in the pan or dish. Roast until the meat reaches an internal temperature of 130 degrees for rare, about 30-40 minutes.  Let meat stand for 10 minutes before slicing.

</details>

<details><summary>[recipe_391909_c00] Grilled Jerk Pork Tenderloin</summary>

Grilled Jerk Pork Tenderloin  
Ingredients: habanero peppers, onion, green onions, fresh ginger, garlic cloves, apple cider, white vinegar, soy sauce, olive oil, brown sugar, mustard seeds, kosher salt, black pepper, dried thyme, ground allspice, ground nutmeg, ground cinnamon  
Instructions: Combine habanero peppers, onion, green onions, ginger, and garlic, in a blender or food processor. Blend until quite fine. Add cider, white vinegar, soy sauce, olive oil, and sugar. Season with mustard seed, salt, pepper, thyme, allspice, nutmeg, and cinnamon. Continue to blend until smooth. Place the pork tenderloin in a shallow casserole dish; pour jerk marinade over, and massage into the meat to ensure all of the pork is coated. Cover and refrigerate for 8 hours. Preheat grill for medium-high heat. Lightly oil grate. Grill slabs of tenderloin over hot coals, turning as needed to keep from burning but allowing nice grill marks and browning. about 6 to 7 minutes on each side, or until the internal temperature has reached 160 degrees F (70 degrees C). Remove meat from grill; slice thinly and serve.

</details>

<details><summary>[recipe_474153_c00] Grilled Balsamic-Garlic Crusted Pork Tenderloins</summary>

Grilled Balsamic-Garlic Crusted Pork Tenderloins  
Ingredients: garlic cloves, coarse salt, fresh ground pepper, olive oil, canola oil  
Instructions: Grill preparation: Sear the tenderloins on all sides, then grill for about 20-30 minutes, rotating every 10 minutes, until the internal temperature is 160 degrees. Try to let it rest before slicing. Oven preparation: Preheat oven to 400 degrees. Heat canola oil in a large, heavy saute pan over medium-high heat.  Working in batches if necessary, add pork, and brown all over, about 4 minutes. Transfer pan to oven. Roast pork, turning occasionally, until the internal temperature is 160 degrees, about 20 minutes. Transfer pork to a cutting board, and try to let it rest 10 minutes before slicing.

</details>

<details><summary>[recipe_326402_c00] Elk Tenderloin All Dressed Up</summary>

Elk Tenderloin All Dressed Up  
Ingredients: garlic cloves, rosemary, salt, fresh ground pepper, peppercorns, olive oil, Grand Marnier, Spanish onions, fresh garlic cloves, bacon, cooked jasmine rice, scallops, olive oil  
Instructions: Rub. The day before, mix the rub ingredients together. Rub onto the Elk Tenderloin and cover. Place in your cooler fridge until the next day. Chef's call this the " Resting" time. Stuffing. First thing to cook it the bacon. Cook the bacon until it most of the fat is cooked out of it. Remove bacon from skillet.Do not over cook bacon as you are going to wrap the scallops later on. Drain off fat. Place the oil in a skillet and heat. Add the spanish onion,minced garlic and red pepper and sauté for 5 minutes until slightly tender. Take a bowl and place the above ingredients (except the bacon).Mix together and place into the fridge to cool. Method: Ok. Now. There are two ways you can do this. You can slice the Elk tenderlion length side so you end up with a sandwich. Or you can cut a centre piece circle in the middle of your Elk tenderloin to fill your filling. If you do it this way, we cut up the Elk meat into small pieces and add it to our stuffing. But we must pre-cook it in the skillet with a small amount of olive oil first. I like doing the Sandwich procedure. After you slice the Elk Tenderloin I mark it on the BBQ on all four sides quickly. Take off. Now. I quick do the same with the Scallops. I quickly mark cook the Scallops( a minute -Tops!). Take off. Place your stuffing on one side of the tenderloin .Wrap two Scallops with the bacon and place it on top of your stuffing. On the other cut half of your tenderloin - place on some stuffing as well. (Not too much - you have eight peices to do all together) Place the sandwich tenderloin together and press. Now. Get some tin foil and wrap the outside edge of the sandwich - so the stuffing does not fall out. Cook Time: 8 minutes. Cook indoors or on your favourite BBQ. Enjoy! Don't forget to join my Northwest Outdoor Adventure Newsletter for more interesting Recipes and outdoor adventures twice a month. Check out http://chefbari.com.

</details>

---

## 9. qa18

**Pregunta:** How is the cranberry sauce used when serving the Cranberry Turkey Cutlets?

**Respuesta del chatbot:**

> The cranberry sauce is spooned over the top of the broiled cutlets [recipe_398915_c00].

**Referencia (ayuda):** Top with cranberry sauce.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_398915_c00] Cranberry Turkey Cutlets</summary>

Cranberry Turkey Cutlets  
Ingredients: extra virgin olive oil, pecans, whole berry cranberry sauce  
Instructions: Heat broiler. Brush one side of cutlets with olive oil; place oiled side down on broiler pan. Brush tops with remaining olive oil. Broil about 4 inches from heat for 5 minutes. Turn and broil 3 minutes or until no longer pink in center. Meanwhile, mix Chavrie® and pecans in small bowl. Spoon mixture over top of broiled cutlets and broil and additional minute or until cheese is warm. Top with cranberry sauce.

</details>

<details><summary>[recipe_252149_c00] Orange Turkey Cutlets</summary>

Orange Turkey Cutlets  
Ingredients: parsley flakes, orange zest, sage, margarine, cranberry sauce  
Instructions: Preheat oven to 375°F  Lightly spray rack of foil-lined broiler pan with cooking spray. In a dish, combine oat bran, parsley, orange peel and sage, mix well. In another dish, combine orange juice and egg white, mix well. Dip each cutlet into the orange juice mixture, then coat with the oat bran mixture. Place on prepared rack & bake 20 minute. Turn, drizzle with margarine & bake an additional 15 minutes. Serve with cranberry sauce.

</details>

<details><summary>[recipe_14177_c00] Turkey Cranberry Roll-Ups</summary>

Turkey Cranberry Roll-Ups  
Ingredients: whole berry cranberry sauce, reduced-sodium chicken broth, whole berry cranberry sauce, parsley  
Instructions: Prepare stuffing mix according to package directions omitting butter or margarine. Combine prepared stuffing and 1/3 cup cranberry sauce in medium bowl; mix lightly. Evenly divide stuffing mixture in center of turkey slices. Roll up each slice; secure with toothpick. Place chicken broth in 12-inch skillet. Bring to a boil over high heat (1 to 2 minutes). Reduce heat to medium; add roll-ups. Cover; cook until roll-ups are heated through (4 to 5 minutes). To serve, remove toothpicks. Garnish each roll-up with 1 tablespoon cranberry sauce and parsley.

</details>

<details><summary>[recipe_248654_c00] Grilled Turkey Burgers With Cranberry Spread</summary>

Grilled Turkey Burgers With Cranberry Spread  
Ingredients: ground turkey, yellow onion, Dijon mustard, Worcestershire sauce, poultry seasoning, salt, fresh ground black pepper, lettuce leaf, sweet pickle, cream cheese, whole berry cranberry sauce, orange zest  
Instructions: Make cranberry spread: in a small bowl, mix the ingredients together until blended; set aside. In a big bowl, combine the turkey, onion, mustard, Worcestershire sauce, poultry seasoning, salt, and pepper; cover and refrigerate for 30 minutes. Preheat grill; form turkey into 4 patties; brush both sides with oil. Grill over medium heat, turning once, until pink is no longer showing in the center, about 5-6 minutes on each side. Warm the buns on the grill until lightly toasted; spread cut sides of buns with Cranberry Spread. Add patty, lettuce, and pickles; serve immediately.

</details>

<details><summary>[recipe_38795_c00] Turkey Lasagna With Cranberry Sauce</summary>

Turkey Lasagna With Cranberry Sauce  
Ingredients: fat-free chicken broth, butter, all-purpose flour, salt, fresh ground black pepper, dried sage, dried thyme, ground turkey, fresh parsley, whole berry cranberry sauce, fat-free ricotta cheese, part-skim mozzarella cheese  
Instructions: Preheat the oven to 350 degrees. Spray a 9-by-13-inch baking dish with a non-stick cooking spray and set aside. Combine the stock and milk and bring to the boiling point, either in a microwave oven or on top of the stove. Melt the butter in a large saucepan over medium-low heat. Add the flour and cook, stirring constantly for 2 minutes. Add the hot stock-and-milk mixture, all at once, stirring constantly with a wire whisk. Bring to a boil, reduce heat to low and simmer, stirring frequently, until the mixture starts to thicken, about 5 minutes. Remove from the heat and add the salt, pepper, sage and thyme and mix well. Stir in the turkey and parsley and set aside. Spread half of the cranberry sauce evenly over the bottom of the prepared baking dish. Cover the sauce with a layer of the cooked lasagna noodles. Top the noodles with the ricotta cheese and a third of the turkey mixture. Add a second layer of noodles. Spread the remaining cranberry sauce over the noodles. Cover the cranberries with half of the remaining turkey mixture. Sprinkle half of the shredded mozzarella cheese evenly over the top. Top with the remaining noodles, turkey mixture and shredded cheese. Sprinkle the bread crumbs evenly over the top. Bake, uncovered, in the preheated oven for 30 minutes, or until bubbling and lightly browned. Allow to stand for 5 minutes before cutting into eight servings, approximately 3-by-4 inches each.

</details>

---

## 10. qa20_es

**Pregunta:** ¿Cuánto queso asiago hay que poner en los crostini de uvas asadas y asiago?

**Respuesta del chatbot:**

> Se pone una lámina delgada de queso [recipe_459201_c00].

**Referencia (ayuda):** A thin shard of asiago cheese on top of each slice.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_459201_c00] Roasted Grapes & Asiago Crostini</summary>

Roasted Grapes & Asiago Crostini  
Ingredients: seedless grapes, white wine vinegar, shallots, cracked black pepper, olive oil, asiago cheese, baguette  
Instructions: Preheat oven to 400°F. Line a shallow-edged baking pan with parchment paper. Cut grapes in ½ lengthwise.  Put into a bowl and mix the rest of the ingredients, except cheese and baguette.  Let stand 5 minutes to allow the flavours to blend.  Spread the grapes in the lined pan, pouring juices from bowl over top. Roast for about 40 minutes, stirring ½ way through.  A little scorching is fine, but watch carefully that the grapes aren’t getting burnt. Remove from oven and cool to warm.  Spoon onto baguettes slices or crackers.  Top each with a thin shard of cheese.  If you serve the grape spread warm, the cheese will melt slightly.

</details>

<details><summary>[recipe_281087_c00] Asparagus and Corn Risotto</summary>

Asparagus and Corn Risotto  
Ingredients: sweet onion, risotto rice, butter, heavy cream, white pepper, bouillon, asparagus, dry white wine, asiago cheese  
Instructions: Break Tough bottoms off the aparagus and cut into 3/4 Inch pieces.(I like cutting them diagonally for nicer presentation). Heat Stock and hold just at the boiling point. Melt 3 Tbls Butter in a good size skillet. Add Sweet Onion (vidallia or Mayan) and cook on Med/High heat till onions turn translucent (take care not to brown the butter). Add risotto and toss/stir till the risotto is well coated and continue cooking till the rice gets translucent around the edges and maybe even a touch of brown. Add the Dry white wine and stir briefly. Reduce heat to medium/low and add 1 1/2 Cups of stock. Cook until liquid is absorbed then add another 1 1/2 Cups of stock. Once the liquid is absorbed again add 1/2 Cup of stock, Asparagus, and Corn and stir just enough to incorporate the ingredients. Add white pepper to taste. Once liquid is again absorbed, tase for consistancy. If it is too firm yet, keep adding liquid 1/2 Cup at a time, always waiting till the liquid is absorbed before adding more. Do this until rice is tender but still firm. Add 1 cup shredded Asiago Cheese, 4 Tbls Butter, and 1/2 pint of heavy cream and stir till butter is melted and everything is well incorporated. Finish by sprinkling the remaining cup of Asiago on top and let it melt.

</details>

<details><summary>[recipe_351554_c00] Gourmet Girl's Luscious Six Cheese Manicotti Crepes</summary>

Gourmet Girl's Luscious Six Cheese Manicotti Crepes  
Ingredients: water, flour, eggs, salt, olive oil, ricotta cheese, parmesan asiago and romano cheese blend, mozzarella cheese, minced garlic cloves, eggs, flat-leaf Italian parsley, fresh basil, ground nutmeg, oregano, onion powder, chives, salt, ground black pepper, olive oil flavored cooking spray, mozzarella cheese  
Instructions: Set oven to 350 degrees. Grease a 13 X 9 X 2 dish with cooking spray. To make the crepes: In a bowl whisk together 1 cup water, 1 cup flour, 2 eggs and 1/8 teaspoon salt until very well blended (the batter will be thin, add in a bit more water if the batter is too thick). Brush a skillet with olive oil over medium heat. You can use the cooking spray for this to cut down on the calories, just make sure to use enough or the crepes will stick. Ladle about 2-3 tablespoons of batter into the pan tilting the pan so that the batter coats the bottom. Cook the crepe until the bottom is set (about 1 minute, but DO NOT brown, this should take about 1 minute). Loosen the edges with a knife, turn the crepe and cook until second side is set (do not brown, this should take about 3 minutes). Repeat with remaining batter, brushing or spraying with more oil as necessary. Mix all filling ingredients in a large bowl. Spread about 2 cups of pasta sauce in the bottom of the baking dish. Spoon about 4 - 6 tablespoons of filling down the center of each crepe and roll into a tubular shape. Arrange rolled crepes seam side down in the baking dish. Pour the rest of the sauce over the top of the crepes. Sprinkle 4 cups of mozzarella cheese over the top (at this point you can cover and refrigerate up to 24 hours before baking). Bake for about 30 minutes or until hot in the center.

</details>

<details><summary>[recipe_433096_c00] Goat Cheese Crostini With Grape Salsa</summary>

Goat Cheese Crostini With Grape Salsa  
Ingredients: red grapes, black grapes, red onion, fresh cilantro, cilantro leaf, red wine vinegar, mayonnaise  
Instructions: Combine grapes, onion, jalapeno pepper, cilantro and vinegar in medium bowl. Season, if desired, with salt and pepper. Let stand at least 30 minutes. Preheat oven to 375Â°. Arrange bread on large baking sheet in a single layer and bake, turning once, 8 minutes or until lightly golden brown and crisp on both sides. Remove and let cool. Combine goat cheese with Mayonnaise in small bowl until smooth. Season, if desired, with salt and pepper. Evenly spread cheese mixture onto crostinis, then top with grape salsa.

</details>

<details><summary>[recipe_68990_c00] Roasted Grapes for Cheese Platter</summary>

Roasted Grapes for Cheese Platter  
Ingredients: seedless grapes, olive oil  
Instructions: Heat oven to 500 degrees F. Place grapes in a plastic bag and drizzle with oil. Toss in the bag to coat evenly. Place on a baking sheet. Bake 10-15 minutes or until the color deepens and the skins just begin to split. Cool on a plate.

</details>

---

## 11. qa23_es

**Pregunta:** Al asar el pavo, ¿cuánto tiempo hay que hornearlo y qué temperatura interna debe alcanzar el muslo?

**Respuesta del chatbot:**

> Según [recipe_378619_c00], se recomienda hornear el pavo durante 1 hora y media a 1 hora y cuarto. Según [recipe_336539_c00], la temperatura interna del muslo debe alcanzar los 180 grados.
> 
> También según [recipe_114483_c00], la temperatura interna del muslo debe ser de 180 grados.

**Referencia (ayuda):** Bake 3 1/2 hours to 4 hours or until internal temperature of thickest part of thigh reaches 180 degrees.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_378619_c00] Best Way Unbrined Turkey</summary>

Best Way Unbrined Turkey  
Ingredients: turkey, butter, kosher salt, pepper  
Instructions: Preheat a convection over to 375. If your oven has settings for baking or roasting, select roasting. Remove the turkey from the packaging; rinse and dry well. Brush 2 tablespoons melted butter over the skin; sprinkle 4 tablespoons kosher salt and 1 1/2 teaspoons pepper over the skin and in the cavity. Tuck wing tips under and tie the legs together. Place bird breast side up in a V-shaped roasting rack in a shallow roasting pan. Roast for 45 minutes. Baste with 1 cup chicken stock. Return turkey to over and baste with pan drippings every 20 minutes or until internal thigh temperature reaches 165 degrees. A 12 to 16 pound turkey will cook in 1 1/2 to 1 3/4 hours. Let turkey rest before carving for 20 to 30 minutes.

</details>

<details><summary>[recipe_524778_c00] Mayonnaise & Herb Roasted Turkey</summary>

Mayonnaise & Herb Roasted Turkey  
Ingredients: fresh sage leaves, thyme, rosemary, oregano, mayonnaise, coarse salt, pepper, celery, onion, butter  
Instructions: Preheat oven to 450-degrees F. Lay turkey in a roasting pan. Remove leaves from herbs stems. Add sage, thyme, rosemary, and oregano to mayonnaise; combine well. Rub mayonnaise/herb mixture all over outside and interior of bird. Liberally salt, and pepper turkey. Add the celery, and onion, inside and out, and tuck the butter in the cavity. Roast turkey in 450-degrees F oven for 30 minutes. Then turn the oven down to 350-degrees F, and insert the meat thermometer into the thickest part of the thigh, being careful not to touch bone. Continue roasting, uncovered, until internal thermometer reaches 165-degrees F. Cover legs with foil partway through roasting if desired. Depending on size of turkey, total cook time will be around 1½-2 hours. Once the thermometer reaches 165-degrees F in the thigh, check the internal temperature of the thickest part of the breast to make sure it reads at least 165-degrees F as well. Remove from oven. Cover loosely with foil and let rest for at least 20-30 minutes (depending on size) before carving. Remember to reserve turkey drippings and juices for gravy.

</details>

<details><summary>[recipe_336539_c00] Roast Turkey With Pomegranate-Port Wine Sauce</summary>

Roast Turkey With Pomegranate-Port Wine Sauce  
Ingredients: fresh thyme, turkey, garlic cloves, extra virgin olive oil, coarse salt, fresh cracked pepper, water, pomegranate juice, port wine, honey  
Instructions: Heat oven to 325.  Spray roasting rack with cooking spray; place in shallow roasting pan.  Place thyme in cavity of turkey.  Rub garlic over breast, thighs and legs; place in cavity.  Place turkey on rack.  Brush with oil; sprinkle with salt and pepper.  Press legs wide open to allow heat to enter cavity.  Pour water into bottom of pan. Bake 3 1/2 hours to 4 hours or until internal temperature of thickest part of thigh reaches 180 degrees.  (Add addition water to pan if water evaporates.)  Cover breast loosely with foil when starting to brown (about halfway through baking). Meanwhile, boil pomegranate juice, port, and honey in medium skillet over high heat 4 to 5 minutes or until slightly thickened to glaze consistency and bottom of skillet appears while stirring (glaze will thicken more while standing).  Remove foil from turkey during last 15 minutes of baking; brush with glaze (glaze will bead up on turkey at first but will begin to adhere with additional brushing). Cover turkey loosely with foil and let stand 15 minutes before carving.

</details>

<details><summary>[recipe_499558_c00] Turkey in a Smoker</summary>

Turkey in a Smoker  
Ingredients: garlic cloves, seasoning salt, butter, apple, onion, garlic powder, salt, ground black pepper  
Instructions: Preheat smoker to 225° to 250°F (110° to 120°C). Rinse turkey under cold water, and pat dry.  Rub the crushed garlic over the outside of the bird, and sprinkle with seasoned salt.  Plase in a disposable roasting pan.  Fill turkey cavity with butter, cola, apple, onion, garlic powder, salt, and ground black pepper.  Cover loosely with foil. Smoke at 225° to 250°F (110° to 120°C) for 10 hours, or until internal temperature reaches 180°F (80°C) when measured in the thickest part of the thigh.  Baste the bird every 1 to 2 hours with the juices from the bottom of the roasting pan.

</details>

<details><summary>[recipe_114483_c00] Moist Oven-roasted Turkey</summary>

Moist Oven-roasted Turkey  
Ingredients: turkey, rosemary, thyme, sage, lemon, apple, unsalted butter, canola oil, kosher salt, fresh ground pepper  
Instructions: Wash the turkey and pat it dry. Place all of the herbs, all the butter, half the lemon and half the apple into the body cavity. Place the other half of lemon and apple into the neck cavity. Truss the turkey with kitchen string or dental floss. Rub canola oil all over the turkey and sprinkle liberally with salt and pepper. If you're using an oven bag, place the turkey in the bag at this point, following the directions on the box. I put about 1 tablespoon of water into the bag. Roast in a 350 degree oven until themometer inserted in the thigh reads 180 degrees. My 15-pound turkey took about 2 hours and 40 minutes. You may want to adjust the oven temperature to 325 if you're not using an oven bag.

</details>

---

## 12. qa28_es

**Pregunta:** ¿Cuánto tiempo hay que cocer a fuego lento los cangrejos de río del Crawfish Italiano?

**Respuesta del chatbot:**

> Simmer for 10 min. [recipe_25955_c00].

**Referencia (ayuda):** Simmer for 10 min.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_25955_c00] crawfish italiano</summary>

crawfish italiano  
Ingredients: crawfish, white wine, sun-dried tomatoes, pasta  
Instructions: cook butter,wine,italian dressing,and tomato till melted and blended well. add crawfish. simmerfor 10 min. serve over boiled pasta al dente. i cook by taste so adjust ingriedients to taste.

</details>

<details><summary>[recipe_446770_c00] Easy Crawfish Bisque</summary>

Easy Crawfish Bisque  
Ingredients: onions, garlic cloves, red bell pepper, evaporated milk, Velveeta Mexican cheese, corn, crawfish tails  
Instructions: Saute onions, garlic,and pepper in 2 Tabsp. of oil until clear. **If using shrimp, saute shrimp in skillet with garlic and butter until pink. (4-5Min.over med heat) Add soups and milk, stir until well incorporated. Add cheese and spice & cook over low heat for 30 minutes, stirring pretty frequently so cheese does not burn on bottom. Add corn and crawfish tails.  Cover and cook on low heat another 30  minutes.

</details>

<details><summary>[recipe_48689_c00] Crawfish Pie (Mini)</summary>

Crawfish Pie (Mini)  
Ingredients: crayfish tail, bell pepper, onion, garlic, shallot, tomato sauce, evaporated milk, butter, garlic powder, salt, pepper  
Instructions: Melt butter. Then add bell peppers, onions garlic and shallots to saute. Add soup, crawfish and tomato sauce. Cook 5 minutes. Add milk. Cook 5-10 minutes on low. Add powder seasonings to taste and bread crumbs. Spoon in shells. Bake at 350 for 30-40 minutes. These can be frozen BEFORE baking!

</details>

<details><summary>[recipe_367063_c00] Cajun Crawfish Bake</summary>

Cajun Crawfish Bake  
Ingredients: butter, onions, bell peppers, celery, crawfish tails, garlic cloves, parsley, flour, half-and-half, Velveeta Mexican cheese, fettuccine  
Instructions: Prepare fettuccine according to package directions and set to side. Saute onions, bell pepper and celery in butter until tender. Add crawfish and simmer 10 minutes. Stir in garlic, flour, half and half and parsley. Reduce heat to low and simmer 30 minutes. Add cubed Velveeta cheese and stir until melted. Combine prepared noodles with sauce and toss to coat well. Place in a greased 6 quart casserole dish. Sprinkle with Mexican style cheese. Bake uncovered at 300 degrees for about 20 minutes.

</details>

<details><summary>[recipe_434124_c00] Easy Crawfish Ettoufee</summary>

Easy Crawfish Ettoufee  
Ingredients: butter, onion, bell pepper, celery, garlic, parsley, green onion top, paprika  
Instructions: Melt butter in a large saucepan over medium heat. Add next four ingredients and saute until soft, approximately 8 minutes.    Add soups, crab boil, paprika, and parsley, stirring well. Continue to simmer on medium heat for approximately 10 minutes, stirring frequently to avoid sticking. Add green onions and crawfish with fat (the fat is crucial to the flavor so don't be tempted to rinse it away). Stir and simmer on low-medium heat for approximately 15 minutes. Adjust seasoning to your preference.  If spicier is better, add red pepper to taste. Serve warm over rice.  May be garnished with a sprinkle of fresh parsley or sliced green onions.

</details>

---

## 13. qa30

**Pregunta:** How is the Spaghetti With Artichoke Hearts and Tomatoes served?

**Respuesta del chatbot:**

> Place drained pasta in a large bowl. Sprinkle with 1 cup Parmesan. Pour sauce over the top. Add chives. Toss lightly to combine and coat; add a tiny bit of reserved pasta water if the sauce seems too thick. [recipe_405019_c00]

**Referencia (ayuda):** Place drained pasta in a large bowl. Sprinkle with 1 cup Parmesan. Pour sauce over the top. Add chives. Toss lightly to combine and coat; add a tiny bit of reserved pasta water if the sauce seems too thick.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_405019_c00] Spaghetti With Artichoke Hearts and Tomatoes</summary>

Spaghetti With Artichoke Hearts and Tomatoes  
Ingredients: olive oil, butter, garlic cloves, onion, artichoke hearts, diced tomatoes with juice, heavy cream, chicken broth, nutmeg, parmesan cheese, chives  
Instructions: Cook spaghetti til al dente.  Drain and set aside. Melt olive oil and butter in a large skillet over medium heat.  Add onions and garlic and saute for 2 to 3 minutes.  Add artichoke hearts and tomatoes.  Stir and cook for 8 to 10 minutes.  Reduce heat to low.  Stir in cream and chicken broth.  Add salt and pepper to taste (do not undersalt!).  Cook over low heat until heated through, then turn off the heat. Place drained pasta in a large bowl.  Sprinkle with 1 cup Parmesan.  Pour sauce over the top.  Add chives.  Toss lightly to combine and coat; add a tiny bit of reserved pasta water if the sauce seems too thick.

</details>

<details><summary>[recipe_291898_c00] Pasta With Beans, Artichokes, and Olives</summary>

Pasta With Beans, Artichokes, and Olives  
Ingredients: olive oil, onion, garlic clove, mushroom, white wine, oregano, basil, salt, black pepper, diced tomatoes, black beans, cannellini beans, fettuccine, other pastas, artichoke hearts, kalamata olive  
Instructions: Heat oil in a large nonstick skillet over medium heat. Add onions and garlic and sauté 2-3 minutes. Add mushrooms and sauté 3-5 additional minutes. Deglaze pan with white wine. Add oregano, basil, salt, and pepper and sauté 1 minute. Add tomatoes; cover and simmer 10 minutes. Add beans; cover and simmer an additional 5 minutes. Combine bean mixture, hot cooked pasta, artichoke hearts, and olives in a large bowl; toss well. Serve hot or at room temperature sprinkled with fresh parsley and grated parmesan.

</details>

<details><summary>[recipe_415096_c00] Artichoke Pasta</summary>

Artichoke Pasta  
Ingredients: tomatoes with basil, artichoke hearts, garlic cloves, linguine, pasta, pitted ripe olives, feta cheese, parmesan cheese  
Instructions: Coat the inside of a 3-1/2- or 4-quart slow cooker with cooking spray. Drain two of the cans of diced tomatoes (do not drain remaining can). In the prepared cooker, stir together drained and undrained tomatoes, the artichoke hearts, and garlic Cover and cook on low-heat setting for 6 to 8 hours or on high-heat setting for 3 to 4 hours. Stir in whipping cream; let stand about 5 minutes to heat through Meanwhile, cook pasta according to package directions; drain. Serve sauce over hot cooked pasta. If desired, top with olives and/or cheese.

</details>

<details><summary>[recipe_445167_c00] Spicy Artichoke and Fresh Tomato Dip</summary>

Spicy Artichoke and Fresh Tomato Dip  
Ingredients: artichoke hearts, fresh tomato, dried tomatoes, cream cheese, mayonnaise, parmesan cheese, dried dill, pepper, black olives  
Instructions: Dip  --  In a medium size bowl add all the ingredients, except the fresh tomatoes and mix well until combined.  Then slowly add in the fresh tomatoes and fold in gently. Pour in a pie plate or small 8" casserole dish sprayed with Pam and baked at 350 for approximately 30 minutes on the middle shelf uncovered - until bubbly and golden brown on top. Serve  --  Garnish with chopped black olives, or another nice garnish is diced scallions. Serve with crackers, bagel chips, bread sticks, or baguettes, etc.  Use your favorite combinations. This is also good with cauliflower, cucumber slices, or squash as well.  ENJOY!

</details>

<details><summary>[recipe_531835_c00] Artichoke & Sun Dried Tomato Dip</summary>

Artichoke & Sun Dried Tomato Dip  
Ingredients: sun-dried tomato, water-packed artichoke hearts, mayonnaise, plain fat-free yogurt, cheddar cheese, parmesan cheese, cheddar cheese, Tabasco sauce, Worcestershire sauce  
Instructions: If your sun dried tomatoes are not already sliced into small pieces, julienne them. Rinse & drain your artichoke hearts. Remove any hard pieces from the artichoke hearts & dice them. Add all ingredients in a large bowl and mix well. Place mixture into a large glass or ceramic dish and bake at 350 F for 20 minutes or until bubbling on the sides.  Then broil on high until the top is lightly browned. You may serve this as a dip on rye toast points while it is hot or allow to cool and refrigerate until cold and spread it on plain crackers.

</details>

---

## 14. qa34_es

**Pregunta:** ¿Cuánto tiempo hay que hornear las pechugas de pavo con costra de hierbas?

**Respuesta del chatbot:**

> Hornear las pechugas de pavo con costra de hierbas durante 1 hora [recipe_294091_c00].

**Referencia (ayuda):** Bake turkey 30 minutes in the preheated oven, until the coating is crisp and the internal temperature of the turkey has reached a minimum of 180°F.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_332967_c00] Herb-Crusted Turkey</summary>

Herb-Crusted Turkey  
Ingredients: milk, spicy brown mustard, panko breadcrumbs, dried sage, dried rosemary, dried thyme, dried oregano, garlic clove, turkey breast, nonfat plain yogurt, salt, ground black pepper  
Instructions: Preheat oven to 350°F Lightly coat a baking sheet with cooking spray. In a bowl, thoroughly mix the milk and prepared brown mustard. In a separate bowl, mix the panko, herbs and garlic. Dredge each turkey breast first in the milk mixture, then in the crumb mixture to evenly coat. Bake turkey 30 minutes in the preheated oven, until the coating is crisp and the internal temperature of the turkey has reached a minimum of 180°F. In a bowl, mix the yogurt and whole grain mustard. Season with salt and pepper. Drizzle over the cooked turkey to serve, or use as a dipping sauce.

</details>

<details><summary>[recipe_271204_c00] Roast Turkey Breast With Herb Stuffing</summary>

Roast Turkey Breast With Herb Stuffing  
Ingredients: turkey breast, fresh parsley, dried thyme leaves, morton lite salt, fresh ground pepper, fat free mozzarella cheese, lean ham, white wine, cornstarch, water, chicken bouillon granule  
Instructions: Lay 3 clean cotton strings, each about 24 inches long, across a large roasting pan sprayed with non-stick spray. Set turkey breast skin side down, over strings. Sprinkle turkey with parsley, thyme, Morton Lite Salt mixture, pepper, cheese and ham. Shape turkey breast into a roll and tie with strings. Turn roast over, so that skin side is up. Insert thermometer into center. Bake in a preheated 325°F oven for 1 to 1-1/2 hours (or until thermometer reads 170 degrees). Place on a serving platter and keep warm for 10 minutes. Mix wine with cornstarch, water and chicken bouillon granules. Add to pan drippings. Cook over medium-high heat, stirring constantly, until thickened. Pour sauce into serving bowl for spooning over slices of meat.

</details>

<details><summary>[recipe_194936_c00] Citrus and Herb Roast Turkey Breast</summary>

Citrus and Herb Roast Turkey Breast  
Ingredients: turkey breast, salt, fresh ground pepper, butter, fresh rosemary, fresh sage, oranges, lemons, onion, riesling wine  
Instructions: Sprinkle turkey breast evenly with salt and pepper. Stir together butter, rosemary, and sage. Loosen skin from turkey without detaching it; spread butter mixture under skin. Arrange one-fourth of orange and lemon slices over butter mixture. Gently pull skin over fruit. Coat with cooking spray. Place turkey in an aluminum foil-lined baking pan coated with cooking spray. Place onion and remaining orange and lemon slices in pan. Drizzle with wine. Bake at 325° for 2 hours and 15 minutes or until a meat thermometer inserted in thickest portion registers 170°, basting every 30 minutes. Cover loosely with aluminum foil coated with cooking spray to prevent excessive browning after 1 hour and 30 minutes, if necessary.

</details>

<details><summary>[recipe_294091_c00] Turkey Breast Crusted With Hazelnuts and Lemon</summary>

Turkey Breast Crusted With Hazelnuts and Lemon  
Ingredients: hazelnuts, lemons, fresh rosemary, olive oil, butter, garlic  
Instructions: Preheat oven to 180 C (350 F). Spread hazelnuts on a baking sheet and toast in oven for 5 to 10 minutes (watch carefully as they burn very quickly). When they are lightly toasted, remove from oven and roll hazelnuts between a few sheets of paper towel or in a dry tea towel to remove most of the skins. Sort nuts from skins, discard skins and set nuts aside. Zest and juice 1 lemon. Place zest, juice, hazelnuts and remaining ingredients, except remaining lemon, into a food processor and pulse until mixture resembles coarse breadcrumbs. Thinly slice second lemon and layer into bottom of a lightly oiled shallow baking dish. Place turkey breast on top of lemon slices and evenly press nut crust over top of entire breast. Bake in oven for 1 hour or until a meat thermometer registers 74 C (165 F). If crust starts to brown, cover lightly with a piece of foil or parchment paper. Let rest for 5 minutes after removing from oven, slice against grain and serve.

</details>

<details><summary>[recipe_342341_c00] Martha's Herbed Turkey Breast</summary>

Martha's Herbed Turkey Breast  
Ingredients: cold water, coarse salt, fresh ground black pepper, sugar, turkey breast, garlic cloves, unsalted butter, flat leaf parsley, fresh sage, fresh oregano, fresh rosemary, shallots, carrots, turnips, potatoes, extra virgin olive oil  
Instructions: Combine water, 3/4 cup salt, and the sugar in a large stock pt, stirring until sugar dissolves. Add turkery, weighting it with a plate, if necessary, to submerge completely. Cover, and refrigerate for 6 hours. Remove turkey from brine. Pat dry with paper towels, then let stand at room temperature for 1 hour. Mash garlic and 1/2 tsp salt with the side of a large knife until a paster forms. Transfer to a small bowl and add 4 tablespoons softened butter and herbs. Season with salt and pepper. Using the handle for a wooden spoon, gently separate turkey skin from breast meat, being careful not to tear skin. Spread herb butter mixture evenly under the skin, then smooth down to remove trapped air. Brush turkey with 1 tablespoons melted butter and season with salt and pepper. Make the veggies:  Preheat oven to 425 degree with rack in lowest position. Place all the vegetables in a large bowl. Drizzle with oil, season with salt and pepper, and toss to combine. Arrange veggies in a single layer on a rimmed baking sheet. Top with a rack. Place turkey breast on rack, skin skide up and roast for 30 minutes. Reduce oven temp to 325 degrees. Continue roasting, rotating sheet halfway through, and basting turkey with with pan juices and tossing veggies occasionally, until breast is golden brown and thickest part of the turkey registers 150 degrees on an instant-read thermometer, about 1 hour. Transfer veggies to a platter and turkey to a cutting board, and let rest for 30 minutes before carving.

</details>

---

## 15. qa36

**Pregunta:** How should the Fillets of Sole in White Wine be served?

**Respuesta del chatbot:**

> Pour the sauce over the fish and serve [recipe_39283_c00].

**Referencia (ayuda):** Pour the sauce over the fish and serve.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_39283_c00] Fillets of Sole in White Wine</summary>

Fillets of Sole in White Wine  
Ingredients: salt, sole fillets, white wine, butter, flour, mushrooms  
Instructions: Salt the fillets and place them in a greased ovenproof dish. Add the wine, 3 tbsp of butter and the chopped mushrooms. Cover and bake 20 minutes in a 350 oven. Make the sauce: melt the butter in a sauce pan, add the flour and stir. Pour the juices from the baked fish into the butter/flour mixture. Stir and simmer a couple of minutes. Pour the sauce over the fish and serve.

</details>

<details><summary>[recipe_371274_c00] Sole in White Wine and Butter Sauce</summary>

Sole in White Wine and Butter Sauce  
Ingredients: sole fillets, butter, margarine, dried parsley, garlic, white wine, lemon juice, broth, lemon slice  
Instructions: Preheat oven to 425 degrees F.  Lightly grease a 9 x 13-inch pan with non-stick cooking spray. Place melted butter in a shallow bowl. Place bread crumbs, parsley, and garlic in another shallow bowl and combine. Rinse fish and pat dry.  In assemly line fashion, dip both side of fillets in butter and then coat both sides with bread crumb mixture.  Place in prepared pan. Bake, uncovered at 425 degrees for 10 minutes. Meanwhile, pour wine into a saucepan and cook for 3 to 5 minutes over medium heat, stirring occasionally. Mix in lemon juice and broth.  Bring to a boil over midium-high heat, and continue boiling until sauce reduces by about half and thickens. Place fish on platter or individual plates.  Spoon sauce over fillets and garnish with lemon slices.

</details>

<details><summary>[recipe_18778_c00] Baked Sole Fillets</summary>

Baked Sole Fillets  
Ingredients: sole fillets, onion, sour cream, white wine, all-purpose flour, paprika  
Instructions: Preheat oven to 375F degrees. Butter a shallow baking dish and arrange fish pieces in it; cover fish with onion slices. In a small bowl, whisk together sour cream, wine, flour, lemon juice and the seasonings; pour over the fish and onions. Bake, uncovered, for 25 minutes or until fish is tender; do not overcook or fish will dry out.

</details>

<details><summary>[recipe_51242_c00] Fillet or Flounder or Sole in Orange Sauce</summary>

Fillet or Flounder or Sole in Orange Sauce  
Ingredients: fillets of sole, flour, salt, pepper, unsalted butter, onions, dry white wine  
Instructions: Dry fish on paper towels. mix flour, salt and pepper together. dip fish slices in seasoned flour to coat lightly. melt 2 tblsp butter in large skilet. Add onion and saute over medium heat until they are soft but not browned. Leave onion in pan. Add fish filets and cook until lightly browned, turning once, 2 to 3 minutes on each side. Do not crowd fish in pan. Repeat steps 2 and 3 for larger portions of fish. Remove fish to a micro safe dish. Lower heat and melt 2 tablespoons butter, add orange juice concentrate and wine. Stir to combine and heat through. Pour sauce over fish. Microwave few minutes to reheat.

</details>

<details><summary>[recipe_282825_c00] Sole With Leeks and Tomatoes</summary>

Sole With Leeks and Tomatoes  
Ingredients: olive oil, leeks, garlic cloves, dried thyme, bay leaf, canned vegetable broth, dry white wine, diced tomatoes with juice, sole fillets, all-purpose flour  
Instructions: Heat 3 tablespoons oil in heavy large skillet over medium heat. Add leeks, garlic, thyme, and bay leaf. Sauté until leeks are tender, about 5 minutes. Add vegetable broth and wine; boil 5 minutes. Add tomatoes with juices. Boil until sauce thickens, about 5 minutes. Season sauce to taste with salt and pepper. Meanwhile, sprinkle fish with salt and pepper. Fold each fillet in half; secure with toothpick. Dust outside of fish with flour. Heat remaining 3 tablespoons oil in another large skillet over medium-high heat. Add fish and sauté until golden and just opaque in center, about 3 minutes per side. Transfer fish to plates; remove toothpicks. Top fish with sauce.

</details>
