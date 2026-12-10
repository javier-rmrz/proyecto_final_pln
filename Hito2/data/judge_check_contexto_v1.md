# Comprobación manual del juez (Hito 2, §5.2)

Material con el que se hizo la revisión manual de la muestra de 15 respuestas: para cada una, la pregunta, la respuesta del chatbot y los fragmentos que tenía el LLM en el contexto. Criterios:

- **humano_fiel** = `si` si **todo** lo que afirma la respuesta está en los fragmentos del contexto (una traducción fiel cuenta como apoyada); `no` si afirma algo que no está o lo contradice.
- **humano_relevante** = `si` si la respuesta atiende a lo que se pregunta (aunque sea incompleta); `no` si habla de otra cosa o no responde.

Los veredictos están en `data/judge_check.csv` (columnas `humano_fiel`, `humano_relevante`, `revisor` y `comentario`). El del juez se guarda aparte, en `results/judge_sample.csv`, para que no influyera en la revisión. La §5.2 del notebook cruza ambos ficheros y cuenta las coincidencias.

La respuesta de referencia se incluyó solo como ayuda: la fidelidad se juzga contra el **contexto**, no contra la referencia.

---

## 1. qa02

**Pregunta:** How long should the grouper nuggets be refrigerated in the buttermilk and hot sauce?

**Respuesta del chatbot:**

> 30-60 minutes [recipe_102693_c00].

**Referencia (ayuda):** Refrigerate 30-60 minutes.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_102693_c00] Grouper Nuggets</summary>

Grouper Nuggets  
Ingredients: buttermilk, egg, black pepper, canola oil  
Instructions: Cut the grouper fillets in half lengthwise. Then cut into 1 inch strips.  (use scissors). Place nuggets of grouper in a bowl with the buttermilk and hot sauce. Refrigerate 30-60 minutes. Heat oil in a pot or heat your electric fryer. Using your hand, strain out the buttermilk and then crack the egg into the bowl. Mix the egg around. Put the crackers, garlic salt, and pepper into a food processor and process until pretty finely ground.  (not too fine). Put the crackers onto a plate and coat the nuggets one at a time, dropping into the hot oil as you go. These fry up really quick (in like 2 minutes). Serve with cocktail sauce.

</details>

<details><summary>[recipe_373190_c00] Caribbean Jerk Grouper</summary>

Caribbean Jerk Grouper  
Ingredients: olive oil, garlic, brown sugar, soy sauce  
Instructions: In a large bowl, mix the jerk seasoning, olive oil, garlic, brown sugar, orange juice, and soy sauce.  Place the grouper fillets in the marinade, then cover the bowl and refrigerate for 2 to 4 hours. Preheat a heavy skillet over medium-high heat.  Remove the grouper fillets from the marinade and cook for 4 to 5 minutes, until fish is opaque throughout, turning the grouper every minute. Serve immediately, while nice and hot!

</details>

<details><summary>[recipe_313621_c00] Saucy Hot Dogs</summary>

Saucy Hot Dogs  
Ingredients: yellow mustard, American cheese, onion, Worcestershire sauce  
Instructions: Preheat oven to 400 degrees. Combine all ingredients except buns. Spoon mixture evenly into buns. Wrap individually in foil. Warm in oven 10-15 minutes. Let cool for 5 minutes, unwrap, and enjoy!

</details>

<details><summary>[recipe_469425_c00] Homemade Mixed Nut Butter</summary>

Homemade Mixed Nut Butter  
Ingredients: honey, Splenda sugar substitute  
Instructions: Combine all of the ingredients in a blender (I used the ninja blender) and blend until smooth. Store in an air-tight container in the fridge for 4-7 days; enjoy with pears, apples, strawberries, toast, in a cookie, or plain.

</details>

<details><summary>[recipe_275005_c00] Peanut Butter Nutella Sandwich Cookies</summary>

Peanut Butter Nutella Sandwich Cookies  
Ingredients: unsalted butter, creamy peanut butter, granulated sugar, light brown sugar, eggs, flour, baking soda, salt, shortening  
Instructions: In large bowl, cream butter, peanut  butter and sugars.  Beat in eggs one at a time, beating well after each addition.  Combine the flour, soda and salt; gradually add to creamed mixture.  Chill 15 minutes. Preheat oven to 350 degrees.  Using a pastry bag fitted with a large star tube, pipe  star shaped cookies onto sheet of aluminum foil cut to fit cookie sheets; placing cookies approximately 1 ½ï¿½ apart.   Bake 6 to 8 minutes, cookies should just be set and should not brown. When done, slide foil off cookie sheet and leave cookies on foil until cooled.  When cool, spread bottom of cookie with approximately 1 teaspoon of nutella and top with a cookie that is close in size to the bottom cookie.  Place cookies on a rack.  Meanwhile, place chocolate and shortening in a freezer bag.  Place in hot water in the top of a double boiler, leaving the top of the plastic bag open.  When chocolate has melted, holding the top of the plastic bag, gently squeeze, so check that all chips have melted and to ensure the shortening is mixed inches  Cut a tiny hole in one corner of the plastic bag.  Place cookies close together on the cookie racks.  Squeeze plastic bag gently and make a back and forth motion, creating thin chocolate drizzles on all cookies.  Let cookies stand a few hours, until chocolate sets.  Store in an airtight container, up to one week.  Makes approximately 5 dozen cookies. *Melted chocolate chips could also be used to fill cookies, just melt two cups of chocolate chips with one teaspoon of shortening and fill each cookie with approximately one teaspoon.

</details>

---

## 2. qa03

**Pregunta:** When making the Msabbha, should the chickpeas be cooked or raw?

**Respuesta del chatbot:**

> The chickpeas should be hot, almost steaming [recipe_434826_c00].

**Referencia (ayuda):** The chickpeas should be hot, almost steaming.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_434826_c00] Msabbha</summary>

Msabbha  
Ingredients: chickpeas, tahini, olive oil, parsley, salt, paprika, garlic  
Instructions: The chickpeas should be hot, almost steaming.  Mix the chickpeas and the hummous gently together and add the tahini. Spread into a plate and pour the olive oil all over, and scatter with the parsley, salt, paprika, and freshly minced garlic. Served with pita bread!

</details>

<details><summary>[recipe_524425_c00] Paya Channa</summary>

Paya Channa  
Ingredients: chickpeas, canola oil, onion, cumin seed, garlic cloves, chopped tomato, ginger, tea, broth, green chilies, salt, cumin seeds, garam masala, cilantro, fresh lemon juice  
Instructions: Drain the chickpeas. Rinse them gently with fresh water. Drain again. Put the oil in a wide pan and set over medium-high Now put in the cumin seeds and let them sizzle for about 15 seconds. Put in the onion. Stir and fry until the onion turns quite brown at the edges. Put in the garlic and let it turn golden, stirring as this happens. Now put in the tomatoes. Stir and cook them until they turn dark and thick. Add the ginger and give a few good stirs. Now put in the chickpeas and all the ingredients. Bring to a simmer. Turn the heat to low and simmer, uncovered, for about 10 minutes, stirring gently now and then. Cook until desired consistency. Taste for balance of flavors and make necessary adjustments.

</details>

<details><summary>[recipe_219899_c00] Ethiopian Chickpea Wat</summary>

Ethiopian Chickpea Wat  
Ingredients: extra virgin olive oil, red onion, carrots, potato, cayenne pepper, paprika, ginger, salt, black pepper, cumin, cardamom, tomato paste, chickpeas, water  
Instructions: Heat the oil in a large pot over medium heat. Add the onion, cover and cook until softened, about 5 minutes. Add the carrots and potato, cover and cook 10 minutes longer. Remove and cover and stir in cayenne, paprika, ginger, salt, pepper, cumin, cardamom and tomato paste. Add chickpeas and water and bring to a boil. Reduce heat to low and simmer, covered, until vegetables are tender and the flavor is developed, about 30 minutes, adding a bit more water if needed.  About 10 minutes before the stew is ready, stir in green peas and taste to adjust seasonings.

</details>

<details><summary>[recipe_305985_c00] Aromatic Chickpea Tagine (Tagine Bil Hummus)</summary>

Aromatic Chickpea Tagine (Tagine Bil Hummus)  
Ingredients: dried garbanzo beans, olive oil, saffron thread, paprika, ground cumin, ground ginger, ground cinnamon, tomatoes, red onion, cilantro, parsley  
Instructions: Cook the chickpeas in boiling water until tender. Drain, and peel if liked. *I may try this with 2 cans of cooked chickpeas. Heat the oil in a large saucepan, stir in the saffron and other spices and cook until fragrant. Add the tomatoes, onion, cilantro, parsley, chickpeas, and seasoning. Cover and heat through gently for about 15 minutes, stirring occasionally.

</details>

<details><summary>[recipe_525872_c00] Chickpeas With Aromatic Meatballs</summary>

Chickpeas With Aromatic Meatballs  
Ingredients: beef mince, sea salt, black pepper, olive oil, onion, garlic cloves, fresh parsley, chickpeas, ground cumin, ground coriander, ground cardamom, ground black pepper, ground cinnamon, ground cloves, ground nutmeg  
Instructions: Mix the ground beef in a bowl with salt, pepper and the garam masala. Divide into 4, then roll each piece into 4 balls with wet hands. Sauté meatballs in 1 tablespoon of olive oil, toss until dark golden all over. Take out of the pan with a slotted spoon and place on a paper towel to get rid of any excessive fat. In the same pan sauté onion, garlic and chili in 1 tablespoon of olive oil for 40 seconds, then add the chickpeas and the passata, cover and bring to the boil. Loosen the sauce with a splash of water if needed. Serve with the meatballs and sprinkle with chopped parsley.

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

<details><summary>[recipe_159378_c00] Campfire Onions</summary>

Campfire Onions  
Ingredients: sweet onions, butter, margarine, honey, salt, pepper  
Instructions: Cut each onion into 12 wedges; divide between eight pieces of double-layered heavy-duty foil (about 12 inch square). Top onions with butter, honey and seasonings. Fold foil to seal packets tightly. Grill, covered, over medium-hot heat for 20 minutes or until onions are tender, turning once.

</details>

---

## 4. qa04_es

**Pregunta:** ¿Cuánto tiempo hay que freír los aros de cebolla?

**Respuesta del chatbot:**

> Fry a few at a time for 1 to 1 1/2 minutes on each side o hasta que estén dorados [recipe_100134_c00].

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

<details><summary>[recipe_345992_c00] Oven O-Rings (Onion Rings)</summary>

Oven O-Rings (Onion Rings)  
Ingredients: cornmeal, chili powder, all-purpose flour, buttermilk, onion  
Instructions: Preheat the oven to 425*F. Combine the cornmeal and chipotle powder in a shallow bowl.  Set up two more shallow bowls, filling one with the flour and the other with the buttermilk.  Dip the onion rings in the buttermilk, then dredge the rings in the flour, tossing them lightly in your hands to remove the excess.  Dip them once again in the buttermilk, and finally coat them fully with the cornmeal mixture.  Place the dredged rings on a cookie sheet and bake until crispy, 15 to 18 minutes.

</details>

<details><summary>[recipe_135151_c00] Low-Fat Oven Fried Onion Rings</summary>

Low-Fat Oven Fried Onion Rings  
Ingredients: all-purpose flour, salt, fresh ground pepper, fat free egg substitute, onion  
Instructions: Adjust the oven racks to divide the oven in half.  Preheat oven to 400°F  Spray nonstick baking sheet with nonstick spray. On a sheet of wax paper, combine the flour, salt, and pepper.  Place the breadcrumbs on another sheet of wax paper.  Place the egg substitute in a shallow dish. Coat each double onion ring on both sides with flour mixture, shaking off the excess; dip the onion in the egg, then coat lightly with the bread crumbs.  Arrange the rings on the baking sheet and spray the tops with nonstick spray. Bake on the top oven rack until browned, 10 minutes.  Turn carefully and bake until browned, 5 minutes.

</details>

<details><summary>[recipe_159378_c00] Campfire Onions</summary>

Campfire Onions  
Ingredients: sweet onions, butter, margarine, honey, salt, pepper  
Instructions: Cut each onion into 12 wedges; divide between eight pieces of double-layered heavy-duty foil (about 12 inch square). Top onions with butter, honey and seasonings. Fold foil to seal packets tightly. Grill, covered, over medium-hot heat for 20 minutes or until onions are tender, turning once.

</details>

---

## 5. qa05_es

**Pregunta:** ¿Cuánto tiempo hay que hornear la granola de plátano y nueces?

**Respuesta del chatbot:**

> Hornear la granola de plátano y nueces durante 2 horas, con un tiempo de 5 minutos de reposo antes de mezclar los ingredientes [recipe_32407_c00].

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

<details><summary>[recipe_493982_c00] Fruit and Nut Granola Bars</summary>

Fruit and Nut Granola Bars  
Ingredients: parchment paper, quick-cooking oats, whole wheat flour, walnuts, unsalted sunflower seeds, raisins, cranberries, eggs, maple syrup, honey, light brown sugar, cinnamon, vanilla extract  
Instructions: Preheat oven to 350*F.  Line a 9x13" baking pan with parchment paper. Mix dry ingredients in a large bowl (oats, flour, cereal, walnuts, sunflower seeds, and raisins).  By "cereal", I mean the kind of cereal you eat cold with milk (or soy milk, etc.).  Any kind will work! In a separate bowl, mix egg whites, eggs, and vegetable oil together.  Add maple syrup and honey.  If you don't have/don't want to use maple syrup and honey (or have another sweetener you want to use), just use 1/4 cup of that sweetener. Add bananas and boiled cranberries to the bowl of wet ingredients and mix well. Add wet ingredients to dry ingredients and mix thoroughly. Stir in brown sugar, cinnamon, and vanilla extract.  Depending on how sweet you want the bars to be, you may want adjust the amount of brown sugar.  1/2 cup of brown sugar does not make the bars particularly sweet because of the boiled cranberries, so you might want to add more if you like very sweet bars. Put granola bar mixture into lined 9x13" pan, and press firmly.  Pack this very tightly, as this will help them hold together! Place pan in the oven and bake for 25-35 minutes, or until golden brown. Remove pan from oven and let cool completely (it could take up to an hour). Once the pan has cooled, lift the granola bars out of the pan by grabbing the parchment paper.  Place it on a cutting board/cutting surface. Cut the bars into whatever size you like, and enjoy!

</details>

<details><summary>[recipe_269877_c00] Coconut and Macadamia Granola</summary>

Coconut and Macadamia Granola  
Ingredients: old fashioned oats, whole wheat pastry flour, coconut, salt, pure maple syrup, canola oil, vanilla extract  
Instructions: Preheat oven to 300°F. Blend the oats, flour, coconut, and salt together in a large bowl. In a separate bowl, whisk together until completely incorporated the maple syrup, oil, vanilla, and coconut extract. Add to the oat mixture, stirring well to coat. Place mixture on a large oiled or lightly sprayed baking tray. Bake for 30 minutes. Add the macadamia nuts, turning and stirring the granola to mix them inches Continue to bake an additional 30 minutes. Remove from oven and allow the granola to cool completely. Store in an airtight container in a cool dark place or in the refrigerator.

</details>

<details><summary>[recipe_242416_c00] Healthy Apricot Granola</summary>

Healthy Apricot Granola  
Ingredients: rolled oats, salt, vanilla, honey  
Instructions: In a large bowl, mix together thoroughly by hand. Spread mixture out on a large cookie sheet and bake at 350 for about 30 minutes or until it starts to brown, stirring every 5 minutes. Before baking you may add other ingredients as desired: wheat germ, sunflower seeds, cinnamon --   If you would like to add dried fruit such as dried apricots or raisins, add those after it is baked.

</details>

---

## 6. qa09

**Pregunta:** When making Strawberry Raspberry Jam, should the jars be sterilized before filling them?

**Respuesta del chatbot:**

> No, the available recipe [recipe_100090_c00] does not mention sterilizing the jars before filling them. It only mentions boiling or washing the jars in HOT soapy water, then rinsing in HOT water.

**Referencia (ayuda):** Yes, the jars should be boiled or washed in HOT soapy water, then rinsed in HOT water.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_100090_c00] Strawberry Raspberry Jam</summary>

Strawberry Raspberry Jam  
Ingredients: frozen raspberries, frozen strawberries, water, sugar, brown sugar  
Instructions: You will also need 6 (12 ounces) jelly or jam jars, boiled or washed in HOT soapy water, then rinsed in HOT water Smash the raspberries and strawberries and place them in a large sauce pot with the water. Bring to a simmer over medium-high heat then add the sugars. Turn heat to high and bring to a rolling boil, stirring often. Quickly stir in the pectin and let boil for 1 minute, stirring constantly. Remove from the heat and ladle into the jars to about 1/2-inch from the top. Place the lids on tight and turn the jars upside-down for 15 minutes then turn them right side up. The jam will last for about 6 months in a cool, dark pantry and about 1 year in the refrigerator.

</details>

<details><summary>[recipe_31972_c00] Freezer Strawberry Jam</summary>

Freezer Strawberry Jam  
Ingredients: strawberry, sugar, water  
Instructions: You will need clean plastic containers and lids; rinse them thoroughly with boiling water and make sure they are completely dry. Rinse strawberries gently with clean water, pat dry, then stem and crush them thoroughly, one layer at a time. Measure exactly 2 cups crushed berries into a large bowl; stir in sugar. Let stand for 10 minutes, stirring occasionally. Mix water and pectin in small saucepan; bring to boil on high heat, stirring constantly. Continue boiling and stirring 1 minute. Remove from heat and add to fruit mixture; stir constantly for three minutes or until sugar is dissolved and no longer grainy; a few sugar crystals may remain and that's okay. Fill prepared containers immediately to within 1/2 inch of tops. Wipe off top edges and immediately cover with lids. Let stand at room temperature 24 hours. Your jam is now ready to use, and can be stored in the fridge for up to three weeks or frozen for up to one year. Thaw frozen jam in the fridge before using.

</details>

<details><summary>[recipe_517820_c00] Strawberry Daiquiri Jam</summary>

Strawberry Daiquiri Jam  
Ingredients: strawberries, crushed pineapple, lime juice, rum, granulated sugar, unsalted butter  
Instructions: Prepare canning and jar lids and bring water in the canning bath to a boil. In an 8-quart stainless steel pot, combine strawberries, pineapple, lime juice and rum. Gradually stir in sugar and butter. Bring to a boil over medium hear, stirring constantly until sugar is completely dissolved. Increase heat to medium-high and bring to a full rolling boil, stirring constantly. Stir in pectin. Return to a full rolling boil, stirring constantly and boil for 1 minute best to use a timer). Remove pot from heat and skim off any foam. Let jam cool in the pot for 5 minutes, stirring occasionally. Ladle hot jam into hot jars, leaving a 1/4 inch headspace. Remove any air bubbles. Wipe jar rims and thread with a clean, damp paper towel. Center hot lids on jars and screw on bands until fingertip tight. Place jars in canner, making sure they are covered by at least an inch of water. Cover and bring to a gentle boil, process 4-oz jars and 8-oz jars for 10 minutes; process 1-pint jars for 15 minutes. Remove jars from canner and place on a cloth towel. Let cool for 24 hours, then check seals. Wash and dry jars and store in a cool, dry, dark location.

</details>

<details><summary>[recipe_491778_c00] Strawberry Jam</summary>

Strawberry Jam  
Ingredients: fresh strawberries, lemon juice, granulated sugar, butter  
Instructions: Place strawberries into a preserving pan with lemon juice, and simmer gently, stirring from time to time for 20-30 minutes until the berries are really soft and the liquid has reduced. Remove pan from the heat and add the sugar, stirring until it has dissolved, add the knob of butter and bring to a rolling boil for 20mins. Test for set at about 220c degrees or 105f. An easy way to check that your jam will set is to put a little on a saucer that you have kept in the freezer put it back in the freezer for 2mins if it is ready then when you push it with your finger it will crinkle and form a jelly. If any scum has formed on the top of your jam remove it with a slotted spoon. Leave to stand for 15 minutes while you warm the jars. Pour the jam into the prepared jars and cover.

</details>

<details><summary>[recipe_35192_c00] Raspberry Jam</summary>

Raspberry Jam  
Ingredients: raspberries, sugar  
Instructions: Use a very large pot. When the jam reaches a full rolling boil it will double in volume. Heat mashed berries until they reach a full rolling boil. Boil 2 minutes. Add sugar. Stir well. Bring to a boil, stirring constantly, boil for 2 minutes. Remove from heat. Beat with rotary beater for 4 minutes Pour in sterilized jars and seal.

</details>

---

## 7. qa13

**Pregunta:** What type of rosemary is used in the Barbecued Pork Tenderloins recipe?

**Respuesta del chatbot:**

> Fresh rosemary [recipe_304995_c00] and dried rosemary [recipe_304995_c00].

**Referencia (ayuda):** Both fresh rosemary and dried rosemary are used.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_304995_c00] Barbecued Pork Tenderloins</summary>

Barbecued Pork Tenderloins  
Ingredients: soy sauce, honey, garlic cloves, fresh rosemary, dried rosemary, fresh ground pepper, salt  
Instructions: Place tenderloins in shallow noncorrosive pan.  Add orange juice, soy sauce, honey, garlic, rosemary, and a generous grinding of pepper.  Turn tenderloins over several times to mix marinade.  Refrigerate coverede, turning meat once or twice, at least 2 hours. Start charcoal or gas grill for grilling. When coals are very hot and covered with gray ash, or gas grill is preheated, brush grill rack with oil and place tenderloins on grill.  Sprinkle lightly with salt.  Grill, turning once, until brown and crusty on outside but still juicy inside, 20-25 minutes.  Let stand 10 minutes on serving platter fefore slicing.  Slice diagonally 1/2-inch thick.  Serve at once. Note:  Pork tenderloins can also be grilled under broiler.  Broil 6 inches from heat, turning once, about 20 minutes.

</details>

<details><summary>[recipe_256362_c00] Pork Tenderloin W/ Balsamic Marinade</summary>

Pork Tenderloin W/ Balsamic Marinade  
Ingredients: olive oil, garlic clove, chili powder, salt, dried oregano, ground cumin, ground cloves, ground cinnamon  
Instructions: Trim and rinse pork as needed. Place in a ziplock bag or dish with a tight seal. Whisk together all ingredients until thoroughly blended. Pour marinade over pork. Marinate in refrigerator at least 8 hours or overnight, turning occasionally. Heat grill to medium high. Grill pork until center is pale pink, about *15-17 minutes or to desired doneness. Let rest for 5 minutes, slice & serve immediately. NOTES: May need to adjust cooking time +/- depending on the size & thickness or the tenderloin. The chili powder does not add the heat you may expect. Not sure why, but it won't be spicy as one might anticipate.

</details>

<details><summary>[recipe_207787_c00] Provencal Beef Tenderloin</summary>

Provencal Beef Tenderloin  
Ingredients: beef tenderloin, fresh parsley, fresh rosemary, Dijon mustard, garlic cloves, fresh oregano, fresh thyme, olive oil, fresh ground pepper  
Instructions: Place tenderloin on a sheet of plastic wrap. Combine the parsley, rosemary, mustard, garlic, organo, thyme, oil and pepper in a small bowl and blend together into a paste. Rub the meat with the paste and wrap it in the plastic and refrigerate 1 hour to blend the flavors. Preheat oven to 425 degrees F. Spray a baking dish or shallow roasting pan with cooking oil.  Remove meat from the plastic wrap and place in the pan or dish. Roast until the meat reaches an internal temperature of 130 degrees for rare, about 30-40 minutes.  Let meat stand for 10 minutes before slicing.

</details>

<details><summary>[recipe_92083_c00] Pork Tenderloin Stuffed With Cranberries, Pecans & Rice</summary>

Pork Tenderloin Stuffed With Cranberries, Pecans & Rice  
Ingredients: low sodium beef broth, cranberry juice, cornstarch, onion, garlic, dried sage, pepper, brown rice, wild rice, low sodium beef broth, dried cranberries, pecans, egg  
Instructions: STUFFING: In saucepan, heat oil over medium heat; fry onion, garlic, sage and pepper until softened, about 5 minutes. Add brown and wild rice; stir to coat. Add the 1 cup of stock and bring to boil; reduce heat, cover and simmer until rice is tender and liquid is absorbed, about 45 minutes. Add cranberries and pecans; fluff with fork and let cool. Preheat oven to 375F degrees. Trim any fat from pork. Make lengthwise cut in each tenderloin halfway through; open like a book. Place between plastic wrap; using meat pounder or rolling pin, pound to generous 1/4" thickness. Mix egg into stuffing. Spoon half of it lengthwise down center of each tenderloin. Fold up tenderloins around stuffing. Tie with string at 1" intervals, tucking in and securing ends. In large ovenproof skillet, heat oil over medium-high heat; brown tenderloins. Place skillet in oven; roast until just a hint of pink remains inside and juices run clear when pierced with a fork, about 25 minutes. Transfer to cutting board and tent with foil. Let sit for 10 minutes. Meanwhile, drain off any fat from skillet. Add the 3/4 cup of stock and cranberry juice; bring to boil, scraping up brown bits. Combine cornstarch with 1 tbsp of cold water; whisk into skillet and boil, stirring, until thickened (about 1 minute). Cut pork diagonally into 1/2" slices. Serve with sauce.

</details>

<details><summary>[recipe_453889_c00] Noble House Five-Spiced Pork Tenderloin</summary>

Noble House Five-Spiced Pork Tenderloin  
Ingredients: five-spice powder, kosher salt, sweet onion, fresh figs, plums, red wine, sugar, unsalted butter  
Instructions: In a large pan, put pork and rub 1 tbsp oil all over tenderloins, Sprinkle five-spice powder and kosher salt on both sides all over. Cover pan and chill minimum 1 hour and up to overnight. When ready to make dish, heat a large frying pan with the remaining oil. Add the onions and cook for 4 minutes. Add the figs, plums, wine and sugar. Bring all to a boil and then allow to reduce by half (2 minutes). Remove pan from heat and stir in butter and tarragon. Season to taste, cover and set aside. Heat oven to 425°F. In a lightly oiled frying pan, sear pork over medium-high heat 3 minutes in each side, until browned. Add to a lightly oiled roasting pan and cook in heated oven for 20 minutes. Use a meat thermometer to make sure meat is at least 155F inside. Remove to a cutting board and rest meat for 10 minutes. Carve into thin slices and serve with fig/plum sauce.

</details>

---

## 8. qa14_es

**Pregunta:** ¿Cuánta mantequilla lleva la mantequilla de canela para las galletas Thunder Bay Grille?

**Respuesta del chatbot:**

> La mantequilla de canela para las galletas Thunder Bay Grille lleva 1 barra de mantequilla blanda [recipe_461373_c00].

**Referencia (ayuda):** 1 stick soft butter

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_461373_c00] Thunder Bay Grille Biscuits</summary>

Thunder Bay Grille Biscuits  
Ingredients: flour, sugar, sugar, baking powder, salt, margarine, butter, milk  
Instructions: Stir together flour, both measures of sugar, baking powder and salt in a large mixing bowl. Blend in margarine or butter until the mixture is crumbly. Add milk a little at a time and mix to make a stiff dough. You might not use all of the milk. Drop by heaping tablespoons onto a greased cookie sheet. Bake at 370 degrees until golden brown, approximately 12 minutes. CINNAMON BUTTER. 1 stick soft butter. 1/8 cup brown sugar. 3/4 teaspoon cinnamon. dash of vanilla. Whip all ingredients together with a mixer or wire whip until well blended. Serve with Thunder Bay Biscuits, alongside quick breads or muffins, or over French Toast or pancakes!

</details>

<details><summary>[recipe_423515_c00] Cranberry Crunch Cookies</summary>

Cranberry Crunch Cookies  
Ingredients: all-purpose flour, baking powder, ground cinnamon, salt, butter, brown sugar, granulated sugar, eggs, vanilla  
Instructions: Directions. 1. Preheat oven to 350 degrees F. In a small bowl combine flour, baking powder, cinnamon, and salt; set aside. 2. In large mixing bowl beat butter with an electric mixer on medium to high speed for 30 seconds. Beat in brown sugar and granulated sugar until well combined, scraping sides of bowl occasionally. Beat in eggs and vanilla until combined. Gradually beat in flour mixture until well combined. Stir in cereal (dough will be thick and chunky). 3. Drop dough by well-rounded teaspoons onto ungreased cookie sheet. Bake 8 to 10 minutes or until golden. Transfer cookies to wire rack to cool. Makes about 4 dozen. Nutrition Facts. Calories 103, Total Fat (g) 5, Saturated Fat (g) 3, Monounsaturated Fat (g) 1, Cholesterol (mg) 19, Sodium (mg) 66, Carbohydrate (g) 14, Total Sugar (g) 6, Fiber (g) 1, Protein (g) 1, Calcium (DV%) 1, Iron (DV%) 3, Percent Daily Values are based on a 2,000 calorie diet.

</details>

<details><summary>[recipe_199628_c00] Oatmeal Cinnamon Chips Cookies</summary>

Oatmeal Cinnamon Chips Cookies  
Ingredients: butter, brown sugar, granulated sugar, eggs, vanilla extract, flour, baking soda, quick-cooking oats, raisins  
Instructions: Heat oven to 350°F Beat butter, brown sugar and granulated sugar until creamy. Add eggs and vanilla; beat well. Combine flour and baking soda; add to butter mixture, beat well. Stir in oats, cinnamon chips and raisins (batter will be stiff). Drop by heaping teaspoons onto ungreased cookie sheet. Bake 10-12 minutes or until lightly browned. Cool 1 minute; remove from cookie sheet and place on rack to cool compleetly makes about 4 dozen.

</details>

<details><summary>[recipe_335306_c00] Butterflied Curry Turkey Tenderloins</summary>

Butterflied Curry Turkey Tenderloins  
Ingredients: turkey, lime juice, curry powder, lime rind, garlic powder, salt, cumin, cinnamon, pepper  
Instructions: Butterfly turkey tenderloins lengthwise. Gently flatten between two pieces of wax paper. Combine other ingredients in a Ziploc bag and marinade turkey for 1-2 hours or more, depending on your time-frame, -OR- use the marinade as a glaze for the turkey while you are BBQ'ing them. Grill on your BBQ, cooking each side for 5-10 minutes.

</details>

<details><summary>[recipe_211087_c00] Cinnamon Peanut Brittle</summary>

Cinnamon Peanut Brittle  
Ingredients: water, sugar, cream of tartar, light corn syrup, cinnamon, unsalted butter, peanuts, baking soda  
Instructions: Combine the water, sugar, cream of tartar and corn syrup in a medium-size heavy saucepan fitted with a candy thermometer. Bring to a boil over medium heat. After it boils, stir the mixture occasionally. Boil the mixture until it reaches 340°. The color should be deep golden brown. Remove from the heat and, working quickly, stir in the cinnamon with a wooden spoon. Stir in the butter until melted, then the peanuts and baking soda. Pour the mixture onto an oiled cookie sheet with sides and spread it out a bit with the back of a wooden spoon, to about 1/4-inch thickness (it may not fill the whole pan). Let harden, uncovered, in a cool place, 30 to 45 minutes. Once cool, break the brittle into pieces. Store in an airtight container.

</details>

---

## 9. qa16

**Pregunta:** How long does it take to cook the polenta until it thickens and pulls away from the sides of the pan?

**Respuesta del chatbot:**

> Cook the polenta for about 10 minutes, stirring often to prevent sticking, until it thickens [recipe_135392_c00].

**Referencia (ayuda):** about 30 minutes

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_308271_c00] Rice Cooker Polenta</summary>

Rice Cooker Polenta  
Ingredients: cornmeal, water, parmesan cheese, green onions, olive oil, oregano, basil, thyme, marjoram, sage  
Instructions: Place all ingredients in rice cooker. Start cooking cycle. After cycle is complete, wait an additional 10 minutes to allow the polenta to absorb all the liquid. Stir well before serving. If you like firmer polenta, let it stand for 5 minutes prior to serving.

</details>

<details><summary>[recipe_135392_c00] Broiled Polenta With Mushrooms and Cheese</summary>

Broiled Polenta With Mushrooms and Cheese  
Ingredients: boiling water, dried porcini mushrooms, water, salt, cornmeal, olive oil, mushrooms, garlic clove, dry white wine, salt, mozzarella cheese, smoked cheddar cheese, provolone cheese, ground black pepper  
Instructions: If you use the porcini mushrooms, pleace them in a bowl, cover with the boiling water, and set aside for about 10 minutes. In a saucepan, bring the 3 cups water and salt to a rapid boil. Add the cornmeal in a thin, steady stream, whisking to prevent lumps. Lower the heat to simmer for about 10 minutes, stirring often to prevent sticking until the polenta thickens. While the polenta cooks, strain the porcini mushrooms and rinse them. Heat the oil in a skillet and saute the  1 1/2 cups mushrooms, garlic, and porcini on medium heat until the oil is absorbed, stirring occasionally. Stir in the wine and add salt. Simmer gently for another minute or two. Preheat the broiler. Spread the polenta in and oiled pie plate or casserole dish. Sprinkle the mozzarella on the polenta. Spoon the sauteed mushrooms over the mozzarella and finish with a layer of the smoked cheddar and/or provolone. Add pepper to taste. Broil for 3-5 minutes until cheese is golden brown, and serve bubbling hot.

</details>

<details><summary>[recipe_518011_c00] Polenta Ai Funghi</summary>

Polenta Ai Funghi  
Ingredients: polenta, milk, garlic cloves, red onion, parsley, butter, butter  
Instructions: Clean chanterelle mushrooms and chop bigger ones, leave small firm ones intact. melt butter in a large pan and add mushrooms. let mushrooms fry for about 10 minutes (they need to let water and simmer until water is gone). in the meanwhile bring milk, cream, salt, pepper and vegetable stock powder (about 1/2 tsp) to a boil, add polenta and cook until soft and fluffy (this depends on which version/brand you use, qick cook is fine). add chopped onion and garlic cloves to onions. incorporate half of the mushroom mixture into polenta (keep warm other half of sautéed mushrooms). transfer polenta mixture to a french oven or baking tray and spread evenly. Let rest until cooled and firm. cut polenta in wedges or rounds and fry in butter or clarified butter until golden brown and crisp on the outside (medium heat, about 2 minutes each). serve on plates and top with remaining mushroom sauce and garnish with chopped parsley.

</details>

<details><summary>[recipe_478152_c00] Italian-Style Veggies over Polenta</summary>

Italian-Style Veggies over Polenta  
Ingredients: polenta, onion, pumpkin, acorn squash, broccoli, cauliflower, carrot, leek, white beans, oregano, marjoram, salt  
Instructions: Heat oil in a large fry pan. Cook the polenta 4 or 5 five minutes a side until firm and slightly crispy on the outside. In a large pan, I used a wok, heat about a tablespoon of oil and fry the onion  for about 2 minutes. Add the squash or pumpkin and cook another 2 minutes. Add the broccoli, cauliflower, red pepper and carrot. Cook until the veggies begin to soften - 6 or 7 minutes. Add the spinach, leek and canned beans. Add the spices and heat through. Serve over the fried polenta slices with a dollop of Red Lentil, or other marinara type sauce.

</details>

<details><summary>[recipe_354024_c00] Healthy, Hearty Italian Dinner</summary>

Healthy, Hearty Italian Dinner  
Ingredients: onion, garlic clove, frozen spinach, canned artichoke hearts, chickpeas, basil, oregano, vermouth, olive oil, salt, eggplant, swiss chard, escarole, broccoli floret, cauliflower floret, diced tomato, olive oil, garlic powder  
Instructions: Brown onions and baby carrots in a little olive oil over medium heat. Stir in other vegetables and toss well. Add spaghetti sauce, stock, vermouth, and herbs. Stir well and bring to a boil. Simmer until carrots are fully cooked and flavors are blended – about 30 minutes though it can hold as long as needed. Taste and adjust seasonings if necessary. If the sauce is too thick for your tastes add additional stock, tomato juice, or V8. If the sauce is too thin for your tastes add tomato paste or simmer, uncovered, until it thickens. To prepare the polenta, first slice about 1/2 to 3/4 inches thick. Lightly grease a griddle with olive oil. Heat it on medium to medium-high heat. Brush the polenta slices with olive oil as well. Brown both sides of the polenta on the hot griddle then sprinkle lightly with garlic powder and Italian seasoning. Serve sauce over polenta and top with Parmesan. If you like, you can round out the meal with a green salad and garlic bread. Note: Feel free to add cooked chicken, browned ground beef, browned sausage, cooked pork, or whatever leftover meat you have if you don’t want a meatless dish. Note: If you are adding leftover vegetables that have already been cooked add them at the last 10 minutes so they don’t overcook. Note: This can be made in the crockpot but may require you to reduce the amount of stock. Brown onions and carrots first for the best flavor.

</details>

---

## 10. qa23

**Pregunta:** When roasting the turkey, how long should I bake it and what is the target internal temperature for the thigh?

**Respuesta del chatbot:**

> Roast the turkey for 2 1/4 hours [recipe_290450_c00]. The target internal temperature for the thigh is 180 degrees F [recipe_290450_c00] or 165 degrees F [recipe_524778_c00].

**Referencia (ayuda):** Bake 3 1/2 hours to 4 hours or until internal temperature of thickest part of thigh reaches 180 degrees.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_290450_c00] Mom's Roast Turkey</summary>

Mom's Roast Turkey  
Ingredients: lemon pepper, season salt  
Instructions: Make sure turkey is thawed. Preheat oven to 325 degrees.  Rinse inside of turkey, pat inside and outside dry with paper towels.  Sprinkle inside of turkey with a little lemon pepper. Prepare turkey dressing, spoon into turkey cavities.  (If do not use stuffing inside turkey, place large pieces of onion inside.).  Tuck ends of drumsticks under band of skin across tail or wire or nylon leg clamp.  Twist wing tips under back. Brush the whole turkey with oil/butter.  Season the whole turkey with seasoning salt and lemon pepper lightly. Place the turkey breast side down; on a rack in a roasting pan. (I know! Everyone bakes them breast side up but that makes the breast dry! Cooking it breast side down lets the yummy juices flow into the breast.). If using a meat thermometer, insert it into the center of inside thigh muscle.  The thermometer should not touch bone. Cover turkey loosely with foil. Roast turkey for 2 1/4 hours. (Adjust baking time according to turkey size). Remove foil; cut band or string between drumsticks so thighs cook evenly.  Continue to cook until meat thermometer or instant-read thermometer registers 180 degrees F.  Juices should run clear and drumsticks should move easily in sockets. Remove turkey from oven.  Cover loosely with foil; let stand for 20 minutes before carving.

</details>

<details><summary>[recipe_524778_c00] Mayonnaise & Herb Roasted Turkey</summary>

Mayonnaise & Herb Roasted Turkey  
Ingredients: fresh sage leaves, thyme, rosemary, oregano, mayonnaise, coarse salt, pepper, celery, onion, butter  
Instructions: Preheat oven to 450-degrees F. Lay turkey in a roasting pan. Remove leaves from herbs stems. Add sage, thyme, rosemary, and oregano to mayonnaise; combine well. Rub mayonnaise/herb mixture all over outside and interior of bird. Liberally salt, and pepper turkey. Add the celery, and onion, inside and out, and tuck the butter in the cavity. Roast turkey in 450-degrees F oven for 30 minutes. Then turn the oven down to 350-degrees F, and insert the meat thermometer into the thickest part of the thigh, being careful not to touch bone. Continue roasting, uncovered, until internal thermometer reaches 165-degrees F. Cover legs with foil partway through roasting if desired. Depending on size of turkey, total cook time will be around 1½-2 hours. Once the thermometer reaches 165-degrees F in the thigh, check the internal temperature of the thickest part of the breast to make sure it reads at least 165-degrees F as well. Remove from oven. Cover loosely with foil and let rest for at least 20-30 minutes (depending on size) before carving. Remember to reserve turkey drippings and juices for gravy.

</details>

<details><summary>[recipe_114483_c00] Moist Oven-roasted Turkey</summary>

Moist Oven-roasted Turkey  
Ingredients: turkey, rosemary, thyme, sage, lemon, apple, unsalted butter, canola oil, kosher salt, fresh ground pepper  
Instructions: Wash the turkey and pat it dry. Place all of the herbs, all the butter, half the lemon and half the apple into the body cavity. Place the other half of lemon and apple into the neck cavity. Truss the turkey with kitchen string or dental floss. Rub canola oil all over the turkey and sprinkle liberally with salt and pepper. If you're using an oven bag, place the turkey in the bag at this point, following the directions on the box. I put about 1 tablespoon of water into the bag. Roast in a 350 degree oven until themometer inserted in the thigh reads 180 degrees. My 15-pound turkey took about 2 hours and 40 minutes. You may want to adjust the oven temperature to 325 if you're not using an oven bag.

</details>

<details><summary>[recipe_378619_c00] Best Way Unbrined Turkey</summary>

Best Way Unbrined Turkey  
Ingredients: turkey, butter, kosher salt, pepper  
Instructions: Preheat a convection over to 375. If your oven has settings for baking or roasting, select roasting. Remove the turkey from the packaging; rinse and dry well. Brush 2 tablespoons melted butter over the skin; sprinkle 4 tablespoons kosher salt and 1 1/2 teaspoons pepper over the skin and in the cavity. Tuck wing tips under and tie the legs together. Place bird breast side up in a V-shaped roasting rack in a shallow roasting pan. Roast for 45 minutes. Baste with 1 cup chicken stock. Return turkey to over and baste with pan drippings every 20 minutes or until internal thigh temperature reaches 165 degrees. A 12 to 16 pound turkey will cook in 1 1/2 to 1 3/4 hours. Let turkey rest before carving for 20 to 30 minutes.

</details>

<details><summary>[recipe_268024_c00] Roast Turkey With Fresh Thyme Rub and Maple Glaze</summary>

Roast Turkey With Fresh Thyme Rub and Maple Glaze  
Ingredients: fresh thyme leaves, salt, ground allspice, pepper, olive oil, butter, margarine, real maple syrup, fresh thyme sprig, apricot, cherries  
Instructions: Heat oven to 325°F Fasten neck skin to back of turkey with skewer. Fold wings across back of turkey so tips are touching. On rack in shallow roasting pan, place turkey, breast side up. In small bowl, mix thyme, salt, allspice, pepper and oil. Rub thyme mixture over turkey. Tuck legs under band of skin at tail (if present), or tie together with heavy string. Insert ovenproof meat thermometer into turkey so tip is in thickest part of inside thigh and does not touch bone. Roast uncovered 1 hour. When turkey begins to turn golden brown, place tent of heavy-duty foil over turkey. Roast 2 hours 30 minutes longer. In small microwavable bowl, microwave butter on High 45 seconds or until melted. Stir in maple syrup. Cut band of skin or remove tie holding legs to allow inside of thighs to cook through. Brush turkey with butter-syrup mixture; roast uncovered 20 to 30 minutes longer, brushing with butter-syrup mixture again after 10 minutes. Turkey is done when thermometer reads 180°F and legs move easily when lifted or twisted. Place turkey on warm platter; cover with foil to keep warm. Let stand 15 minutes for easiest carving. Garnish with thyme sprigs, apricot slices and cherries, if desired.

</details>

---

## 11. qa26

**Pregunta:** How many slices of provolone cheese should I use for each bowl of Amazing French Onion Soup?

**Respuesta del chatbot:**

> 2 slices of provolone cheese on top of each bowl/crock [recipe_184677_c00].

**Referencia (ayuda):** Add 2 slices of provolone cheese on top of each bowl/crock.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_184677_c00] Amazing French Onion Soup</summary>

Amazing French Onion Soup  
Ingredients: butter, sugar, flour, provolone cheese, beef broth, crouton, salt, pepper  
Instructions: Saute onions in butter. Add sugar and flour to make a paste, then add broth stirring to mix well and simmer for 30 minutes. Place 4-6 croutons in bottom of broiler safe bowls/crocks. Pour broth mixture over and croutons will rise to the top. Add 2 slices of provolone cheese on top of each bowl/crock. Put on cookie sheet and broil for a minute or 2 till cheese starts to brown. Let sit for a few minutes.

</details>

<details><summary>[recipe_445037_c00] French Onion Soup</summary>

French Onion Soup  
Ingredients: yellow onion, butter, dry sherry, parmesan cheese, romano cheese, salt, swiss cheese  
Instructions: Sauté onion slices in butter. In a 12-ounce soup bowl, add slices of sautéed onion, dry sherry and Parmesan or Romano cheese. Pour soup stock over all in bowl and add salt to taste. Serve soup in bowl topped with a slice of French bread covered with Swiss cheese.

</details>

<details><summary>[recipe_330031_c00] Low Fat Slow Cooker French Onion Soup</summary>

Low Fat Slow Cooker French Onion Soup  
Ingredients: sweet onions, stout beer, beef broth, Worcestershire sauce, garlic cloves, olive oil  
Instructions: Slice onions thinly, and saute in a skillet liberally sprayed with cooking spray (i.e., Pam, etc.), until limp and lightly carmelized. Place in crock pot, add stout, broth, and worcestershire sauce, crush garlic and add, stir well. Cook 4-6 hours on high heat, or 6-8 on low. Top with slice of dense artisan bread or crostini and a slice of lowfat Provolone, place briefly under a broiler to melt and brown cheese, and serve.

</details>

<details><summary>[recipe_374061_c00] Hubby's Favorite French Onion Soup</summary>

Hubby's Favorite French Onion Soup  
Ingredients: onions, butter, beef broth, water, pepper, thyme leaves, bay leaf, mozzarella cheese, parmesan cheese  
Instructions: In a large nonstick pot melt butter over med-high heat.  Stir in onions to coat with butter.  Cook uncovered 10 minutes stirring often. Reduce to medium low heat and cook for 40-45 minutes, stirring occasionally until golden brown. Stir in broth, water, pepper, thyme and bay leaf- bring to a boil and then reduce heat.  Cover and simmer for 15 minutes. Remove bay leaf. Place toasted bread in the bottom of oven proof bowls, add onion soup and top with mozzarella.  Sprinkle with Parmesan. * do not use glass bowls*. Set oven to broil. Place bowls on cookie sheet. Broil for 1-2 minutes or until cheese is melted and golden brown.

</details>

<details><summary>[recipe_21856_c00] Cream of Cheese Soup</summary>

Cream of Cheese Soup  
Ingredients: butter, margarine, green onions, celery, water, half-and-half, processed cheese spread, instant chicken bouillon, ground nutmeg, dry white wine, paprika, crouton  
Instructions: Melt butter in 3-quart saucepan over medium heat. Cook and stir onions and celery in butter until onions are tender, about 8 minutes. Stir in water, half-and-half, cheese spread, instant bouillon and nutmeg. Heat to boiling over medium heat, stirring constantly; stir in wine. Heat to boiling. Boil and stir 1 minute.

</details>

---

## 12. qa28

**Pregunta:** How long does it take to simmer the crawfish in the Crawfish Italiano dish?

**Respuesta del chatbot:**

> Simmer for 10 min. [recipe_25955_c00]

**Referencia (ayuda):** Simmer for 10 min.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_25955_c00] crawfish italiano</summary>

crawfish italiano  
Ingredients: crawfish, white wine, sun-dried tomatoes, pasta  
Instructions: cook butter,wine,italian dressing,and tomato till melted and blended well. add crawfish. simmerfor 10 min. serve over boiled pasta al dente. i cook by taste so adjust ingriedients to taste.

</details>

<details><summary>[recipe_506584_c00] Crawfish Pasta</summary>

Crawfish Pasta  
Ingredients: butter, crawfish tails, salt, cayenne pepper, shallot, garlic cloves, Worcestershire sauce, heavy cream, fettuccine, parmigiano-reggiano cheese, romano cheese, green onion  
Instructions: Melt butter in a deep skillet over med high heat. Saute 2 lbs. of crawfish tails with fat in the butter for about 5 minutes. Season with a of cayenne and salt. Add shallots, garlic and continue sauteing for 2 to 3 minutes. Stir in worcestershire sauce, hot sauce, the juice of one lemon and the heavy cream. Bring the liquid up to a boil and reduce to a simmer. Simmer for about 10 to 12 minutes - until sauce thickens. Add al dente cooked fettuccine to crawfish sauce. Season with salt and pepper. Fold in  Parmesan Reggiano and Romano cheese. Garnish with chopped green onions.

</details>

<details><summary>[recipe_76792_c00] Crawfish Fettuccini</summary>

Crawfish Fettuccini  
Ingredients: yellow onions, green onions, bell pepper, celery, fresh parsley, butter, flour, crawfish, Velveeta cheese, half-and-half, fettuccine pasta, parmesan cheese  
Instructions: Sauté first four ingredients in butter. Add flour, parsley and crawfish and cook 15 minutes. Add relish, Velveeta and half& half, Add cooked fettuccini, mix and pour into casserole. Top with Parmesan and bake 20 minutes@ 350 degrees F.

</details>

<details><summary>[recipe_128815_c00] Crawfish Dip</summary>

Crawfish Dip  
Ingredients: crawfish, onion, bell pepper, celery, garlic clove, butter, cream cheese, mayonnaise, dry mustard  
Instructions: Sauté bell pepper, onions, celery, garlic and crawfish in butter. Add cream cheese, lower temperature and cover to let cream cheese melt.  Add mayonnaise, salt, pepper, creole seasoning to taste.  Simmer approximately 15-20 minutes. Add parsley if desired. Serve warm.

</details>

<details><summary>[recipe_357344_c00] Crawfish and Grits</summary>

Crawfish and Grits  
Ingredients: crawfish tail, salt, cayenne, olive oil, onion, garlic, half-and-half, grits, parmigiano-reggiano cheese  
Instructions: In a mixing bowl, toss the crawfish tails with salt and cayenne. In a 3-quart saucepan, over medium heat, add the olive oil. When the oil is hot, add the onions. Season the onions with salt and cayenne. Saute for 2 minutes, or until the onions are soft. Add the crawfish and garlic. Continue to cook for 2 minutes. Add the stock and half and half to the pan. Season with salt and cayenne. Bring the liquid to a boil. Reduce the heat to medium-low and simmer for 2 minutes. Add the grits and stir constantly until they are very tender, about 10 minutes. Add the cheese and stir to mix and melt it.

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

<details><summary>[recipe_291898_c00] Pasta With Beans, Artichokes, and Olives</summary>

Pasta With Beans, Artichokes, and Olives  
Ingredients: olive oil, onion, garlic clove, mushroom, white wine, oregano, basil, salt, black pepper, diced tomatoes, black beans, cannellini beans, fettuccine, other pastas, artichoke hearts, kalamata olive  
Instructions: Heat oil in a large nonstick skillet over medium heat. Add onions and garlic and sauté 2-3 minutes. Add mushrooms and sauté 3-5 additional minutes. Deglaze pan with white wine. Add oregano, basil, salt, and pepper and sauté 1 minute. Add tomatoes; cover and simmer 10 minutes. Add beans; cover and simmer an additional 5 minutes. Combine bean mixture, hot cooked pasta, artichoke hearts, and olives in a large bowl; toss well. Serve hot or at room temperature sprinkled with fresh parsley and grated parmesan.

</details>

<details><summary>[recipe_399392_c00] Pasta Shells With Roasted Vegetables</summary>

Pasta Shells With Roasted Vegetables  
Ingredients: eggplants, water-packed artichoke hearts, olive oil, dried thyme, dried rosemary, medium pasta shell, reduced-sodium chicken broth, Dijon mustard, salt, ground black pepper, fresh basil leaf, parmesan cheese  
Instructions: Preheat oven to 400 degrees F. Coat a large baking sheet with cooking spray. In a large bowl, combine eggplant, artichoke hearts, oil, thyme, and rosemary. Toss to coat vegetables with oil and herbs. Arrange vegetables on prepared baking sheet and roast 15 to 20 minutes, until golden brown and tender, turning halfway through cooking. Remove vegetables from oven and set aside. Meanwhile, cook pasta according to package directions, drain, and return to cooking pot. Stir in roasted vegetables and roasted red peppers. Whisk together chicken broth, vinegar, mustard, salt, and pepper. Pour mixture over pasta and toss to coat. Stir in basil. Spoon mixture into shallow bowls and sprinkle Parmesan over top.

</details>

---

## 14. qa34_es

**Pregunta:** ¿Cuánto tiempo hay que hornear las pechugas de pavo con costra de hierbas?

**Respuesta del chatbot:**

> Hornear las pechugas de pavo con costra de hierbas durante 30 minutos [recipe_332967_c00].

**Referencia (ayuda):** Bake turkey 30 minutes in the preheated oven, until the coating is crisp and the internal temperature of the turkey has reached a minimum of 180°F.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_332967_c00] Herb-Crusted Turkey</summary>

Herb-Crusted Turkey  
Ingredients: milk, spicy brown mustard, panko breadcrumbs, dried sage, dried rosemary, dried thyme, dried oregano, garlic clove, turkey breast, nonfat plain yogurt, salt, ground black pepper  
Instructions: Preheat oven to 350°F Lightly coat a baking sheet with cooking spray. In a bowl, thoroughly mix the milk and prepared brown mustard. In a separate bowl, mix the panko, herbs and garlic. Dredge each turkey breast first in the milk mixture, then in the crumb mixture to evenly coat. Bake turkey 30 minutes in the preheated oven, until the coating is crisp and the internal temperature of the turkey has reached a minimum of 180°F. In a bowl, mix the yogurt and whole grain mustard. Season with salt and pepper. Drizzle over the cooked turkey to serve, or use as a dipping sauce.

</details>

<details><summary>[recipe_194936_c00] Citrus and Herb Roast Turkey Breast</summary>

Citrus and Herb Roast Turkey Breast  
Ingredients: turkey breast, salt, fresh ground pepper, butter, fresh rosemary, fresh sage, oranges, lemons, onion, riesling wine  
Instructions: Sprinkle turkey breast evenly with salt and pepper. Stir together butter, rosemary, and sage. Loosen skin from turkey without detaching it; spread butter mixture under skin. Arrange one-fourth of orange and lemon slices over butter mixture. Gently pull skin over fruit. Coat with cooking spray. Place turkey in an aluminum foil-lined baking pan coated with cooking spray. Place onion and remaining orange and lemon slices in pan. Drizzle with wine. Bake at 325° for 2 hours and 15 minutes or until a meat thermometer inserted in thickest portion registers 170°, basting every 30 minutes. Cover loosely with aluminum foil coated with cooking spray to prevent excessive browning after 1 hour and 30 minutes, if necessary.

</details>

<details><summary>[recipe_342341_c00] Martha's Herbed Turkey Breast</summary>

Martha's Herbed Turkey Breast  
Ingredients: cold water, coarse salt, fresh ground black pepper, sugar, turkey breast, garlic cloves, unsalted butter, flat leaf parsley, fresh sage, fresh oregano, fresh rosemary, shallots, carrots, turnips, potatoes, extra virgin olive oil  
Instructions: Combine water, 3/4 cup salt, and the sugar in a large stock pt, stirring until sugar dissolves. Add turkery, weighting it with a plate, if necessary, to submerge completely. Cover, and refrigerate for 6 hours. Remove turkey from brine. Pat dry with paper towels, then let stand at room temperature for 1 hour. Mash garlic and 1/2 tsp salt with the side of a large knife until a paster forms. Transfer to a small bowl and add 4 tablespoons softened butter and herbs. Season with salt and pepper. Using the handle for a wooden spoon, gently separate turkey skin from breast meat, being careful not to tear skin. Spread herb butter mixture evenly under the skin, then smooth down to remove trapped air. Brush turkey with 1 tablespoons melted butter and season with salt and pepper. Make the veggies:  Preheat oven to 425 degree with rack in lowest position. Place all the vegetables in a large bowl. Drizzle with oil, season with salt and pepper, and toss to combine. Arrange veggies in a single layer on a rimmed baking sheet. Top with a rack. Place turkey breast on rack, skin skide up and roast for 30 minutes. Reduce oven temp to 325 degrees. Continue roasting, rotating sheet halfway through, and basting turkey with with pan juices and tossing veggies occasionally, until breast is golden brown and thickest part of the turkey registers 150 degrees on an instant-read thermometer, about 1 hour. Transfer veggies to a platter and turkey to a cutting board, and let rest for 30 minutes before carving.

</details>

<details><summary>[recipe_197435_c00] Roasted Butter Herb Turkey</summary>

Roasted Butter Herb Turkey  
Ingredients: butter, poultry seasoning, garlic, carrots, onions, low sodium chicken broth, salt, pepper, fresh herbs, lemon  
Instructions: n a small bowl, combine softened butter, poultry seasoning, garlic herb sauce mix, and crushed garlic. Use a fork to mix together until well combined. Cover and put in the refrigerator for 15 to 30 minutes, until firm but not hard. Preheat the oven to 450 degrees F. Arrange celery, carrots, and half of the diced onions in the bottom of a roasting pan. Add chicken broth and set aside. Rinse the thawed turkey and pat dry. Use your finger to carefully loosen the skin around the entire bird. Take the butter mixture and cut into large pieces. Place the butter pieces under the skin of the entire turkey. Rub the remaining butter pieces on the outside of the skin and season with salt and pepper. Stuff the inside of turkey cavity with remaining onions, fresh herb poultry blend, and lemon slices. (Truss if necessary.) Insert the pop-up thermometer at an angle about 3-inches down from the neck cavity and 2-inches from the breast bone, in the thickest part of the breast. Place turkey on the bed of vegetables in roasting pan. Place in the oven and reduce temperature to 325 degrees F. Roast for 1 hour, then baste with pan juices every 20 minutes until thermometer pops up or until an instant-read thermometer inserted into the thigh registers 180 degrees F, about 3 hours.

</details>

<details><summary>[recipe_271204_c00] Roast Turkey Breast With Herb Stuffing</summary>

Roast Turkey Breast With Herb Stuffing  
Ingredients: turkey breast, fresh parsley, dried thyme leaves, morton lite salt, fresh ground pepper, fat free mozzarella cheese, lean ham, white wine, cornstarch, water, chicken bouillon granule  
Instructions: Lay 3 clean cotton strings, each about 24 inches long, across a large roasting pan sprayed with non-stick spray. Set turkey breast skin side down, over strings. Sprinkle turkey with parsley, thyme, Morton Lite Salt mixture, pepper, cheese and ham. Shape turkey breast into a roll and tie with strings. Turn roast over, so that skin side is up. Insert thermometer into center. Bake in a preheated 325°F oven for 1 to 1-1/2 hours (or until thermometer reads 170 degrees). Place on a serving platter and keep warm for 10 minutes. Mix wine with cornstarch, water and chicken bouillon granules. Add to pan drippings. Cook over medium-high heat, stirring constantly, until thickened. Pour sauce into serving bowl for spooning over slices of meat.

</details>

---

## 15. qa35

**Pregunta:** How do you prepare the pastry for the Shrimp Pie?

**Respuesta del chatbot:**

> To prepare the pastry for the Shrimp Pie, combine 1 1/4 cups all-purpose flour and semolina flour into dry measuring cups; level with a knife [recipe_427459_c00]. Combine flours, sugar, and 1/4 teaspoon salt in a medium bowl; cut in butter and shortening with a pastry blender or 2 knives until the mixture resembles coarse meal [recipe_427459_c00]. Add water mixture to flour mixture; toss with a fork until mixture is well combined (mixture will be crumbly and will not form a ball) [recipe_427459_c00]. Press mixture into bottom and up sides of a 9-inch deep-dish pie plate coated with cooking spray [recipe_427459_c00].

**Referencia (ayuda):** Lightly spoon 1 1/4 cups all-purpose flour and semolina flour into dry measuring cups; level with a knife. Combine flours, sugar, and 1/4 teaspoon salt in a medium bowl; cut in butter and shortening with a pastry blender or 2 knives until the mixture resembles coarse meal. Combine ice water and vinegar in a small bowl. Add water mixture to flour mixture; toss with a fork until mixture is well combined (mixture will be crumbly and will not form a ball). Press mixture into bottom and up sides of a 9-inch deep-dish pie plate coated with cooking spray. Bake at 375° for 5 minutes.

**Contexto (los 5 fragmentos que recibió el LLM):**

<details><summary>[recipe_427459_c00] Shrimp Pie (Scandanavian)</summary>

Shrimp Pie (Scandanavian)  
Ingredients: all-purpose flour, semolina, flour, sugar, salt, butter, vegetable shortening, cider vinegar, large shrimp, fat free cream cheese, egg, all-purpose flour, fat-free evaporated milk, havarti cheese, Fontina cheese, fresh dill, salt  
Instructions: Preheat oven to 375°. To prepare pastry, lightly spoon 1 1/4 cups all-purpose flour and semolina flour into dry measuring cups; level with a knife. Combine flours, sugar, and 1/4 teaspoon salt in a medium bowl; cut in butter and shortening with a pastry blender or 2 knives until the mixture resembles coarse meal. Combine ice water and vinegar in a small bowl. Add water mixture to flour mixture; toss with a fork until mixture is well combined (mixture will be crumbly and will not form a ball). Press mixture into bottom and up sides of a 9-inch deep-dish pie plate coated with cooking spray. Bake at 375° for 5 minutes. Remove from oven; cool on a wire rack. To prepare filling: Heat a large nonstick skillet over medium-high heat. Coat pan with cooking spray. Add the shrimp; cook 1 minute or until shrimp turn pink. Remove from heat. Combine cream cheese and egg in a medium bowl; beat with a mixer at medium speed until well blended. Add 2 teaspoons flour; beat 1 more minute, beat in milk. Add shrimp, Havarti cheese, dill, and 1/8 teaspoon salt, stirring well. Pour shrimp mixture into prepared crust. Bake at 375° for 40 minutes or until set. Remove from oven; let stand 10 minutes before serving.

</details>

<details><summary>[recipe_534144_c00] Gluten-Free Salmon and Spinach Pie</summary>

Gluten-Free Salmon and Spinach Pie  
Ingredients: salmon, fresh spinach leaves, shallots, butter, milk, parmesan cheese, salt, white pepper powder, all-purpose flour, coconut oil, egg, salt, water  
Instructions: Make the pie dough. a. Whisk flour and salt in a bowl until well-combined. b. Add in coconut oil and mix thoroughly. Mixture will be crumbly. Celsius Add in egg and mix. Mixture will still be crumbly. d. Add in the water about a tablespoon at a time. Dough should come together but should not be too wet. Use less or more water if needed. e. Wrap the dough in plastic wrap and set aside in the refrigerator. Make the filling. a. Melt butter in a pan. b. Sautee shallots over medium heat until translucent. About 2 minutes. Celsius Add flour and roast for another minute. d. Whisk in milk. e. Add salmon and spinach leaves. Toss for about a minute. f. Turn off the heat and fold in cheese. g. Season with salt and pepper. Assemble the pie. a. Divide the dough into 10 balls. Put each ball in between sheets of parchment paper and flatten with a rolling pin. b. Pour the filling into individual soup cups. Celsius Top the soup cups with prepared pie dough. d. Make small incisions on the pie dough using a paring knife. e. Brush the dough with egg yolks. f. Bake for 10-12 minutes at 180C/360°F.

</details>

<details><summary>[recipe_59750_c00] Scallop and Shrimp Turnovers</summary>

Scallop and Shrimp Turnovers  
Ingredients: butter, shallot, dry white vermouth, reduced-sodium chicken broth, Dijon mustard, white wine vinegar, frozen chopped spinach, puff pastry sheets, shrimp, sea scallops  
Instructions: Preheat oven to 500^F. In a large skillet over medium high heat, melt butter. Add shallots and mushrooms and saute 5 minutes. Add cream, vermouth, and broth. Boil until reduced to 1 cup, about 12 minutes. Mix in mustard and vinegar and then the spinach. Season with salt and pepper and allow to cool. Roll out 1 pastry sheet to a 12 inch square and cut into 4 six inch squares. Place 1/8 of spinach mixture on bottom half of each square and top with 2 shrimp and 2 scallop halves. Brush pastry edges with water. Fold over top half of each square to form a rectangle. Press edges together with a fork and place on a large baking sheet. Repeat with remaining spinach puff pastry, spinach mixture, shrimps and scallops. Bake pastries 5 minutes then reduce the oven temperature to 375^F. Bake an additional 15 minutes until pastries are golden brown and puffed. Serve warm.

</details>

<details><summary>[recipe_505959_c00] Shrimp and Pea Pod Casserole</summary>

Shrimp and Pea Pod Casserole  
Ingredients: penne pasta, butter, margarine, fresh mushrooms, garlic cloves, salt, pepper, milk, cooking sherry, white wine, chicken broth, cheese, swiss cheese, medium shrimp, peas, parmesan cheese, cornstarch, water  
Instructions: Heat oven to 350. Spray rectangular baking dish, 13x9 inches,with cooking spray. Cook and drain pasta as directed on package. While pasta is cooking, melt butter in 3 quart saucepan over low heat. Cook mushrooms and garlic in butter, stirring occasionally, until mushrooms are tender. Add salt and pepper. Gradually stir in milk, sherry and broth. In a small cup add cornstarch and water until smooth. Add to milk mixture in pan. Cook over medium heat, stirring constantly, until mixture is smooth and bubbly. Stir in Fontina or Swiss cheese until melted, remove from heat. Stir pasta, shrimp and pea pods into mushroom mixture; pour into baking dish. Sprinkle with Parmesan cheese and almonds. Bake uncovered 20-25 minutes or until cheese is golden brown.

</details>

<details><summary>[recipe_124563_c00] Salmon, Leek, Potato & Ricotta Pie</summary>

Salmon, Leek, Potato & Ricotta Pie  
Ingredients: salmon fillets, light olive oil, leeks, potatoes, ricotta cheese, egg, puff pastry, egg  
Instructions: Preheat oven to 220deg Celsius. Place oil in a frying pan and gently cook leeks for 3-4 mints until soft.  Remove and cool. Mix ricotta & egg in a mixing bowl to combine, season well with salt and pepper. Stir through salmon leeks and potato. Lay one sheet of puff pastry onto a lightly greased baking tray.  Spoon filling into the middle.  Brush edges with egg wash and top with other sheet of pastry.  Press edges together with a fork & cut 3 vents in top of pie. Decorate with extra pastry and brush with egg wash. Bake for 30-35 minutes until light brown and crisp.  Serve warm or cold with a mixed salad.

</details>
