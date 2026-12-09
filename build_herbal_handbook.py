import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

os.makedirs("output", exist_ok=True)

# Color Palette matching Vintage Botanical & Sage Apothecary Aesthetic
PLUM_BG = colors.Color(54/255, 34/255, 48/255)
PLUM_DARK = colors.Color(38/255, 22/255, 34/255)
GOLD_BRIGHT = colors.Color(218/255, 186/255, 118/255)
GOLD_MUTED = colors.Color(186/255, 158/255, 102/255)
CREAM_PAPER = colors.Color(251/255, 249/255, 244/255)
SAGE_DARK = colors.Color(52/255, 86/255, 62/255)
SAGE_BG = colors.Color(225/255, 236/255, 226/255)
SAGE_CARD = colors.Color(242/255, 247/255, 242/255)
SAGE_BORDER = colors.Color(168/255, 192/255, 172/255)
INK = colors.Color(30/255, 34/255, 32/255)
MUTED_INK = colors.Color(92/255, 102/255, 96/255)

WELLNESS_AREAS = [
    ("01", "BRAIN, MOOD & SLEEP", [
        ("Chamomile & Lavender Evening Infusion", "chamomile",
         "A gentle floral tea traditionally sipped before rest to quiet racing thoughts and ease evening tension.",
         "• 1 tbsp dried German chamomile flowers\n• 1 tsp dried English lavender buds\n• 1/2 tsp dried lemon balm leaves\n• 1.5 cups boiling filtered water",
         "Sip 1 warm cup 30–45 minutes before sleep. Store dried herbs in an airtight jar for up to 12 months.",
         "1. Place chamomile, lavender, and lemon balm in a warmed teapot.\n2. Pour boiling water over the herbs and cover tightly to retain essential oils.\n3. Steep 8–10 minutes, strain cleanly, and serve warm.",
         "Avoid chamomile if allergic to ragweed or plants in the Asteraceae family."),
        ("Lemon Balm & Passionflower Calm Glycerite", "lemon_balm",
         "An alcohol-free, sweet botanical extract crafted to steady daytime overwhelm without drowsiness.",
         "• 1/2 cup dried lemon balm leaves\n• 1/4 cup dried passionflower herb\n• 3/4 cup food-grade vegetable glycerin\n• 1/4 cup distilled water",
         "Take 25–35 drops in water up to three times daily. Shelf life: 18 months in amber glass.",
         "1. Combine dried herbs in a sterilized 8 oz mason jar.\n2. Whisk glycerin and distilled water together and pour over herbs until submerged.\n3. Cap tightly, shake daily for 4 weeks, strain through cheesecloth, and bottle.",
         "Consult a healthcare provider before combining passionflower with sedative medications."),
        ("Valerian & Cinnamon Nighttime Root Elixir", "valerian",
         "A warming root decoction blended with aromatic Ceylon cinnamon to smooth valerian's earthy aroma.",
         "• 1 tsp cut dried valerian root\n• 1/2 Ceylon cinnamon stick\n• 1 tsp dried chamomile blossoms\n• 1.5 cups filtered water",
         "Drink 1 small cup 40 minutes before bed. Refrigerate unused tea up to 24 hours.",
         "1. Simmer valerian root and cinnamon in covered water on low heat for 12 minutes.\n2. Remove from heat, add chamomile, and steep covered for 5 minutes.\n3. Strain into a mug and add 1/2 tsp raw honey if desired.",
         "Valerian may cause vivid dreams or rare stimulation in a small percentage of individuals; avoid with sedatives."),
        ("Ashwagandha & Nutmeg Warm Moon Milk", "ashwagandha",
         "An Ayurvedic evening tonic supporting deep relaxation and restorative overnight recovery.",
         "• 1 tsp organic ashwagandha root powder\n• 1 cup warm almond or oat milk\n• Pinch of freshly grated nutmeg\n• 1 tsp raw honey or maple syrup",
         "Drink 1 warm cup nightly before sleep. Store dry powder in a cool dark pantry for 12 months.",
         "1. Warm milk gently in a small saucepan without boiling.\n2. Whisk in ashwagandha powder and nutmeg for 2 minutes until smooth.\n3. Pour into a mug and stir in sweetener.",
         "Avoid ashwagandha during pregnancy and consult a physician if managing thyroid or autoimmune conditions.")
    ], [
        ("Holy Basil (Tulsi) & Rose Clarity Tea", "tulsi",
         "An aromatic adaptogenic leaf infusion that lifts mental fog while keeping the nervous system grounded.",
         "• 1 tbsp dried holy basil (Tulsi) leaves\n• 1 tsp dried organic red rose petals\n• 1/4 tsp crushed green cardamom pods\n• 1.5 cups boiling water",
         "Enjoy 1–2 cups during morning or afternoon study. Keeps 12 months in sealed glass.",
         "1. Combine Tulsi, rose petals, and crushed cardamom in a heatproof infuser.\n2. Pour boiling water over herbs, cover, and steep 7–9 minutes.\n3. Strain and enjoy warm or over ice.",
         "Holy basil may mildly influence blood sugar; monitor closely if taking glucose-lowering medication."),
        ("Milky Oatstraw & Skullcap Nerve Nourisher", "oatstraw",
         "A mineral-rich green infusion prized by herbalists for replenishing frazzled mental reserves.",
         "• 2 tbsp dried milky oatstraw\n• 1 tbsp dried American skullcap herb\n• 1 tsp dried peppermint leaves\n• 1 quart boiling water",
         "Drink 1–2 cups daily. Refrigerate leftover infusion and consume within 36 hours.",
         "1. Place oatstraw and skullcap in a quart mason jar and fill with boiling water.\n2. Cover tightly and steep 2–4 hours; add peppermint for the final 10 minutes.\n3. Strain thoroughly and chill.",
         "Source skullcap strictly from reputable botanical suppliers to ensure pure Scutellaria lateriflora."),
        ("Lavender & Magnesium Pillow Mist", "lavender",
         "A soothing aromatic room and linen spray that signals the senses to unwind at night.",
         "• 1/4 cup distilled water\n• 2 tbsp alcohol-free witch hazel\n• 12 drops pure lavender essential oil\n• 4 drops Roman chamomile essential oil",
         "Mist lightly onto pillowcases 10 minutes before sleep. Shelf life: 6 months in dark glass.",
         "1. Pour witch hazel and essential oils into a clean 4 oz dark glass spray bottle.\n2. Swirl gently to disperse oils, then top with distilled water.\n3. Shake well before each evening misting.",
         "For external linen and room use only; keep away from eyes and pets."),
        ("Rosemary & Peppermint Focus Inhaler", "rosemary",
         "A pocket-sized aromatic botanical blend for crisp alertness during long reading or work sessions.",
         "• 6 drops rosemary essential oil\n• 6 drops peppermint essential oil\n• 3 drops sweet orange essential oil\n• Cotton wick & glass nasal inhaler",
         "Inhale 2–3 slow breaths as needed during daytime focus. Refill every 2–3 months.",
         "1. Drop essential oils directly onto a clean cotton inhaler wick inside a glass dish.\n2. Use tweezers to insert wick into a glass aromatherapy inhaler tube.\n3. Cap tightly between uses.",
         "Avoid strong peppermint inhalation near infants or young children.")
    ]),
    ("02", "IMMUNE, SEASONAL & ALLERGY WELLNESS", [
        ("Classic Elderberry, Ginger & Clove Syrup", "elderberry",
         "A rich, dark-berry seasonal syrup simmered with warming spices for winter household wellness.",
         "• 1 cup dried black elderberries\n• 2 tbsp freshly grated ginger root\n• 1 Ceylon cinnamon stick + 4 whole cloves\n• 3.5 cups water + 3/4 cup raw honey",
         "Take 1 tbsp daily for seasonal support (1 tsp for children over age 2). Keeps 3 months refrigerated.",
         "1. Simmer elderberries, ginger, cinnamon, and cloves in water until liquid reduces by half (about 30 minutes).\n2. Cool to lukewarm, mash berries, and strain through fine cheesecloth.\n3. Whisk in raw honey and bottle in sterilized glass.",
         "Always cook elderberries thoroughly before consuming, and never give raw honey to infants under 12 months."),
        ("Echinacea & Goldenseal Seasonal Tincture", "echinacea",
         "A concentrated root-and-herb extract kept on hand at the earliest sign of seasonal sniffles.",
         "• 1/2 cup chopped dried echinacea purpurea root\n• 1/4 cup dried aerial echinacea herb\n• 2 cups 45%–50% food-grade vodka\n• Pint glass jar & amber dropper bottle",
         "Take 30–40 drops in water 3 times daily for up to 10 days. Shelf life: 3 years.",
         "1. Pack dried echinacea root and herb into a clean pint jar.\n2. Pour vodka over herbs until completely submerged by 1 inch; cap tightly.\n3. Steep 4–6 weeks in a dark cabinet, shaking daily, then strain and bottle.",
         "Best used for short 7–10 day periods; avoid if allergic to Asteraceae plants or managing autoimmune conditions."),
        ("Stinging Nettle & Quercetin-Rich Spring Tea", "nettle",
         "A mineral-dense green leaf infusion traditionally taken before and during high-pollen seasons.",
         "• 2 tbsp dried stinging nettle leaves\n• 1 tbsp dried peppermint leaves\n• 1 tsp dried rosehips, crushed\n• 2 cups boiling filtered water",
         "Drink 2 cups daily during spring and autumn pollen shifts. Dry leaves keep 12 months.",
         "1. Place nettle, peppermint, and rosehips in a glass teapot or French press.\n2. Pour boiling water over herbs, cover, and steep 12–15 minutes.\n3. Strain through fine mesh and enjoy warm or iced.",
         "Use dried or thoroughly cooked nettle leaves only; consult a doctor if taking diuretics or blood thinners."),
        ("Traditional Fire Cider Apple Vinegar Tonic", "fire_cider",
         "A bold, warming kitchen oxymel infused with roots, citrus, and aromatic culinary herbs.",
         "• 1/3 cup grated fresh ginger & horseradish\n• 4 cloves crushed garlic + 1 sliced lemon\n• 2 sprigs fresh rosemary & thyme\n• 2 cups raw apple cider vinegar + 1/4 cup honey",
         "Take 1 tbsp diluted in warm water daily. Keeps 6 months in a cool pantry or refrigerator.",
         "1. Layer roots, garlic, lemon, and herbs in a clean quart glass jar.\n2. Pour raw apple cider vinegar over ingredients (use parchment under metal lids); steep 3–4 weeks.\n3. Strain cleanly, stir in raw honey to taste, and bottle.",
         "Dilute in water before drinking to protect tooth enamel; consult a doctor if sensitive to acidic foods.")
    ], [
        ("Astragalus & Shiitake Deep Immune Broth", "astragalus",
         "A savory traditional root-and-mushroom stock simmered to nourish seasonal resilience.",
         "• 5 slices dried astragalus root\n• 4 dried shiitake mushrooms\n• 4 slices fresh ginger + 2 cloves garlic\n• 6 cups filtered water or vegetable broth",
         "Sip 1 warm mug daily during colder months. Keeps 4 days refrigerated or 2 months frozen.",
         "1. Combine astragalus, shiitake, ginger, and garlic in a covered pot with water.\n2. Simmer gently on low heat for 40 minutes.\n3. Strain out tough astragalus slices, season with sea salt, and serve warm.",
         "Traditionally paused during acute high fever; consult a healthcare practitioner if immunocompromised."),
        ("Thyme, Lemon & Raw Honey Throat Oxymel", "thyme",
         "A sweet-and-tangy herbal vinegar-honey blend that coats and refreshes a scratchy throat.",
         "• 1/2 cup fresh garden thyme sprigs\n• 1/2 cup raw unfiltered apple cider vinegar\n• 1/2 cup raw wildflower honey\n• Zest of 1 organic lemon",
         "Take 1 tsp slowly as needed. Shelf life: 6 months in a cool dark cupboard.",
         "1. Bruise fresh thyme sprigs gently and place in an 8 oz glass jar with lemon zest.\n2. Pour raw vinegar and raw honey over thyme, stir with a wooden spoon, and cap.\n3. Infuse 2 weeks, strain, and bottle.",
         "Do not give honey preparations to children under 1 year of age."),
        ("Calendula & Salt Warm Nasal & Throat Rinse", "calendula",
         "A soothing, gentle golden floral infusion prepared with pure sea salt for seasonal comfort.",
         "• 1 tbsp dried calendula blossoms\n• 1/2 tsp fine unrefined sea salt\n• 1 cup boiling distilled water\n• Fine paper coffee filter",
         "Gargle warm infusion for 30 seconds twice daily. Prepare fresh each day.",
         "1. Steep calendula petals in covered boiling distilled water for 15 minutes.\n2. Strain through a fine paper filter so zero petals remain, then stir in sea salt.\n3. Cool to comfortable body temperature before gargling.",
         "Always use distilled or previously boiled water for gargles and nasal rinses."),
        ("Rosehip & Hibiscus Vitamin-Rich Ruby Tea", "hibiscus",
         "A tart, jewel-toned botanical infusion packed with natural plant polyphenols and organic acids.",
         "• 1 tbsp crushed dried rosehips\n• 1 tbsp dried hibiscus flowers\n• 1/2 tsp dried orange peel\n• 2 cups boiling water",
         "Drink 1–2 cups hot or iced daily. Dry blend stores well for 12 months.",
         "1. Place rosehips, hibiscus, and orange peel in a heatproof jar.\n2. Pour boiling water over herbs, cover, and steep 10–12 minutes.\n3. Strain through fine mesh to catch rosehip hairs and serve.",
         "Hibiscus may gently lower blood pressure; consult a physician if taking antihypertensive medication.")
    ]),
    ("03", "RESPIRATORY, ORAL & THROAT HEALTH", [
        ("Mullein Leaf & Marshmallow Lung Tea", "mullein",
         "A classic velvety herbal infusion prized for moistening dry airways and soothing respiratory tissues.",
         "• 1 tbsp dried mullein leaves\n• 1 tsp dried marshmallow root\n• 1/2 tsp dried peppermint leaves\n• 1.5 cups boiling water",
         "Drink 1–2 warm cups daily. Strain through paper filter; keeps 12 months dried.",
         "1. Steep mullein, marshmallow root, and peppermint in covered boiling water for 15 minutes.\n2. Pour through a paper coffee filter to remove mullein's fine leaf hairs.\n3. Sweeten lightly with raw honey and sip warm.",
         "Always strain mullein leaf tea through a fine cloth or coffee filter to prevent throat tickle from leaf fuzz."),
        ("Slippery Elm & Licorice Throat Pastilles", "licorice",
         "Soothing herbal lozenges rolled from demulcent bark powder and raw honey for vocal comfort.",
         "• 3 tbsp slippery elm inner bark powder\n• 1 tsp marshmallow root powder\n• 1.5 tbsp raw honey + 1/2 tsp cinnamon\n• Extra slippery elm powder for dusting",
         "Dissolve 1 lozenge slowly in the mouth as needed. Store in an airtight tin for 2 months.",
         "1. Whisk slippery elm, marshmallow powder, and cinnamon in a small bowl.\n2. Stir in raw honey until a firm, pliable dough forms.\n3. Pinch off pea-sized pieces, roll into balls, dust with powder, and air-dry 24 hours.",
         "Take demulcent herbs at least 1 hour apart from oral medications so absorption is not slowed."),
        ("Eucalyptus, Thyme & Pine Steam Inhalation", "eucalyptus",
         "An aromatic herbal steam bowl that opens nasal passages and refreshes heavy breathing.",
         "• 1 tbsp dried eucalyptus leaves\n• 1 tbsp dried garden thyme\n• 4 cups just-boiled water\n• Wide heatproof ceramic bowl & bath towel",
         "Inhale aromatic steam for 5–8 minutes up to twice daily. Prepare fresh each session.",
         "1. Place eucalyptus and thyme in a wide heatproof bowl on a sturdy table.\n2. Pour steaming hot water over the herbs and wait 30 seconds.\n3. Drape a towel over your head 10–12 inches above the bowl and breathe slowly.",
         "Keep eyes closed during steam inhalation and keep bowl safely away from children; avoid if asthmatic without medical advice."),
        ("Sage, Clove & Myrrh Herbal Mouth Rinse", "sage",
         "An astringent, refreshing botanical gargle and rinse supporting healthy gums and fresh breath.",
         "• 1 tbsp dried garden sage leaves\n• 3 whole cloves, lightly crushed\n• 1/4 tsp fine sea salt\n• 1 cup boiling water",
         "Swish and gargle for 30 seconds after brushing. Keeps 3 days refrigerated.",
         "1. Steep sage leaves and crushed cloves in covered boiling water for 15 minutes.\n2. Strain cleanly and dissolve sea salt into the warm liquid.\n3. Cool to room temperature and use as a mouth rinse (do not swallow).",
         "Do not swallow concentrated sage rinses; avoid medicinal sage doses during pregnancy.")
    ], [
        ("Elecampane & Ginger Warming Chest Syrup", "ginger",
         "A traditional aromatic root syrup crafted to warm and support clear breathing in damp weather.",
         "• 2 tbsp dried elecampane root\n• 1 tbsp fresh sliced ginger\n• 2 cups filtered water\n• 1/2 cup raw wildflower honey",
         "Take 1–2 tsp up to three times daily. Store refrigerated for up to 8 weeks.",
         "1. Simmer elecampane root and ginger in covered water on low heat for 25 minutes until reduced to 1 cup.\n2. Strain thoroughly and allow liquid to cool until warm.\n3. Stir in raw honey until dissolved and bottle in dark glass.",
         "Avoid elecampane during pregnancy or if allergic to plants in the Asteraceae family."),
        ("Marshmallow Root Cold-Water Throat Soother", "marshmallow",
         "A silky, mucilage-rich cold infusion that coats a dry, overworked throat without heat.",
         "• 2 tbsp dried cut marshmallow root\n• 2 cups cold filtered water\n• 1/2 tsp dried spearmint leaves\n• Glass pint jar",
         "Sip 1/2 cup slowly as needed throughout the day. Refrigerate and use within 24 hours.",
         "1. Place marshmallow root and spearmint in a clean pint jar and cover with cold water.\n2. Cap tightly and let steep in the refrigerator for 4–8 hours.\n3. Strain through fine mesh and sip cool or room temperature.",
         "Space marshmallow root 1–2 hours away from prescription medications."),
        ("Wild Cherry Bark & Cinnamon Evening Tea", "cinnamon",
         "A classic North American bark infusion traditionally brewed for quiet, restful breathing at night.",
         "• 1 tbsp dried wild cherry inner bark\n• 1/2 Ceylon cinnamon stick\n• 1 tsp dried chamomile flowers\n• 1.5 cups water",
         "Sip 1 warm cup in the evening. Store dry bark in an airtight jar for 12 months.",
         "1. Simmer wild cherry bark and cinnamon gently in covered water for 12 minutes.\n2. Turn off heat, add chamomile blossoms, and steep 5 minutes.\n3. Strain cleanly and enjoy warm.",
         "Use wild cherry bark only for short-term seasonal support (up to 1–2 weeks); avoid during pregnancy."),
        ("Peppermint & Sea Salt Soothing Gargle", "peppermint",
         "A crisp, cooling herbal salt-water gargle that refreshes a tired throat after speaking.",
         "• 1 tbsp dried peppermint leaves\n• 1/2 tsp unrefined sea salt\n• 1 cup boiling water\n• Fine tea strainer",
         "Gargle warm for 30 seconds up to 3 times daily. Prepare fresh.",
         "1. Steep peppermint leaves in covered boiling water for 10 minutes.\n2. Strain into a glass and stir in sea salt until dissolved.\n3. Gargle comfortably warm and spit out.",
         "Avoid peppermint if sensitive to menthol; do not swallow salt gargle.")
    ]),
    ("04", "DIGESTIVE & GUT HEALTH", [
        ("Peppermint, Fennel & Ginger After-Meal Tea", "peppermint",
         "A classic carminative blend that eases post-meal heaviness, gas, and sluggish digestion.",
         "• 1 tbsp dried peppermint leaves\n• 1 tsp lightly crushed fennel seeds\n• 3 thin slices fresh ginger root\n• 1.5 cups boiling water",
         "Sip 1 warm cup 15–20 minutes after meals. Dry herbs keep 12 months in glass.",
         "1. Crush fennel seeds lightly in a mortar to release aromatic oils.\n2. Combine fennel, peppermint, and ginger in a teapot and cover with boiling water.\n3. Steep covered for 8–10 minutes, strain, and serve.",
         "Peppermint may relax the lower esophageal sphincter; choose chamomile or fennel instead if prone to acid reflux."),
        ("Chamomile & Calendula Gut-Soothing Tea", "chamomile",
         "A gentle, comforting floral infusion designed to calm an unsettled or tense stomach.",
         "• 1 tbsp dried chamomile blossoms\n• 1 tsp dried calendula petals\n• 1/2 tsp dried marshmallow root\n• 1.5 cups boiling water",
         "Drink 1 warm cup between meals or before bed. Keeps 12 months in an airtight tin.",
         "1. Place chamomile, calendula, and marshmallow root in a covered mug or teapot.\n2. Pour boiling water over herbs and steep 10 minutes.\n3. Strain cleanly and sip slowly.",
         "Avoid if allergic to ragweed or marigold family plants."),
        ("Gentian, Orange Peel & Ginger Digestive Bitters", "orange_peel",
         "A traditional aromatic bitter tincture taken before meals to awaken natural digestive juices.",
         "• 2 tbsp dried bitter orange peel\n• 1 tbsp chopped dried gentian root\n• 1 tbsp dried ginger root + 4 cardamom pods\n• 1.5 cups 45% vodka",
         "Place 10–15 drops in a splash of water 10 minutes before meals. Shelf life: 3 years.",
         "1. Combine all dried roots, peel, and crushed cardamom in a clean pint jar.\n2. Cover completely with vodka, seal tightly, and steep 4 weeks, shaking daily.\n3. Strain through unbleached filter paper and bottle in amber glass.",
         "Avoid bitter tonics if you have active stomach ulcers, gastritis, or are pregnant."),
        ("Slippery Elm & Cinnamon Demulcent Porridge", "slippery_elm",
         "A traditional nourishing herbal gruel that coats and comforts a delicate digestive lining.",
         "• 1 tbsp slippery elm inner bark powder\n• 1 cup warm oat or almond milk\n• 1/4 tsp Ceylon cinnamon\n• 1 tsp raw honey",
         "Enjoy 1 small warm bowl as a gentle morning or evening nourishment. Mix fresh.",
         "1. Whisk slippery elm powder and cinnamon into 3 tbsp cold water to form a smooth paste.\n2. Slowly whisk in warm milk over low heat for 2 minutes until lightly thickened.\n3. Stir in honey and serve warm.",
         "Take at least 1 hour apart from oral medications.")
    ], [
        ("Ginger, Lemon & Mint Nausea Relief Infusion", "ginger",
         "A bright, warming rhizome-and-leaf tea prized for settling travel or stomach queasiness.",
         "• 5 thin slices fresh organic ginger root\n• 1 tsp dried spearmint leaves\n• 1 tsp fresh lemon juice\n• 1.5 cups water",
         "Sip slowly in small sips as needed. Refrigerate unused tea up to 24 hours.",
         "1. Simmer fresh ginger slices in covered water for 10 minutes.\n2. Remove from heat, add spearmint leaves, and steep 5 minutes.\n3. Strain into a cup and add fresh lemon juice.",
         "Limit fresh ginger to moderate culinary amounts (under 2g dried equivalent daily) during pregnancy."),
        ("Fennel, Caraway & Anise Seed Comfort Brew", "fennel",
         "A fragrant European seed infusion traditionally served after rich meals to relieve bloating.",
         "• 1 tsp fennel seeds\n• 1/2 tsp caraway seeds\n• 1/2 tsp green anise seeds\n• 1.5 cups boiling water",
         "Drink 1 warm cup after dining. Store whole seeds in a dark spice jar for 18 months.",
         "1. Lightly bruise fennel, caraway, and anise seeds with the back of a spoon.\n2. Pour boiling water over seeds in a covered mug and steep 10 minutes.\n3. Strain and enjoy plain.",
         "Avoid medicinal doses of anise or fennel seeds during pregnancy."),
        ("Lemon Balm & Peppermint Stress-Tummy Tea", "lemon_balm",
         "A soothing gut-brain herb pairing ideal when everyday stress settles into the stomach.",
         "• 1 tbsp dried lemon balm leaves\n• 1 tsp dried peppermint leaves\n• 1/2 tsp dried chamomile flowers\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily. Dry leaves retain best potency for 12 months.",
         "1. Combine lemon balm, peppermint, and chamomile in a teapot.\n2. Pour boiling water over herbs, cover tightly, and steep 8 minutes.\n3. Strain and sip warm.",
         "Consult a doctor if managing hypothyroidism before daily high-dose lemon balm use."),
        ("Roasted Dandelion & Chicory Digestive Brew", "dandelion",
         "A rich, coffee-like roasted root infusion that gently stimulates sluggish digestion.",
         "• 1 tbsp roasted dandelion root granules\n• 1 tsp roasted chicory root\n• 1/4 tsp Ceylon cinnamon\n• 1.5 cups water",
         "Enjoy 1 warm cup after breakfast or lunch. Keeps 18 months in a sealed glass jar.",
         "1. Simmer roasted dandelion, chicory, and cinnamon in covered water for 12 minutes.\n2. Strain through fine mesh into a mug.\n3. Serve black or with a splash of oat milk.",
         "Avoid dandelion root if you have blocked bile ducts or gallstones without medical guidance.")
    ]),
    ("05", "LIVER & GALLBLADDER WELLNESS", [
        ("Dandelion Root & Burdock Cleansing Decoction", "dandelion",
         "A classic earthy root tea supporting healthy liver function and gentle metabolic clearance.",
         "• 1 tbsp dried cut dandelion root\n• 1 tbsp dried cut burdock root\n• 3 slices fresh ginger root\n• 2 cups filtered water",
         "Drink 1 cup each morning for 2–3 weeks. Dry roots store well for 18 months.",
         "1. Place dandelion, burdock, and ginger in a small saucepan with cold water.\n2. Bring to a gentle simmer, cover, and cook on low heat for 15 minutes.\n3. Strain into a mug and sip warm.",
         "Consult a physician before using dandelion or burdock if taking diuretics or managing gallstones."),
        ("Milk Thistle Seed & Peppermint Liver Tea", "milk_thistle",
         "A protective seed-and-leaf infusion formulated to nourish liver resilience.",
         "• 1 tbsp freshly ground milk thistle seeds\n• 1 tsp dried peppermint leaves\n• 1/2 tsp dried lemon peel\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily. Grind milk thistle seeds fresh before brewing for best potency.",
         "1. Pulse whole milk thistle seeds in a clean spice grinder until coarsely cracked.\n2. Steep seeds, peppermint, and lemon peel in covered boiling water for 15 minutes.\n3. Strain cleanly and enjoy warm.",
         "Milk thistle is in the Asteraceae family; avoid if allergic to ragweed or daisies."),
        ("Schisandra Berry Five-Flavor Vitality Elixir", "schisandra",
         "A revered traditional East Asian berry decoction prized for supporting liver enzymes and stamina.",
         "• 1 tbsp dried schisandra berries\n• 1/2 Ceylon cinnamon stick\n• 1.5 cups filtered water\n• 1 tsp raw honey",
         "Drink 1 warm cup daily. Store dried schisandra berries in an airtight jar for 12 months.",
         "1. Simmer schisandra berries and cinnamon in covered water on low heat for 15 minutes.\n2. Strain out berries, cool slightly, and stir in raw honey.\n3. Sip slowly.",
         "Avoid schisandra during pregnancy or if experiencing high stomach acidity."),
        ("Turmeric, Black Pepper & Lemon Morning Tonic", "turmeric",
         "A vibrant golden infusion supporting healthy bile flow and antioxidant defense.",
         "• 1/2 tsp organic turmeric powder\n• Pinch of freshly ground black pepper\n• 1 tbsp fresh lemon juice\n• 1 cup warm filtered water + 1 tsp honey",
         "Drink 1 warm cup in the morning. Prepare fresh each day.",
         "1. Whisk turmeric powder and black pepper into warm water until smooth.\n2. Stir in fresh lemon juice and raw honey.\n3. Sip while warm, stirring occasionally.",
         "Avoid concentrated turmeric if you have bile duct obstruction, gallstones, or take blood thinners.")
    ], [
        ("Artichoke Leaf & Lemon Balm Bitter Infusion", "lemon_balm",
         "A traditional Mediterranean bitter leaf tea taken after rich meals to aid fat digestion.",
         "• 1 tsp dried artichoke leaf\n• 1 tbsp dried lemon balm leaves\n• 1/2 tsp dried spearmint\n• 1.5 cups boiling water",
         "Sip 1 small cup after heavier meals. Store dried leaves in dark glass for 12 months.",
         "1. Combine artichoke leaf, lemon balm, and spearmint in a covered teapot.\n2. Pour boiling water over herbs and steep 10 minutes.\n3. Strain and enjoy warm.",
         "Avoid artichoke leaf if allergic to Asteraceae plants or if bile ducts are obstructed."),
        ("Burdock, Dandelion & Cinnamon Bitters", "burdock",
         "A concentrated root extract taken by the drop before meals to support liver-gallbladder rhythm.",
         "• 1/3 cup dried burdock root\n• 1/3 cup dried dandelion root\n• 1 tbsp dried orange peel\n• 1.5 cups 45% vodka",
         "Take 15–20 drops in water before meals. Shelf life: 3 years in amber glass.",
         "1. Place dried roots and orange peel in a pint jar and cover completely with vodka.\n2. Cap tightly and macerate for 4 weeks, shaking every few days.\n3. Strain through coffee filter and bottle.",
         "Not recommended during pregnancy or for individuals with gallstones."),
        ("Peppermint & Rosemary Crisp Afternoon Tea", "rosemary",
         "An aromatic garden leaf tea supporting circulation and comfortable digestion.",
         "• 1 tbsp dried peppermint leaves\n• 1/2 tsp dried rosemary needles\n• 1/4 tsp dried lemon verbena\n• 1.5 cups boiling water",
         "Drink 1 cup after lunch. Keeps 12 months in an airtight spice tin.",
         "1. Steep peppermint, rosemary, and lemon verbena in covered boiling water for 7 minutes.\n2. Strain cleanly into a mug.\n3. Serve warm or chilled.",
         "Use culinary amounts of rosemary; avoid high medicinal doses during pregnancy."),
        ("Nettle, Dandelion Leaf & Lemon Mineral Tea", "nettle",
         "A gentle spring green tea supporting natural fluid balance and liver nourishment.",
         "• 1 tbsp dried stinging nettle leaf\n• 1 tbsp dried dandelion leaf\n• Slice of fresh organic lemon\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily earlier in the day. Dry leaves store for 12 months.",
         "1. Steep nettle and dandelion leaves in covered boiling water for 10 minutes.\n2. Strain and squeeze fresh lemon into the cup.\n3. Enjoy warm.",
         "Consult a doctor before using leaf diuretics alongside prescription blood pressure or fluid medications.")
    ]),
    ("06", "HEART & CIRCULATORY WELLNESS", [
        ("Hawthorn Berry, Leaf & Flower Heart Tonic", "hawthorn",
         "The premier European botanical tonic cherished for nourishing cardiovascular strength and calm.",
         "• 1 tbsp dried hawthorn berries\n• 1 tsp dried hawthorn leaf & flower\n• 1/2 Ceylon cinnamon stick\n• 2 cups water",
         "Drink 1–2 cups daily for steady, long-term support. Dry berries keep 18 months.",
         "1. Simmer hawthorn berries and cinnamon in covered water for 12 minutes.\n2. Turn off heat, add hawthorn leaf and flower, and steep covered for 8 minutes.\n3. Strain and enjoy warm.",
         "Consult a cardiologist or physician before using hawthorn if taking heart or blood pressure medications."),
        ("Hibiscus & Cinnamon Ruby Circulation Tea", "hibiscus",
         "A vibrant crimson infusion supporting healthy blood vessel tone and antioxidant protection.",
         "• 1 tbsp dried hibiscus calyces\n• 1/2 Ceylon cinnamon stick\n• 2 slices fresh ginger root\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily, warm or iced. Keeps 12 months in an airtight glass jar.",
         "1. Place hibiscus, cinnamon, and ginger in a teapot and pour boiling water over.\n2. Cover and steep 10 minutes until deep ruby red.\n3. Strain and serve plain or with a twist of lime.",
         "Hibiscus may enhance blood-pressure-lowering drugs; monitor levels with your healthcare provider."),
        ("Linden Blossom & Rose Calm Heart Infusion", "linden",
         "A fragrant European flower tea traditionally sipped to relax nervous tension around the heart.",
         "• 1 tbsp dried linden (lime) blossoms\n• 1 tsp dried red rose petals\n• 1/2 tsp dried lemon balm\n• 1.5 cups boiling water",
         "Sip 1 warm cup in the afternoon or evening. Dry blossoms keep 12 months.",
         "1. Steep linden blossoms, rose petals, and lemon balm in covered boiling water for 8–10 minutes.\n2. Strain through fine mesh.\n3. Enjoy warm with a drop of raw honey.",
         "Use authentic Tilia species linden blossoms from a reputable herbal apothecary."),
        ("Ginger, Cayenne & Rosemary Warming Foot Soak", "ginger",
         "An invigorating herbal bath that brings soothing warmth to cold feet and sluggish circulation.",
         "• 2 tbsp freshly grated ginger root\n• 2 tbsp dried rosemary needles\n• 1/4 cup Epsom salts + pinch of cayenne\n• 6 cups hot water in a deep basin",
         "Soak feet for 15–20 minutes as needed. Prepare fresh.",
         "1. Steep grated ginger and rosemary in 4 cups boiling water for 10 minutes, then strain into a foot basin.\n2. Add Epsom salts, a tiny pinch of cayenne, and 2 cups cool water to reach a comfortable warm temperature.\n3. Soak feet for 15 minutes and dry thoroughly.",
         "Test water temperature carefully before soaking; avoid hot foot baths if diabetic or experiencing reduced sensation.")
    ], [
        ("Hawthorn & Motherwort Calm-Pulse Tincture", "hawthorn",
         "A classic herbal extract formulated for emotional poise and steady cardiovascular rhythm.",
         "• 1/2 cup dried hawthorn berries & flowers\n• 1/4 cup dried motherwort herb\n• 1.5 cups 45% vodka\n• Pint jar & amber dropper bottle",
         "Take 25–30 drops in water twice daily. Shelf life: 3 years in cool dark storage.",
         "1. Combine dried hawthorn and motherwort in a clean pint jar.\n2. Cover completely with vodka, cap tightly, and steep 4 weeks, shaking daily.\n3. Strain cleanly and bottle in dark glass.",
         "Avoid motherwort during pregnancy and consult a physician if taking cardiac medications."),
        ("Garlic, Lemon & Olive Oil Mediterranean Tonic", "garlic",
         "A simple culinary-herbal preparation supporting healthy circulation and vascular vitality.",
         "• 2 cloves fresh organic garlic, crushed\n• 1 tbsp extra-virgin olive oil\n• 1 tbsp fresh lemon juice\n• Pinch of dried oregano",
         "Drizzle over steamed greens or whole-grain toast daily. Mix fresh.",
         "1. Crush fresh garlic and let rest 10 minutes on the cutting board to activate allicin.\n2. Whisk garlic with olive oil, lemon juice, and oregano.\n3. Enjoy with meals.",
         "Raw garlic may interact with blood-thinning medications; pause concentrated doses before surgery."),
        ("Cacao, Cinnamon & Reishi Evening Elixir", "cinnamon",
         "A rich, comforting polyphenol-dense drink supporting vascular relaxation.",
         "• 1 tbsp raw organic cacao powder\n• 1/2 tsp reishi mushroom dual-extract powder\n• 1/4 tsp Ceylon cinnamon\n• 1 cup warm unsweetened almond milk",
         "Enjoy 1 warm cup in the late afternoon. Store powders tightly sealed for 12 months.",
         "1. Whisk cacao, reishi powder, and cinnamon into warm almond milk over low heat.\n2. Sweeten lightly with maple syrup if desired.\n3. Serve frothy and warm.",
         "Consult a healthcare provider before using reishi if taking blood thinners or immunosuppressants."),
        ("Yarrow & Peppermint Circulation Tea", "yarrow",
         "A traditional aromatic field-herb infusion supporting balanced peripheral blood flow.",
         "• 1 tsp dried yarrow leaf and flower\n• 1 tbsp dried peppermint leaves\n• 1/2 tsp dried elderflowers\n• 1.5 cups boiling water",
         "Drink 1 warm cup as needed. Dry aerial herbs store for 12 months.",
         "1. Steep yarrow, peppermint, and elderflowers in covered boiling water for 10 minutes.\n2. Strain through fine mesh.\n3. Sip warm.",
         "Avoid yarrow during pregnancy and if allergic to plants in the Asteraceae family.")
    ]),
    ("07", "KIDNEY, URINARY & BLADDER HEALTH", [
        ("Dandelion Leaf & Parsley Gentle Fluid Tea", "dandelion",
         "A potassium-rich green leaf infusion supporting healthy kidney filtration without mineral depletion.",
         "• 1 tbsp dried dandelion leaves\n• 1 tbsp fresh flat-leaf parsley, chopped\n• Slice of fresh lemon\n• 1.5 cups boiling water",
         "Drink 1–2 cups earlier in the day. Prepare fresh when using fresh parsley.",
         "1. Place dried dandelion leaf and chopped parsley in a teapot.\n2. Pour boiling water over herbs, cover, and steep 10 minutes.\n3. Strain and add a squeeze of lemon.",
         "Consult a physician before using herbal diuretics if taking blood pressure drugs, lithium, or kidney medications."),
        ("Corn Silk & Marshmallow Urinary Soother", "marshmallow",
         "A silky, demulcent infusion prized for calming and hydrating delicate urinary tissues.",
         "• 2 tbsp dried organic corn silk\n• 1 tbsp dried marshmallow root\n• 2 cups filtered water\n• Fine mesh strainer",
         "Sip 1 cup two to three times daily. Refrigerate unused infusion up to 24 hours.",
         "1. Soak marshmallow root in 2 cups room-temperature water for 2 hours.\n2. Warm gently (do not boil), add dried corn silk, cover, and steep 15 minutes.\n3. Strain cleanly and sip warm.",
         "Seek prompt medical evaluation if experiencing fever, back/flank pain, or persistent urinary symptoms."),
        ("Nettle Leaf & Oatstraw Mineral Hydration Brew", "nettle",
         "A deeply nourishing, caffeine-free herbal water supporting daily electrolyte balance.",
         "• 1 tbsp dried stinging nettle leaf\n• 1 tbsp dried milky oatstraw\n• 1 tsp dried spearmint leaf\n• 2 cups boiling water",
         "Drink 1–2 glasses daily. Dry leaves keep 12 months in airtight glass.",
         "1. Steep nettle, oatstraw, and spearmint in covered boiling water for 15 minutes.\n2. Strain into a glass pitcher.\n3. Serve warm or chilled over ice.",
         "Ensure nettle leaves are fully dried or cooked before steeping."),
        ("Goldenrod & Nettle Autumn Wellness Tea", "goldenrod",
         "An aromatic late-summer blossom infusion supporting healthy urinary flow and seasonal comfort.",
         "• 1 tbsp dried goldenrod flowering tops\n• 1 tsp dried stinging nettle leaf\n• 1/2 tsp dried lemon balm\n• 1 cup boiling water",
         "Drink 1–2 cups daily. Store dried goldenrod in an airtight jar for up to 12 months.",
         "1. Steep goldenrod, nettle, and lemon balm in covered boiling water for 10 minutes.\n2. Strain through fine mesh.\n3. Enjoy plain or with a tiny drop of honey.",
         "Goldenrod is insect-pollinated (unlike ragweed), though those with severe Asteraceae allergies should test cautiously.")
    ], [
        ("Hibiscus & Cranberry Unsweetened Cooler", "hibiscus",
         "A tart botanical beverage that helps keep the urinary tract refreshed and hydrated.",
         "• 1 tbsp dried hibiscus flowers\n• 1/4 cup unsweetened 100% cranberry juice\n• 1.5 cups boiling water\n• Slice of fresh lime",
         "Enjoy 1–2 glasses daily. Refrigerate leftover tea for up to 48 hours.",
         "1. Steep hibiscus flowers in boiling water for 10 minutes and strain.\n2. Stir in unsweetened cranberry juice and cool.\n3. Serve over ice with fresh lime.",
         "Choose pure unsweetened cranberry juice rather than sugary cranberry cocktail blends."),
        ("Cleavers Cold Spring Lymph & Kidney Water", "cleavers",
         "A crisp, green cold-water infusion traditionally taken in spring to gently clear stagnation.",
         "• 3 tbsp dried cleavers herb\n• 2 cups cold filtered spring water\n• 3 slices fresh lemon\n• Pint mason jar",
         "Drink 1–2 glasses daily. Keep refrigerated and finish within 24 hours.",
         "1. Place dried cleavers and lemon slices in a clean glass jar.\n2. Fill with cold water, cap tightly, and refrigerate overnight (8 hours).\n3. Strain cleanly and sip chilled.",
         "Always prepare cleavers as a cold infusion for optimal extraction."),
        ("Horsetail & Oatstraw Mineral Decoction", "horsetail",
         "A silica-rich ancient plant infusion supporting connective tissue and urinary integrity.",
         "• 1 tsp dried spring horsetail herb\n• 1 tbsp dried oatstraw\n• 1.5 cups water\n• Pinch of peppermint",
         "Drink 1 cup daily for up to 2 weeks, then take a 1-week break.",
         "1. Simmer horsetail and oatstraw gently in covered water for 15 minutes.\n2. Turn off heat, add peppermint, steep 5 minutes, and strain.\n3. Drink warm.",
         "Use only certified Equisetum arvense; avoid prolonged continuous use or during pregnancy."),
        ("Marshmallow & Chamomile Evening Calm Tea", "chamomile",
         "A gentle, non-irritating evening infusion that hydrates without stimulating late urination.",
         "• 1 tsp dried marshmallow root\n• 1 tbsp dried chamomile blossoms\n• 1 cup warm water\n• Glass teapot",
         "Sip 1 small cup 1 hour before bed. Prepare fresh each evening.",
         "1. Soak marshmallow root in room-temperature water for 2 hours.\n2. Warm gently (do not boil), add chamomile flowers, cover, and steep 7 minutes.\n3. Strain and drink.",
         "Keep evening fluid intake moderate if you wake frequently at night.")
    ]),
    ("08", "WOMEN'S WELLNESS", [
        ("Red Raspberry Leaf & Nettle Cycle Tea", "raspberry_leaf",
         "A classic, mineral-rich uterine and nutritive leaf infusion cherished across generations.",
         "• 1.5 tbsp dried red raspberry leaf\n• 1 tbsp dried stinging nettle leaf\n• 1 tsp dried spearmint leaf\n• 2 cups boiling water",
         "Drink 1–2 cups daily throughout the month. Dried leaf blend stores well for 12 months.",
         "1. Combine raspberry leaf, nettle, and spearmint in a heatproof teapot.\n2. Pour boiling water over herbs, cover, and steep 12–15 minutes.\n3. Strain and enjoy warm or iced.",
         "Consult a midwife or obstetrician before using red raspberry leaf during early pregnancy."),
        ("Cramp Bark & Ginger Warming Decoction", "cramp_bark",
         "A traditional antispasmodic bark-and-root simmer designed to ease monthly pelvic tension.",
         "• 1 tbsp dried cramp bark\n• 4 slices fresh ginger root\n• 1 Ceylon cinnamon stick\n• 2 cups filtered water",
         "Sip 1 warm cup every 3–4 hours during menstrual discomfort. Keeps 24 hours refrigerated.",
         "1. Simmer cramp bark, ginger, and cinnamon in covered water for 15 minutes.\n2. Remove from heat and steep another 10 minutes.\n3. Strain into a mug and sweeten lightly with honey.",
         "Ensure authentic Viburnum opulus cramp bark from a trusted botanical supplier."),
        ("Chaste Tree (Vitex) & Ginger Morning Drops", "vitex",
         "A traditional Mediterranean berry tincture supporting cyclical hormone harmony.",
         "• 1/2 cup crushed dried vitex berries\n• 1 tbsp dried ginger root\n• 1.5 cups 50% alcohol\n• Amber glass dropper bottle",
         "Take 30 drops in water each morning for 2–3 cycles. Shelf life: 3 years.",
         "1. Crush vitex berries lightly in a mortar and combine with ginger in a jar.\n2. Cover with alcohol, seal tightly, and macerate 4–6 weeks.\n3. Strain through muslin and bottle in dark glass.",
         "Avoid vitex during pregnancy, nursing, or while using hormonal contraceptives or fertility treatments."),
        ("Lady's Mantle & Rose Toning Infusion", "ladys_mantle",
         "An astringent, comforting botanical tea supporting balanced menstrual flow.",
         "• 1 tbsp dried lady's mantle herb\n• 1 tsp dried red rose petals\n• 1/2 tsp dried yarrow leaf\n• 1 cup boiling water",
         "Drink 1–2 cups daily during the second half of the cycle. Keeps 12 months dried.",
         "1. Steep lady's mantle, rose petals, and yarrow in covered boiling water for 10 minutes.\n2. Strain through fine mesh.\n3. Sip warm.",
         "Avoid during pregnancy and if sensitive to Asteraceae plants.")
    ], [
        ("Shatavari & Cardamom Nourishing Tonic", "shatavari",
         "A cooling, moistening Ayurvedic root elixir supporting vitality across all life stages.",
         "• 1 tsp organic shatavari root powder\n• 1 cup warm almond or coconut milk\n• 1/4 tsp ground cardamom & vanilla\n• 1 tsp raw honey or date syrup",
         "Drink 1 warm cup daily. Store dry root powder in an airtight glass jar for 18 months.",
         "1. Whisk shatavari powder and cardamom into milk in a small saucepan.\n2. Simmer gently on low heat for 5 minutes.\n3. Pour into a mug and stir in sweetener.",
         "Shatavari belongs to the asparagus family; avoid if allergic to asparagus."),
        ("Sage & Peppermint Cooling Mist & Tea", "sage",
         "A refreshing herbal infusion prized during midlife transitions for cooling daytime warmth.",
         "• 1 tbsp dried garden sage leaves\n• 1 tbsp dried peppermint leaves\n• 2 cups boiling water\n• Slice of fresh lemon",
         "Chill and sip 1–2 glasses over ice during warm afternoons. Consume within 24 hours.",
         "1. Pour boiling water over sage and peppermint in a covered glass jar.\n2. Steep 10 minutes, strain, and chill in refrigerator.\n3. Serve over ice with lemon.",
         "Avoid medicinal sage infusions during pregnancy or lactation."),
        ("Calendula & Chamomile Sitz Bath Herbs", "calendula",
         "A soothing, skin-comforting floral herbal bath blend for postpartum or external soothing.",
         "• 1/2 cup dried calendula blossoms\n• 1/2 cup dried chamomile flowers\n• 1/4 cup dried comfrey leaf\n• 4 cups boiling water + muslin bag",
         "Use warm herbal infusion in a shallow bath for 15 minutes. For external use only.",
         "1. Tie herbs inside a large muslin pouch and steep in 4 cups boiling water for 20 minutes.\n2. Pour the golden liquid and herb pouch into a warm shallow bath.\n3. Soak comfortably for 15 minutes.",
         "For external bath use only; do not apply comfrey to deep puncture wounds."),
        ("Black Cohosh & Lemon Balm Evening Drops", "lemon_balm",
         "A traditional North American root-and-leaf extract formulated for evening tranquility.",
         "• 1/4 cup dried black cohosh root\n• 1/2 cup dried lemon balm leaf\n• 1.5 cups 45% vodka\n• Amber dropper bottle",
         "Take 20 drops in water in the evening. Shelf life: 3 years in cool dark storage.",
         "1. Combine chopped black cohosh and lemon balm in a pint jar.\n2. Cover completely with vodka, cap tightly, and steep 4 weeks.\n3. Strain cleanly and store in amber glass.",
         "Consult a healthcare provider before using black cohosh, especially if you have liver conditions.")
    ]),
    ("09", "MEN'S WELLNESS", [
        ("Saw Palmetto & Pumpkin Seed Tonic Tea", "saw_palmetto",
         "An earthy berry-and-seed decoction traditionally used to support mature male urinary comfort.",
         "• 1 tbsp crushed dried saw palmetto berries\n• 1 tbsp raw pumpkin seeds, crushed\n• 1 tsp dried nettle root\n• 2 cups water",
         "Drink 1 warm cup daily. Store dried berries and roots in an airtight jar for 12 months.",
         "1. Simmer saw palmetto berries, pumpkin seeds, and nettle root in covered water for 20 minutes.\n2. Strain through fine mesh.\n3. Enjoy plain or with a splash of lemon.",
         "Consult a physician before use if taking hormone medications or anticoagulants."),
        ("Nettle Root & Ginger Vitality Decoction", "nettle",
         "A grounding root simmer supporting healthy stamina, circulation, and prostate wellness.",
         "• 1 tbsp dried stinging nettle root\n• 4 slices fresh ginger root\n• 1/2 tsp cinnamon chips\n• 1.5 cups water",
         "Drink 1 cup each morning. Dry nettle root keeps 18 months in cool dark storage.",
         "1. Combine nettle root, ginger, and cinnamon in a saucepan with cold water.\n2. Bring to a boil, reduce heat, and simmer covered for 15 minutes.\n3. Strain into a mug and sip warm.",
         "Distinct from nettle leaf—use dried nettle root for this decoction."),
        ("Eleuthero (Siberian Ginseng) Focus Tincture", "eleuthero",
         "A classic adaptogenic root extract favored for physical endurance and mental stamina under workload.",
         "• 1/2 cup chopped dried eleuthero root\n• 2 tbsp dried schisandra berries\n• 1.5 cups 45% vodka\n• Amber glass dropper bottle",
         "Take 30 drops in water each morning and early afternoon. Shelf life: 3 years.",
         "1. Place eleuthero root and schisandra berries in a pint glass jar.\n2. Pour vodka over herbs until submerged, seal, and macerate 4–6 weeks.\n3. Strain firmly and bottle.",
         "Take earlier in the day so energy boost does not interfere with sleep; consult a doctor if hypertensive."),
        ("Ashwagandha & Cacao Recovery Smoothie Mix", "ashwagandha",
         "A post-workout botanical powder blend supporting muscle recovery and steady stress balance.",
         "• 1 tsp organic ashwagandha powder\n• 1 tbsp raw cacao powder\n• 1/2 tsp maca root powder\n• 1 cup warm oat milk + banana",
         "Blend and enjoy after physical training. Keep dry powders sealed for 12 months.",
         "1. Combine ashwagandha, cacao, and maca powders in a blender.\n2. Add warm oat milk and half a ripe banana.\n3. Blend until smooth and creamy.",
         "Consult a healthcare provider if you have thyroid conditions or autoimmune sensitivities.")
    ], [
        ("Hawthorn & Ginger Active Heart Tea", "hawthorn",
         "A robust circulatory infusion designed for active men seeking long-term cardiovascular support.",
         "• 1 tbsp dried hawthorn berries\n• 1 tsp dried hawthorn leaf\n• 3 slices fresh ginger root\n• 1.5 cups water",
         "Drink 1 cup daily. Store dried berries in a cool dark pantry for 12–18 months.",
         "1. Simmer hawthorn berries and ginger in covered water for 12 minutes.\n2. Add hawthorn leaf, remove from heat, and steep 8 minutes.\n3. Strain and drink warm.",
         "Consult a physician if taking prescription blood pressure or heart medications."),
        ("Pine Pollen & Cinnamon Morning Elixir", "spruce",
         "A nutrient-dense wild-harvested botanical powder whisked into warm spiced nut milk.",
         "• 1/2 tsp pure cracked-cell pine pollen\n• 1 cup warm almond milk\n• 1/4 tsp Ceylon cinnamon\n• 1 tsp raw honey",
         "Drink 1 cup in the morning. Keep pine pollen tightly sealed in a cool dark cupboard.",
         "1. Warm almond milk gently in a small saucepan.\n2. Remove from heat and whisk in pine pollen, cinnamon, and honey.\n3. Serve immediately.",
         "Avoid pine pollen if you have known allergies to pine trees or tree pollens."),
        ("Peppermint & Rosemary Post-Work Steam", "rosemary",
         "An invigorating herbal shower or facial steam to clear fatigue after outdoor or physical work.",
         "• 3 sprigs fresh rosemary\n• 3 sprigs fresh peppermint\n• 4 cups boiling water\n• Wide ceramic bowl & towel",
         "Inhale aromatic steam for 5 minutes as needed. Prepare fresh.",
         "1. Place fresh herbs in a heatproof bowl and pour boiling water over them.\n2. Lean over bowl with a towel draped over head, keeping face 10 inches away.\n3. Breathe deeply and steadily.",
         "Keep safe distance from hot water to prevent burns."),
        ("Holy Basil & Green Tea Afternoon Tonic", "tulsi",
         "A balanced adaptogenic leaf infusion delivering smooth focus without afternoon crash.",
         "• 1 tsp dried holy basil (Tulsi)\n• 1/2 tsp organic sencha green tea\n• 1 cup hot water (175°F / 80°C)\n• Twist of fresh lemon peel",
         "Enjoy 1 cup mid-afternoon. Store dried leaves in an airtight tin for 12 months.",
         "1. Steep Tulsi and green tea in hot (not boiling) water for 3–4 minutes.\n2. Strain promptly so green tea remains smooth and sweet.\n3. Garnish with lemon peel.",
         "Contains mild natural caffeine from green tea; enjoy before 4 PM.")
    ]),
    ("10", "MUSCULOSKELETAL HEALTH", [
        ("Arnica & Calendula Recovery Oil", "arnica",
         "A classic topical botanical oil massaged onto tired shoulders, calves, and stiff joints.",
         "• 1/2 cup dried arnica flowers\n• 1/4 cup dried calendula petals\n• 1.5 cups organic olive or jojoba oil\n• Dark glass bottle",
         "Massage gently onto unbroken skin as needed. Shelf life: 12 months in cool dark storage.",
         "1. Place dried flowers in a clean dry pint jar and cover completely with oil.\n2. Infuse in a warm sunny window for 3 weeks (or gentle double-boiler 3 hours).\n3. Strain through cheesecloth and bottle.",
         "FOR EXTERNAL USE ONLY. Never apply arnica to broken, scraped, or open skin, and never ingest."),
        ("Willow Bark & Meadowsweet Comfort Tea", "willow_bark",
         "A traditional botanical bark-and-herb decoction prized for soothing everyday body stiffness.",
         "• 1 tsp dried white willow bark\n• 1 tsp dried meadowsweet herb\n• 3 slices fresh ginger root\n• 1.5 cups water",
         "Drink 1 warm cup up to twice daily after meals. Dry bark keeps 18 months.",
         "1. Simmer white willow bark and ginger in covered water for 12 minutes.\n2. Remove from heat, add meadowsweet, and steep 8 minutes.\n3. Strain and drink warm.",
         "Contains natural salicin; avoid if allergic to aspirin, pregnant, nursing, or taking blood thinners."),
        ("Cayenne & Ginger Warming Joint Salve", "cayenne",
         "A penetrating warming balm crafted to bring comforting circulation to stiff hands and knees.",
         "• 1/2 cup ginger-infused olive oil\n• 1/4 tsp organic cayenne powder\n• 2 tbsp grated beeswax\n• 10 drops rosemary essential oil",
         "Apply a thin layer to stiff joints up to twice daily. Wash hands thoroughly after use.",
         "1. Warm infused oil, cayenne, and beeswax in a double boiler until melted.\n2. Let settle 2 minutes so fine cayenne sinks, then pour clear top oil into tin.\n3. Stir in rosemary oil and cool.",
         "External use only. Wash hands with soap immediately after application; keep away from eyes."),
        ("Comfrey & Plantain Poultice Compress", "comfrey",
         "A soothing external herbal leaf wrap used traditionally for sprains and overworked muscles.",
         "• 1/3 cup dried comfrey leaf\n• 2 tbsp dried plantain leaf\n• 1 cup boiling water\n• Clean cotton cloth & bandage",
         "Apply warm compress externally for 20 minutes once or twice daily.",
         "1. Steep comfrey and plantain leaves in boiling water for 15 minutes.\n2. Soak a folded cotton cloth in the warm infusion and wring lightly.\n3. Place over sore area and cover with a dry towel.",
         "External compress use only on intact skin; avoid deep cuts and do not use internally.")
    ], [
        ("Turmeric, Ginger & Tart Cherry Recovery Shots", "turmeric",
         "A concentrated antioxidant-rich botanical shot taken after strenuous exercise.",
         "• 1/2 cup unsweetened tart cherry juice\n• 1 tsp freshly grated turmeric\n• 1/2 tsp grated fresh ginger\n• Pinch of black pepper",
         "Drink 1 small 2 oz shot after intense physical activity. Prepare fresh.",
         "1. Whisk grated turmeric, ginger, and black pepper into tart cherry juice.\n2. Let sit 5 minutes, then strain through a fine tea strainer.\n3. Drink immediately.",
         "Consult a doctor before high-dose turmeric if taking blood thinners or gallbladder medications."),
        ("Magnesium-Rich Nettle & Horsetail Broth", "horsetail",
         "A remineralizing savory herbal infusion supporting bones, tendons, and connective tissues.",
         "• 2 tbsp dried stinging nettle leaf\n• 1 tbsp dried spring horsetail\n• 1 strip dried kombu seaweed\n• 3 cups boiling water",
         "Drink 1 warm cup daily with a pinch of sea salt. Keeps 48 hours refrigerated.",
         "1. Steep nettle, horsetail, and kombu in covered boiling water for 2 hours.\n2. Strain thoroughly and warm gently on the stove.\n3. Season with sea salt and sip.",
         "Use horsetail for 2–3 week cycles with 1-week breaks; avoid during pregnancy."),
        ("Epsom Salt, Lavender & Rosemary Soak", "lavender",
         "A deeply relaxing mineral and botanical bath soak to unwind tight back and leg muscles.",
         "• 1.5 cups pure Epsom salts\n• 1/4 cup dried lavender buds\n• 2 tbsp crushed dried rosemary\n• Large muslin bath bag",
         "Dissolve in a warm bath and soak for 20 minutes before bed. Store dry mix in a glass jar.",
         "1. Tie lavender and rosemary inside a muslin bag to keep tub drain clear.\n2. Pour Epsom salts under warm running bathwater and drop in herb pouch.\n3. Soak calmly for 20 minutes.",
         "Avoid overly hot baths if pregnant or managing cardiovascular conditions."),
        ("Boswellia & Ginger Warming Tea", "ginger",
         "An aromatic resin-and-root infusion supporting comfortable joint mobility.",
         "• 1/2 tsp food-grade boswellia resin tears\n• 4 slices fresh ginger root\n• 1/4 tsp cardamom seeds\n• 1.5 cups water",
         "Drink 1 warm cup daily after meals. Store resin tears in a cool dry jar.",
         "1. Crush boswellia tears lightly in a mortar with cardamom seeds.\n2. Simmer with ginger in covered water for 15 minutes.\n3. Strain through fine mesh and sip warm.",
         "Consult a healthcare practitioner if pregnant, nursing, or taking anti-inflammatory medications.")
    ]),
    ("11", "SKIN, HAIR & BEAUTY", [
        ("Calendula & Chamomile Golden Skin Salve", "calendula",
         "An all-purpose botanical balm that softens dry hands, chapped lips, and rough elbows.",
         "• 1/2 cup calendula-infused sweet almond oil\n• 1/4 cup chamomile-infused olive oil\n• 2 tbsp grated beeswax\n• 6 drops lavender essential oil",
         "Apply cleanly to dry skin as needed. Shelf life: 12 months in a cool cabinet.",
         "1. Melt beeswax and herbal infused oils together gently in a double boiler.\n2. Remove from heat, stir in lavender essential oil, and pour into tins.\n3. Allow to cool undisturbed until solid.",
         "Perform a small inner-arm patch test if sensitive to Asteraceae blossoms."),
        ("Rosewater & Witch Hazel Facial Mist", "rose",
         "A refreshing, alcohol-free botanical toner that hydrates and balances skin tone.",
         "• 1/2 cup pure steam-distilled rosewater\n• 1/4 cup alcohol-free witch hazel\n• 1 tsp vegetable glycerin\n• 4 oz glass spray bottle",
         "Mist lightly onto clean skin morning and evening. Keep refrigerated for 3 months.",
         "1. Pour rosewater, witch hazel, and vegetable glycerin into a sterilized spray bottle.\n2. Shake gently before each use to blend.\n3. Mist face with eyes closed and pat gently.",
         "Ensure witch hazel is distilled without drying denatured alcohol."),
        ("Rosemary & Nettle Herbal Hair Rinse", "rosemary",
         "A clarifying botanical rinse that adds natural shine and invigorates the scalp.",
         "• 2 tbsp dried rosemary needles\n• 2 tbsp dried stinging nettle leaf\n• 2 cups boiling water\n• 1 tbsp raw apple cider vinegar",
         "Use once weekly after shampooing. Make fresh on wash day.",
         "1. Steep rosemary and nettle in covered boiling water for 20 minutes.\n2. Strain thoroughly, cool to lukewarm, and stir in apple cider vinegar.\n3. Pour slowly over hair after washing, massage scalp, and rinse lightly.",
         "Keep rinse out of eyes; rosemary may slightly deepen dark hair tones over time."),
        ("Oatmeal, Lavender & Honey Soothing Mask", "lavender",
         "A gentle, creamy botanical paste that calms dry, wind-chapped skin.",
         "• 2 tbsp finely ground colloidal oats\n• 1 tsp finely ground lavender buds\n• 1 tbsp raw liquid honey\n• 1–2 tbsp warm chamomile tea",
         "Apply for 10–12 minutes once weekly, then rinse with lukewarm water. Mix fresh.",
         "1. Grind rolled oats and lavender buds into a fine powder in a clean grinder.\n2. Stir in raw honey and enough warm chamomile tea to form a smooth paste.\n3. Apply gently to damp skin, rest 10 minutes, and rinse.",
         "Use gentle circular motions when rinsing so oats soothe rather than scrub.")
    ], [
        ("Comfrey & Plantain Outdoor Skin Balm", "plantain",
         "A green herbal salve kept in hiking packs for dry knuckles, minor scrapes, and bug bites.",
         "• 1/2 cup plantain & comfrey infused oil\n• 1.5 tbsp grated organic beeswax\n• 1 tsp raw shea butter\n• 8 drops tea tree essential oil",
         "Dab onto minor dry spots or bug bites as needed. Keeps 12 months in a tin.",
         "1. Melt infused oil, beeswax, and shea butter in a double boiler.\n2. Remove from heat, stir in tea tree oil, and pour into lip-balm tubes or tins.\n3. Cool completely before capping.",
         "For external use on intact or superficial skin only; do not apply to deep wounds."),
        ("Hibiscus & Rosehip Glow Infusion", "rosehip",
         "An antioxidant-rich botanical tea enjoyed internally to support radiant skin hydration.",
         "• 1 tbsp crushed dried rosehips\n• 1 tsp dried hibiscus petals\n• 1/2 tsp dried rooibos tea\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily, warm or chilled. Dried blend stores 12 months.",
         "1. Steep rosehips, hibiscus, and rooibos in covered boiling water for 10 minutes.\n2. Strain through fine paper filter to catch rosehip hairs.\n3. Enjoy plain or with a slice of orange.",
         "Strain rosehips thoroughly through fine filter before drinking."),
        ("Chamomile & Cucumber Cooling Eye Pads", "chamomile",
         "A simple botanical compress to refresh tired eyes after long screen hours.",
         "• 1/2 cup strong chilled chamomile tea\n• 2 tbsp fresh cucumber juice\n• 4 organic cotton rounds\n• Small glass dish",
         "Rest pads over closed eyes for 10 minutes. Prepare fresh.",
         "1. Brew strong chamomile tea, strain well, and chill completely.\n2. Stir in fresh cucumber juice and soak cotton rounds.\n3. Squeeze lightly and rest over closed eyelids.",
         "Keep liquid from dripping directly into open eyes; avoid if allergic to chamomile."),
        ("Burdock & Dandelion Clear-Skin Tea", "burdock",
         "An internal liver-and-lymph supporting root tea traditionally paired with clean nutrition.",
         "• 1 tbsp dried burdock root\n• 1 tsp dried dandelion root\n• 1 tsp dried spearmint leaf\n• 1.5 cups water",
         "Drink 1 cup daily for 3 weeks. Dry roots keep 18 months in glass.",
         "1. Simmer burdock and dandelion roots in covered water for 15 minutes.\n2. Remove from heat, add spearmint, and steep 5 minutes.\n3. Strain and drink warm.",
         "Consult a healthcare provider if pregnant, nursing, or managing gallbladder conditions.")
    ]),
    ("12", "METABOLIC WELLNESS", [
        ("Ceylon Cinnamon & Fenugreek Balance Tea", "cinnamon",
         "A warming spice-and-seed decoction traditionally sipped after meals to support steady energy.",
         "• 1 Ceylon cinnamon stick, broken\n• 1 tsp lightly crushed fenugreek seeds\n• 3 slices fresh ginger root\n• 1.5 cups water",
         "Drink 1 warm cup after meals. Use true Ceylon cinnamon rather than Cassia for daily use.",
         "1. Simmer Ceylon cinnamon, fenugreek seeds, and ginger in covered water for 12 minutes.\n2. Strain into a mug.\n3. Enjoy unsweetened.",
         "Fenugreek may lower blood sugar; consult a physician if taking diabetes medications or pregnant."),
        ("Holy Basil & Ginger Metabolic Infusion", "tulsi",
         "An adaptogenic leaf-and-root tea supporting balanced stress hormones and steady metabolism.",
         "• 1 tbsp dried holy basil (Tulsi) leaves\n• 4 slices fresh ginger root\n• 1/4 tsp crushed cardamom pods\n• 1.5 cups boiling water",
         "Drink 1–2 cups daily between meals. Dried Tulsi keeps 12 months in an airtight tin.",
         "1. Place Tulsi, ginger, and cardamom in a teapot.\n2. Pour boiling water over, cover, and steep 8 minutes.\n3. Strain and sip warm.",
         "Monitor blood glucose closely if combining holy basil with blood-sugar-lowering medications."),
        ("Green Tea, Mint & Lemon Antioxidant Brew", "peppermint",
         "A crisp polyphenol-rich leaf infusion that refreshes energy without sugary beverages.",
         "• 1 tsp organic green tea leaves\n• 1 tbsp dried peppermint leaves\n• 1.5 cups hot water (175°F / 80°C)\n• Fresh lemon wedge",
         "Enjoy 1–2 cups in the morning or early afternoon. Prepare fresh.",
         "1. Steep green tea and peppermint in hot (not boiling) water for 3 minutes.\n2. Strain immediately to avoid bitterness.\n3. Add a squeeze of fresh lemon to boost catechin absorption.",
         "Contains natural caffeine; drink earlier in the day if sensitive."),
        ("Dandelion & Chicory Prebiotic Root Brew", "dandelion",
         "An inulin-rich roasted root beverage that nourishes beneficial gut flora.",
         "• 1 tbsp roasted dandelion root\n• 1 tbsp roasted chicory root\n• 1/4 tsp ground cinnamon\n• 1.5 cups water",
         "Drink 1 cup each morning. Keeps 18 months in an airtight glass jar.",
         "1. Simmer roasted roots and cinnamon in covered water for 15 minutes.\n2. Strain into a warm mug.\n3. Serve black or with unsweetened almond milk.",
         "Start with a half cup if new to chicory inulin, as prebiotic fibers can cause mild initial gas.")
    ], [
        ("Hibiscus & Lemongrass Unsweetened Refresher", "lemongrass",
         "A bright citrus-berry herbal iced tea that replaces sweetened sodas effortlessly.",
         "• 1 tbsp dried hibiscus petals\n• 1 tbsp chopped dried lemongrass\n• 2 cups boiling water\n• Fresh mint sprig",
         "Drink 1–2 glasses daily, chilled or warm. Keeps 48 hours in refrigerator.",
         "1. Steep hibiscus and lemongrass in covered boiling water for 10 minutes.\n2. Strain into a glass pitcher and chill.\n3. Serve over ice with fresh mint.",
         "Hibiscus gently supports lower blood pressure; consult a doctor if taking blood pressure drugs."),
        ("Ginger & Apple Cider Vinegar Morning Tonic", "fire_cider",
         "A simple pre-meal diluted botanical tonic supporting comfortable post-meal balance.",
         "• 1 tbsp raw unfiltered apple cider vinegar\n• 1/2 tsp freshly grated ginger\n• 1 cup warm filtered water\n• Pinch of Ceylon cinnamon",
         "Sip through a straw 10 minutes before a main meal. Prepare fresh.",
         "1. Stir apple cider vinegar, grated ginger, and cinnamon into warm water.\n2. Let steep 3 minutes and sip slowly.\n3. Rinse mouth with plain water afterward to protect tooth enamel.",
         "Always dilute apple cider vinegar in water; never drink straight."),
        ("Bitter Melon & Cinnamon Traditional Tea", "cinnamon",
         "A traditional Asian botanical infusion brewed from dried bitter melon slices and aromatic bark.",
         "• 3 dried bitter melon slices\n• 1 Ceylon cinnamon stick\n• 1.5 cups boiling water\n• Slice of fresh ginger",
         "Drink 1 small cup after meals. Store dried slices in an airtight jar.",
         "1. Steep dried bitter melon, cinnamon, and ginger in covered boiling water for 10 minutes.\n2. Strain cleanly into a cup.\n3. Sip warm.",
         "Avoid bitter melon during pregnancy and consult a physician if taking glucose-lowering medication."),
        ("Nettle & Spearmint Afternoon Mineral Tea", "nettle",
         "A clean, unsweetened green herbal infusion supplying trace minerals for steady afternoon energy.",
         "• 1 tbsp dried stinging nettle leaf\n• 1 tbsp dried spearmint leaves\n• 1.5 cups boiling water\n• Twist of lime peel",
         "Enjoy 1–2 cups daily. Dried leaves keep 12 months in dark glass.",
         "1. Steep nettle and spearmint in covered boiling water for 10 minutes.\n2. Strain and add lime peel.\n3. Serve warm or over ice.",
         "Consult a healthcare provider if taking prescription diuretics or blood thinners.")
    ]),
    ("13", "HEALTHY AGING & VITALITY", [
        ("Gotu Kola & Rosemary Memory Infusion", "gotu_kola",
         "A revered Ayurvedic-Mediterranean brain tonic supporting mental sharpness and circulation.",
         "• 1 tbsp dried gotu kola herb\n• 1/2 tsp dried rosemary leaves\n• 1 tsp dried spearmint\n• 1.5 cups boiling water",
         "Drink 1 cup each morning for 4–6 weeks, followed by a 1-week rest. Keeps 12 months dried.",
         "1. Combine gotu kola, rosemary, and spearmint in a covered teapot.\n2. Pour boiling water over herbs and steep 10 minutes.\n3. Strain and enjoy warm.",
         "Avoid gotu kola during pregnancy, nursing, or if managing liver conditions."),
        ("Ginkgo & Holy Basil Clarity Tincture", "ginkgo",
         "A golden autumn-leaf extract paired with Tulsi to support microcirculation and focus.",
         "• 1/2 cup dried ginkgo biloba leaves\n• 1/4 cup dried holy basil leaves\n• 1.5 cups 45% vodka\n• Amber dropper bottle",
         "Take 25 drops in water twice daily. Shelf life: 3 years in cool dark storage.",
         "1. Place dried ginkgo and Tulsi leaves in a pint glass jar and cover with vodka.\n2. Seal tightly and macerate 4 weeks, shaking every few days.\n3. Strain cleanly and bottle.",
         "Consult a doctor before using ginkgo if taking blood thinners, aspirin, or before surgery."),
        ("Astragalus, Goji & Jujube Longevity Soup Base", "astragalus",
         "A nourishing traditional East Asian root-and-berry broth simmered for deep vitality.",
         "• 4 slices dried astragalus root\n• 2 tbsp organic goji berries\n• 3 dried red jujube dates, pitted\n• 4 cups water or vegetable stock",
         "Sip 1 warm bowl weekly as a restorative tonic. Keeps 4 days refrigerated.",
         "1. Simmer astragalus, goji berries, and jujube dates in covered stock for 30 minutes.\n2. Remove fibrous astragalus slices before serving.\n3. Enjoy berries, dates, and warm broth.",
         "Avoid goji berries if taking warfarin (blood thinners); pause astragalus during acute fever."),
        ("Oatstraw, Nettle & Red Clover Bone Tea", "red_clover",
         "A deeply mineralizing botanical infusion supporting structural strength and vitality.",
         "• 2 tbsp dried milky oatstraw\n• 1 tbsp dried stinging nettle leaf\n• 1 tbsp dried red clover blossoms\n• 1 quart boiling water",
         "Drink 1–2 cups daily. Refrigerate unused infusion and finish within 36 hours.",
         "1. Place herbs in a quart mason jar and fill with boiling water.\n2. Cap securely and steep for 4 hours.\n3. Strain thoroughly, squeezing herbs, and chill.",
         "Consult a physician before using red clover if you have hormone-sensitive conditions or take blood thinners.")
    ], [
        ("Rosehip, Hawthorn & Rooibos Antioxidant Brew", "rosehip",
         "A naturally caffeine-free red infusion rich in polyphenols for daily cellular protection.",
         "• 1 tbsp crushed dried rosehips\n• 1 tbsp dried hawthorn berries\n• 1 tsp organic red rooibos\n• 2 cups boiling water",
         "Drink 1–2 cups daily. Dried blend stores well for 12 months.",
         "1. Simmer rosehips and hawthorn berries in covered water for 10 minutes.\n2. Remove from heat, add rooibos, and steep 6 minutes.\n3. Strain through fine paper filter and serve.",
         "Strain rosehips through fine filter to remove tiny seed hairs."),
        ("Schisandra & Ashwagandha Evening Tonic", "schisandra",
         "A restorative adaptogenic duo supporting deep rest and daytime resilience.",
         "• 1 tsp dried schisandra berries\n• 1 tsp chopped ashwagandha root\n• 1/2 tsp cinnamon chips\n• 1.5 cups water",
         "Drink 1 warm cup in the late afternoon. Keeps 24 hours refrigerated.",
         "1. Simmer schisandra, ashwagandha, and cinnamon in covered water for 15 minutes.\n2. Strain into a mug and add a drop of raw honey if desired.\n3. Sip slowly.",
         "Avoid during pregnancy; consult a healthcare practitioner if managing thyroid or autoimmune conditions."),
        ("Sage & Lemon Balm Cognitive Calm Tea", "lemon_balm",
         "An aromatic garden herb blend shown in traditional practice to support calm recall.",
         "• 1 tbsp dried lemon balm leaves\n• 1 tsp dried garden sage leaves\n• 1.5 cups boiling water\n• Slice of fresh lemon",
         "Enjoy 1 cup mid-morning. Dried garden herbs keep 12 months in airtight jars.",
         "1. Steep lemon balm and sage in covered boiling water for 7 minutes.\n2. Strain into a mug and garnish with lemon.\n3. Sip warm.",
         "Use moderate culinary amounts of sage; avoid high doses if pregnant or nursing."),
        ("Turmeric & Black Pepper Golden Milk", "turmeric",
         "A comforting evening tonic supporting joint ease and restful recovery.",
         "• 1/2 tsp organic turmeric powder\n• 1 cup warm almond or coconut milk\n• 1/4 tsp ginger & cinnamon\n• Pinch of black pepper + 1 tsp honey",
         "Drink 1 warm cup nightly. Prepare fresh.",
         "1. Whisk all spices into milk in a small saucepan over low heat for 5 minutes.\n2. Pour into a mug and stir in raw honey.\n3. Enjoy warm.",
         "Consult a doctor if taking blood thinners or gallbladder medications.")
    ]),
    ("14", "TRADITIONAL HERBAL FIRST AID", [
        ("Plantain & Yarrow Field Poultice", "plantain",
         "A classic outdoor herbal compress used to soothe minor insect bites, stings, and scrapes.",
         "• 2 tbsp dried plantain leaves\n• 1 tbsp dried yarrow leaf & flower\n• 1/2 cup boiling water\n• Sterile gauze pad",
         "Apply cooled herbal poultice externally for 15 minutes. For minor intact/superficial skin only.",
         "1. Pour just enough boiling water over plantain and yarrow to moisten into a mash.\n2. Cool to lukewarm, wrap in sterile gauze, and press gently over bite or sting.\n3. Rinse area cleanly afterward.",
         "Wash minor scrapes with clean water first. Seek medical care for deep wounds, animal bites, or signs of infection."),
        ("Lavender & Aloe Cooling Sun-Care Gel", "lavender",
         "A soothing, hydrating botanical gel applied after wind or sun exposure.",
         "• 1/2 cup pure organic aloe vera gel\n• 1 tbsp strong chilled chamomile tea\n• 6 drops pure lavender essential oil\n• Clean 4 oz glass jar",
         "Smooth gently onto sun-warmed skin. Refrigerate and use within 3 weeks.",
         "1. Whisk pure aloe vera gel and chilled chamomile tea together in a clean bowl.\n2. Add lavender essential oil and blend until smooth.\n3. Store in a sterilized glass jar in the refrigerator.",
         "External use only. Seek medical attention for severe blistering sunburns."),
        ("Calendula & Honey Minor Scrape Wash", "calendula",
         "A gentle, cleansing herbal infusion used to rinse minor surface abrasions.",
         "• 1 tbsp dried calendula blossoms\n• 1/2 tsp fine sea salt\n• 1 cup boiling distilled water\n• Sterile cotton gauze",
         "Cool completely before rinsing minor surface scrapes. Prepare fresh each time.",
         "1. Steep calendula blossoms in covered boiling distilled water for 15 minutes.\n2. Strain through sterile filter and dissolve sea salt.\n3. Cool to room temperature before applying with clean gauze.",
         "Never apply sealed salves over dirty wounds; clean thoroughly first and seek medical care if deep."),
        ("Peppermint & Lavender Temple Roll-On", "peppermint",
         "A portable botanical oil roll-on for cooling tension across temples and forehead.",
         "• 10 ml fractionated coconut or jojoba oil\n• 4 drops peppermint essential oil\n• 4 drops lavender essential oil\n• 10 ml glass roller bottle",
         "Roll lightly onto temples and back of neck as needed. Shelf life: 12 months.",
         "1. Add peppermint and lavender essential oils to a clean 10 ml glass roller bottle.\n2. Fill remainder with jojoba or fractionated coconut oil.\n3. Snap on rollerball, cap tightly, and invert gently to mix.",
         "Keep well away from eyes and mucous membranes. Wash hands after touching temples.")
    ], [
        ("Ginger & Peppermint Travel Comfort Drops", "ginger",
         "A pocket-sized botanical tincture for motion discomfort during road or sea travel.",
         "• 1/3 cup dried ginger root\n• 1/4 cup dried peppermint leaf\n• 1 cup 45% vodka\n• 1 oz amber dropper bottle",
         "Take 15–20 drops in water 20 minutes before travel. Shelf life: 3 years.",
         "1. Macerate dried ginger and peppermint in vodka inside a sealed jar for 3 weeks.\n2. Strain cleanly through unbleached filter.\n3. Transfer to a travel-sized 1 oz amber dropper bottle.",
         "Consult a healthcare provider before use during pregnancy."),
        ("Clove & Chamomile Temporary Tooth Comfort Oil", "clove",
         "A traditional diluted aromatic oil dabbed carefully near a sensitive tooth until dental care.",
         "• 1 tbsp organic olive oil\n• 2 drops pure clove bud essential oil\n• 1 drop chamomile essential oil\n• Clean cotton swab",
         "Dab tiny amount onto affected tooth/gum with cotton swab. Temporary comfort only.",
         "1. Blend olive oil with clove and chamomile essential oils in a small dark vial.\n2. Dip a clean cotton swab into the diluted oil.\n3. Apply carefully to the sensitive area without swallowing excess.",
         "Always dilute clove essential oil heavily—undiluted clove oil can irritate gums. See a dentist promptly."),
        ("Witch Hazel & Calendula Bug-Bite Splash", "witch_hazel",
         "A cooling, astringent botanical liquid that calms summer mosquito and gnat bites.",
         "• 1/2 cup witch hazel extract\n• 2 tbsp dried calendula petals\n• 5 drops tea tree essential oil\n• 4 oz amber glass bottle",
         "Dab onto bites with a cotton pad as needed. Shelf life: 12 months.",
         "1. Infuse calendula petals in witch hazel inside a sealed jar for 2 weeks.\n2. Strain cleanly and stir in tea tree essential oil.\n3. Bottle in dark glass and label clearly.",
         "For external use only; keep out of reach of children."),
        ("Chamomile & Fennel Calm-Down Travel Tea", "fennel",
         "Individually packed tea bags prepared at home for calm digestion and rest while traveling.",
         "• 2 tbsp dried chamomile blossoms\n• 1 tbsp crushed fennel seeds\n• 1 tbsp dried lemon balm\n• Unbleached drawstring tea bags",
         "Steep 1 bag in hot water for 8 minutes wherever you travel. Dry bags keep 6 months.",
         "1. Mix dried chamomile, fennel, and lemon balm evenly in a bowl.\n2. Spoon 1.5 tsp into each unbleached drawstring tea bag and pull tight.\n3. Store bags in a sealed travel tin.",
         "Avoid chamomile if allergic to plants in the Asteraceae family.")
    ])
]

def draw_herb_icon(c, kind, cx, cy, scale=1.0, color_mode=True):
    c.saveState()
    stem_col = colors.Color(68/255, 108/255, 76/255) if color_mode else INK
    petal_col = colors.Color(212/255, 152/255, 72/255) if color_mode else MUTED_INK
    berry_col = colors.Color(128/255, 48/255, 68/255) if color_mode else INK
    leaf_fill = colors.Color(178/255, 206/255, 182/255) if color_mode else colors.Color(232/255, 232/255, 232/255)

    c.setStrokeColor(stem_col)
    c.setLineWidth(1.1 * scale)
    c.line(cx, cy - 18 * scale, cx, cy + 14 * scale)

    if kind in ("chamomile", "calendula", "arnica", "echinacea", "yarrow", "goldenrod"):
        c.setFillColor(petal_col)
        for ang in range(0, 360, 30):
            rad = math.radians(ang)
            px = cx + math.cos(rad) * 9 * scale
            py = cy + 12 * scale + math.sin(rad) * 9 * scale
            c.circle(px, py, 2.5 * scale, fill=1, stroke=0)
        c.setFillColor(stem_col)
        c.circle(cx, cy + 12 * scale, 4.2 * scale, fill=1, stroke=0)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 13 * scale, cy - 8 * scale, cx - 1 * scale, cy - 2 * scale, fill=1, stroke=1)
        c.ellipse(cx + 1 * scale, cy - 12 * scale, cx + 13 * scale, cy - 6 * scale, fill=1, stroke=1)

    elif kind in ("elderberry", "hawthorn", "vitex", "schisandra", "rosehip", "saw_palmetto"):
        c.setFillColor(berry_col)
        offsets = [(-7, 10), (7, 10), (-10, 2), (0, 4), (10, 2), (-5, -5), (5, -5), (0, -11)]
        for ox, oy in offsets:
            c.circle(cx + ox * scale, cy + oy * scale, 3.3 * scale, fill=1, stroke=0)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 15 * scale, cy + 11 * scale, cx - 3 * scale, cy + 16 * scale, fill=1, stroke=1)
        c.ellipse(cx + 3 * scale, cy + 11 * scale, cx + 15 * scale, cy + 16 * scale, fill=1, stroke=1)

    elif kind in ("ginger", "turmeric", "valerian", "ashwagandha", "dandelion", "burdock", "marshmallow", "eleuthero", "astragalus"):
        c.setFillColor(colors.Color(206/255, 174/255, 124/255) if color_mode else leaf_fill)
        c.roundRect(cx - 12 * scale, cy - 6 * scale, 24 * scale, 10 * scale, 4 * scale, fill=1, stroke=1)
        c.roundRect(cx - 6 * scale, cy - 14 * scale, 9 * scale, 12 * scale, 3 * scale, fill=1, stroke=1)
        c.roundRect(cx + 3 * scale, cy - 12 * scale, 9 * scale, 10 * scale, 3 * scale, fill=1, stroke=1)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 10 * scale, cy + 6 * scale, cx - 1 * scale, cy + 16 * scale, fill=1, stroke=1)
        c.ellipse(cx + 1 * scale, cy + 6 * scale, cx + 10 * scale, cy + 16 * scale, fill=1, stroke=1)

    else:
        c.setFillColor(leaf_fill)
        for dy in (-10, -1, 8):
            c.ellipse(cx - 14 * scale, cy + (dy - 3) * scale, cx - 1 * scale, cy + (dy + 3) * scale, fill=1, stroke=1)
            c.ellipse(cx + 1 * scale, cy + (dy - 3) * scale, cx + 14 * scale, cy + (dy + 3) * scale, fill=1, stroke=1)
        c.setFillColor(petal_col)
        c.circle(cx, cy + 15 * scale, 3.2 * scale, fill=1, stroke=0)

    c.restoreState()

def draw_apothecary_tools_art(c, cx, cy):
    c.saveState()
    c.setFillColor(colors.Color(225/255, 228/255, 226/255))
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.2)
    c.roundRect(cx - 2.6 * inch, cy - 0.1 * inch, 1.15 * inch, 0.85 * inch, 6, fill=1, stroke=1)
    c.setFillColor(SAGE_BG)
    c.rect(cx - 2.35 * inch, cy + 0.02 * inch, 0.65 * inch, 0.22 * inch, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(cx - 2.02 * inch, cy + 0.09 * inch, "0.00 g")
    c.setFont("Helvetica-Bold", 7.5)
    c.drawCentredString(cx - 2.02 * inch, cy - 0.28 * inch, "DIGITAL SCALE")

    c.setFillColor(colors.Color(214/255, 210/255, 200/255))
    c.wedge(cx - 1.1 * inch, cy - 0.15 * inch, cx + 0.1 * inch, cy + 0.85 * inch, 180, 180, fill=1, stroke=1)
    c.setLineWidth(3.5)
    c.line(cx - 0.35 * inch, cy + 0.32 * inch, cx + 0.05 * inch, cy + 0.78 * inch)
    c.setLineWidth(1.2)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(cx - 0.50 * inch, cy - 0.28 * inch, "MORTAR & PESTLE")

    for idx, bx in enumerate([cx + 0.55 * inch, cx + 1.00 * inch, cx + 1.45 * inch]):
        bh = 0.65 * inch if idx != 1 else 0.78 * inch
        c.setFillColor(colors.Color(156/255, 92/255, 42/255))
        c.roundRect(bx, cy - 0.1 * inch, 0.32 * inch, bh, 3, fill=1, stroke=1)
        c.setFillColor(INK)
        c.rect(bx + 0.08 * inch, cy - 0.1 * inch + bh, 0.16 * inch, 0.16 * inch, fill=1, stroke=0)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(cx + 1.15 * inch, cy - 0.28 * inch, "AMBER GLASS BOTTLES")

    jx = cx + 2.05 * inch
    c.setFillColor(SAGE_BG)
    c.roundRect(jx, cy - 0.1 * inch, 0.65 * inch, 0.82 * inch, 5, fill=1, stroke=1)
    c.setFillColor(GOLD_MUTED)
    c.rect(jx + 0.05 * inch, cy + 0.72 * inch, 0.55 * inch, 0.14 * inch, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(jx + 0.32 * inch, cy - 0.28 * inch, "AIRTIGHT JARS")
    c.restoreState()

def draw_page_chrome(c, W, H, page_num, header_label):
    c.saveState()
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(SAGE_BORDER)
    c.setLineWidth(0.7)
    c.line(0.55 * inch, H - 0.55 * inch, W - 0.55 * inch, H - 0.55 * inch)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawString(0.55 * inch, H - 0.46 * inch, "THE HOME APOTHECARY & HERBAL REMEDIES HANDBOOK")
    c.drawRightString(W - 0.55 * inch, H - 0.46 * inch, header_label)

    c.line(0.55 * inch, 0.52 * inch, W - 0.55 * inch, 0.52 * inch)
    c.setFont("Times-Roman", 8.5)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 0.35 * inch, f"— {page_num} —")
    c.restoreState()

def draw_wrapped_block(c, text, x, y, max_w, font="Times-Roman", size=8.0, leading=10.2, color=INK, max_lines=8):
    c.saveState()
    c.setFillColor(color)
    c.setFont(font, size)
    lines = []
    for para in text.split("\n"):
        lines.extend(simpleSplit(para, font, size, max_w))
    for ln in lines[:max_lines]:
        c.drawString(x, y, ln)
        y -= leading
    c.restoreState()
    return y

def build_interior(pdf_path):
    W, H = 8.5 * inch, 11.0 * inch
    c = canvas.Canvas(pdf_path, pagesize=(W, H))
    c.setTitle("The Home Apothecary & Herbal Remedies Handbook")
    c.setAuthor("Md Moinul Islam")

    # Page 1: Title Page
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.8)
    c.rect(0.65 * inch, 0.65 * inch, W - 1.30 * inch, H - 1.30 * inch)
    c.setLineWidth(0.6)
    c.rect(0.75 * inch, 0.75 * inch, W - 1.50 * inch, H - 1.50 * inch)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(W / 2, 9.25 * inch, "ILLUSTRATED BOTANICAL MATERIA MEDICA & FORMULARY")
    c.setFont("Times-Bold", 30)
    c.drawCentredString(W / 2, 8.45 * inch, "THE HOME APOTHECARY")
    c.drawCentredString(W / 2, 7.98 * inch, "& HERBAL REMEDIES HANDBOOK")
    c.setFont("Times-Italic", 12.5)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 7.45 * inch, "A Practical Guide to Preparing Teas, Tinctures, Syrups, Salves & Botanical Formulations at Home")

    draw_herb_icon(c, "chamomile", W / 2 - 1.4 * inch, 5.45 * inch, scale=2.2)
    draw_herb_icon(c, "elderberry", W / 2, 5.45 * inch, scale=2.2)
    draw_herb_icon(c, "rosemary", W / 2 + 1.4 * inch, 5.45 * inch, scale=2.2)

    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 14)
    c.drawCentredString(W / 2, 2.35 * inch, "Md Moinul Islam")
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 2.05 * inch, "B O T A N I C A L   W E L L N E S S   E D I T I O N")
    c.showPage()

    # Page 2: Copyright & Educational Disclaimer
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Times-Bold", 11)
    c.drawString(0.85 * inch, 5.20 * inch, "THE HOME APOTHECARY & HERBAL REMEDIES HANDBOOK")
    c.setFont("Times-Roman", 9.5)
    copy_lines = [
        "Copyright © 2026 Md Moinul Islam. All Rights Reserved.",
        "No part of this publication may be reproduced, stored in a retrieval system, or transmitted in any form",
        "without prior written permission of the author.",
        "",
        "EDUCATIONAL & SAFETY DISCLAIMER:",
        "The herbal preparations, historical traditions, and botanical profiles presented in this handbook are provided",
        "strictly for educational and informational purposes. They are not intended to diagnose, treat, cure, or prevent",
        "any medical condition, nor should they replace professional medical advice. Always consult a qualified",
        "healthcare practitioner before using herbs, especially if pregnant, nursing, taking medications, or managing",
        "a medical condition.",
        "",
        "First Illustrated Edition • Printed in the United States of America"
    ]
    cy = 4.90 * inch
    for line in copy_lines:
        c.drawString(0.85 * inch, cy, line)
        cy -= 0.22 * inch
    c.showPage()

    # Page 3: Welcome & Important Health Notice
    draw_page_chrome(c, W, H, 3, "WELCOME & SAFETY")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "WELCOME TO THE HOME APOTHECARY")
    c.setLineWidth(1.0)
    c.setStrokeColor(SAGE_DARK)
    c.line(2.2 * inch, 9.68 * inch, W - 2.2 * inch, 9.68 * inch)

    welcome_paras = [
        "For generations, households around the world relied on kitchen herbs, garden blossoms, roots, and berries to craft simple, comforting remedies. Teas, infused honeys, tinctures, syrups, and botanical salves formed the heart of everyday self-care.",
        "This handbook brings traditional herbal wisdom together in a clear, structured, and easy-to-navigate format. Across 14 core areas of wellness, you will find 112 practical formulations—each organized with exact measurements, step-by-step preparation methods, storage timelines, and dedicated safety guidance.",
        "Explore these pages at your own pace. Begin with familiar culinary herbs like chamomile, peppermint, ginger, and thyme, and build confidence in the timeless craft of home herbal preparation."
    ]
    wy = 9.32 * inch
    for wp in welcome_paras:
        wy = draw_wrapped_block(c, wp, 0.75 * inch, wy, W - 1.50 * inch, font="Times-Roman", size=10.5, leading=15, max_lines=6) - 0.14 * inch

    box_top = wy - 0.15 * inch
    box_h = 4.35 * inch
    c.setFillColor(SAGE_BG)
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.2)
    c.roundRect(0.75 * inch, box_top - box_h, W - 1.50 * inch, box_h, 8, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(W / 2, box_top - 0.35 * inch, "•  IMPORTANT HEALTH & PREPARATION NOTICE  •")

    notices = [
        "• Individual Sensitivity: Every body responds uniquely to plants. Read every recipe and safety note completely before preparing or using any herbal formulation.",
        "• Medical Consultation: Consult a qualified healthcare provider before using herbs if you are pregnant, nursing, taking prescription medications, preparing for surgery, or caring for children or older adults.",
        "• Honey Precaution: Never give raw honey or honey-containing syrups to infants under 12 months of age.",
        "• Food-Grade Ingredients Only: For internal tinctures, oxymels, and glycerites, use strictly food-grade alcohol, raw apple cider vinegar, and vegetable glycerin. Never ingest external salves or essential oils.",
        "• Start Gently: Introduce one single herb or mild tea at a time to observe how your body responds. Discontinue immediately if any sensitivity occurs."
    ]
    ny = box_top - 0.72 * inch
    for nt in notices:
        ny = draw_wrapped_block(c, nt, 0.98 * inch, ny, W - 1.96 * inch, font="Times-Roman", size=10, leading=14.5, max_lines=4) - 0.16 * inch
    c.showPage()

    # Page 4: How to Use This Book
    draw_page_chrome(c, W, H, 4, "HOW TO USE THIS HANDBOOK")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "HOW TO USE THIS HANDBOOK")
    c.line(2.4 * inch, 9.68 * inch, W - 2.4 * inch, 9.68 * inch)

    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.75 * inch, 9.25 * inch, "FINDING THE RIGHT FORMULATION")
    steps_intro = [
        "1. Select the wellness category from the Master Index that aligns with your goal.",
        "2. Review the 8 structured recipe cards within that section to compare herbs and preparation styles.",
        "3. Check the Ingredients and Storage column to confirm shelf life and batch yield.",
        "4. Always read the green Safety & Practical Note bar at the bottom of the card before beginning."
    ]
    sy = 9.00 * inch
    for st in steps_intro:
        c.setFillColor(INK)
        c.setFont("Times-Roman", 10)
        c.drawString(0.85 * inch, sy, st)
        sy -= 0.24 * inch

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.75 * inch, sy - 0.18 * inch, "ANATOMY OF EVERY RECIPE CARD")
    ty = sy - 0.35 * inch
    rows_info = [
        ("Botanical Profile", "Traditional herbal context, plant energetics, and historical preparation purpose."),
        ("Ingredients", "Exact dried or fresh herb weights, liquid volumes, and menstruum ratios."),
        ("Instructions", "Clear 3-step method for steeping, simmering, macerating, straining, and bottling."),
        ("Recommended Use", "Practical serving size, frequency, and optimal storage vessel & shelf life."),
        ("Safety & Notes", "Dedicated contraindications, allergy alerts, and practical apothecary tips.")
    ]
    for label, desc in rows_info:
        c.setFillColor(SAGE_BG)
        c.setStrokeColor(SAGE_BORDER)
        c.rect(0.75 * inch, ty - 0.56 * inch, 1.85 * inch, 0.56 * inch, fill=1, stroke=1)
        c.setFillColor(CREAM_PAPER)
        c.rect(2.60 * inch, ty - 0.56 * inch, W - 3.35 * inch, 0.56 * inch, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(0.88 * inch, ty - 0.33 * inch, label)
        draw_wrapped_block(c, desc, 2.75 * inch, ty - 0.24 * inch, W - 3.65 * inch, font="Times-Roman", size=9.8, leading=13, max_lines=2)
        ty -= 0.56 * inch

    by_box = ty - 0.35 * inch
    c.setFillColor(SAGE_BG)
    c.setStrokeColor(SAGE_DARK)
    c.roundRect(0.75 * inch, by_box - 1.45 * inch, W - 1.50 * inch, 1.45 * inch, 6, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.95 * inch, by_box - 0.30 * inch, "BEFORE YOU BEGIN: GOLDEN APOTHECARY HABITS")
    draw_wrapped_block(
        c,
        "Sanitize glass jars and utensils thoroughly before making syrups, oils, or tinctures. Always label every bottle with the herb name, menstruum used, and preparation date so your home apothecary stays safe and organized.",
        0.95 * inch, by_box - 0.58 * inch, W - 1.90 * inch, font="Times-Roman", size=10, leading=14.5, max_lines=4
    )
    c.showPage()

    # Page 5: Getting Started & Essential Apothecary Tools
    draw_page_chrome(c, W, H, 5, "APOTHECARY ESSENTIALS")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "GETTING STARTED WITH HOME HERBALISM")
    c.line(1.9 * inch, 9.68 * inch, W - 1.9 * inch, 9.68 * inch)

    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, 9.25 * inch, "ESSENTIAL HOME APOTHECARY TOOLS")
    draw_wrapped_block(
        c,
        "You do not need an elaborate laboratory to craft potent herbal preparations. A few dedicated kitchen and apothecary tools ensure accurate ratios, clean extraction, and long shelf stability.",
        0.75 * inch, 9.00 * inch, W - 1.50 * inch, font="Times-Roman", size=10, leading=14, max_lines=3
    )

    draw_apothecary_tools_art(c, W / 2, 7.65 * inch)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, 6.95 * inch, "CORE HERBAL PREPARATION METHODS AT A GLANCE")
    methods = [
        ("Infusion (Herbal Tea)", "Steeping delicate leaves and blossoms in covered hot water for 7–15 minutes to capture volatile aromatics."),
        ("Decoction", "Simmering tough roots, barks, seeds, and berries gently in covered water for 15–30 minutes."),
        ("Tincture", "Macerating herbs in 40%–50% food-grade alcohol for 3–6 weeks for a concentrated, 3-year shelf-stable extract."),
        ("Oxymel & Syrup", "Combining herbal decoctions or vinegars with raw honey for soothing, palatable seasonal tonics."),
        ("Infused Oil & Salve", "Extracting fat-soluble plant compounds into olive or jojoba oil, then thickening with beeswax into balms.")
    ]
    my = 6.68 * inch
    for m_title, m_desc in methods:
        c.setFillColor(SAGE_CARD)
        c.setStrokeColor(SAGE_BORDER)
        c.roundRect(0.75 * inch, my - 0.52 * inch, W - 1.50 * inch, 0.52 * inch, 4, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(0.90 * inch, my - 0.22 * inch, m_title + ":")
        draw_wrapped_block(c, m_desc, 2.35 * inch, my - 0.22 * inch, W - 3.25 * inch, font="Times-Roman", size=9.3, leading=12.5, max_lines=2)
        my -= 0.62 * inch

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, my - 0.15 * inch, "SOURCING & STORING QUALITY HERBS")
    draw_wrapped_block(
        c,
        "• Choose vibrant, aromatic dried herbs—faded color or dusty aroma indicates lost potency.\n• Store dried botanicals in airtight amber or clear glass jars inside a cool, dark pantry away from stove heat.\n• Whole roots, seeds, and berries stay potent up to 18 months; delicate leaves and flowers keep best for 12 months.",
        0.75 * inch, my - 0.40 * inch, W - 1.50 * inch, font="Times-Roman", size=9.8, leading=14, max_lines=6
    )
    c.showPage()

    # Pages 6-7: Master Index of All 14 Wellness Areas & 112 Recipes
    for idx_page in range(2):
        pnum = 6 + idx_page
        draw_page_chrome(c, W, H, pnum, "MASTER RECIPE INDEX")
        c.setFillColor(SAGE_DARK)
        c.setFont("Times-Bold", 16)
        c.drawCentredString(W / 2, 9.95 * inch, "INSIDE THE HANDBOOK — MASTER INDEX")
        c.line(2.0 * inch, 9.80 * inch, W - 2.0 * inch, 9.80 * inch)

        slice_areas = WELLNESS_AREAS[idx_page * 7 : (idx_page + 1) * 7]
        iy = 9.48 * inch
        col_w = (W - 1.35 * inch) / 2
        for a_idx, (num_str, area_name, page1_recs, page2_recs) in enumerate(slice_areas):
            col = a_idx % 2
            if col == 0 and a_idx > 0:
                iy -= 2.35 * inch
            ix = 0.55 * inch + col * (col_w + 0.25 * inch)
            base_pg = 8 + (int(num_str) - 1) * 2

            c.setFillColor(SAGE_DARK)
            c.rect(ix, iy - 0.22 * inch, col_w, 0.22 * inch, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 7.8)
            c.drawString(ix + 0.08 * inch, iy - 0.15 * inch, f"AREA {num_str}: {area_name}")

            ry = iy - 0.38 * inch
            all_8 = [(r[0], base_pg) for r in page1_recs] + [(r[0], base_pg + 1) for r in page2_recs]
            for r_title, r_pg in all_8:
                c.setFillColor(INK)
                c.setFont("Times-Roman", 8.2)
                short_t = r_title if len(r_title) <= 38 else r_title[:36] + "…"
                c.drawString(ix + 0.06 * inch, ry, short_t)
                c.setFillColor(MUTED_INK)
                c.drawRightString(ix + col_w - 0.06 * inch, ry, f"p. {r_pg}")
                ry -= 0.22 * inch
        c.showPage()

    # Pages 8-35: 14 Wellness Areas x 2 Pages Each = 28 Pages (112 Structured 4-Row Recipe Cards)
    page_num = 8
    margin_x = 0.52 * inch
    card_w = W - 2 * margin_x
    card_h = 2.24 * inch
    gap_y = 0.12 * inch

    for num_str, area_name, p1_recs, p2_recs in WELLNESS_AREAS:
        for sub_idx, recs_four in enumerate([p1_recs, p2_recs]):
            draw_page_chrome(c, W, H, page_num, f"AREA {num_str} • {area_name}")
            c.setFillColor(SAGE_DARK)
            c.roundRect(margin_x, H - 0.94 * inch, card_w, 0.28 * inch, 4, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 9)
            c.drawString(margin_x + 0.14 * inch, H - 0.84 * inch, f"WELLNESS AREA {num_str}: {area_name}")
            c.setFont("Times-Italic", 8.5)
            c.drawRightString(W - margin_x - 0.14 * inch, H - 0.84 * inch, f"Formulations {sub_idx*4 + 1}–{sub_idx*4 + 4} of 8")

            top_y = H - 1.04 * inch
            for r_i, (r_title, r_icon, r_intro, r_ing, r_use, r_inst, r_safe) in enumerate(recs_four):
                cy_top = top_y - r_i * (card_h + gap_y)
                cy_bot = cy_top - card_h

                c.setFillColor(colors.white)
                c.setStrokeColor(SAGE_BORDER)
                c.setLineWidth(0.9)
                c.roundRect(margin_x, cy_bot, card_w, card_h, 5, fill=1, stroke=1)

                safe_h = 0.34 * inch
                c.setFillColor(SAGE_BG)
                c.rect(margin_x + 1, cy_bot + 1, card_w - 2, safe_h, fill=1, stroke=0)
                c.setStrokeColor(SAGE_BORDER)
                c.line(margin_x, cy_bot + safe_h, margin_x + card_w, cy_bot + safe_h)
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 6.8)
                c.drawString(margin_x + 0.10 * inch, cy_bot + safe_h - 0.12 * inch, "SAFETY & NOTE:")
                draw_wrapped_block(c, r_safe, margin_x + 0.96 * inch, cy_bot + safe_h - 0.12 * inch,
                                   card_w - 1.08 * inch, font="Times-Italic", size=7.2, leading=9.0, color=INK, max_lines=2)

                body_top = cy_top
                body_bot = cy_bot + safe_h
                c1_w = 2.25 * inch
                c2_w = 2.45 * inch
                c3_w = card_w - c1_w - c2_w

                c.setStrokeColor(SAGE_BORDER)
                c.line(margin_x + c1_w, body_bot, margin_x + c1_w, body_top)
                c.line(margin_x + c1_w + c2_w, body_bot, margin_x + c1_w + c2_w, body_top)

                rec_num = (int(num_str) - 1) * 8 + sub_idx * 4 + r_i + 1
                c.setFillColor(SAGE_DARK)
                c.circle(margin_x + 0.20 * inch, body_top - 0.20 * inch, 0.11 * inch, fill=1, stroke=0)
                c.setFillColor(colors.white)
                c.setFont("Helvetica-Bold", 6.5)
                c.drawCentredString(margin_x + 0.20 * inch, body_top - 0.23 * inch, f"{rec_num:03d}")

                c.setFillColor(SAGE_DARK)
                draw_wrapped_block(c, r_title, margin_x + 0.36 * inch, body_top - 0.16 * inch,
                                   c1_w - 0.44 * inch, font="Times-Bold", size=8.4, leading=9.8, color=SAGE_DARK, max_lines=2)

                draw_herb_icon(c, r_icon, margin_x + 0.42 * inch, body_bot + 0.62 * inch, scale=0.95)
                draw_wrapped_block(c, r_intro, margin_x + 0.84 * inch, body_top - 0.46 * inch,
                                   c1_w - 0.92 * inch, font="Times-Roman", size=7.3, leading=9.3, color=INK, max_lines=9)

                x2 = margin_x + c1_w + 0.10 * inch
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x2, body_top - 0.15 * inch, "INGREDIENTS:")
                y_after_ing = draw_wrapped_block(c, r_ing, x2, body_top - 0.27 * inch,
                                                 c2_w - 0.18 * inch, font="Times-Roman", size=7.3, leading=9.2, color=INK, max_lines=5)
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x2, y_after_ing - 0.04 * inch, "USE & SHELF LIFE:")
                draw_wrapped_block(c, r_use, x2, y_after_ing - 0.16 * inch,
                                   c2_w - 0.18 * inch, font="Times-Roman", size=7.2, leading=9.1, color=INK, max_lines=4)

                x3 = margin_x + c1_w + c2_w + 0.10 * inch
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x3, body_top - 0.15 * inch, "PREPARATION INSTRUCTIONS:")
                draw_wrapped_block(c, r_inst, x3, body_top - 0.28 * inch,
                                   c3_w - 0.18 * inch, font="Times-Roman", size=7.3, leading=9.5, color=INK, max_lines=10)

            c.showPage()
            page_num += 1

    # Pages 36-37: Quick-Reference Herbal Materia Medica Chart
    herbs_ref = [
        ("Chamomile", "Matricaria chamomilla", "Flowers", "Calming, digestive, soothing", "Tea, compress, salve", "Avoid if allergic to ragweed family"),
        ("Peppermint", "Mentha × piperita", "Leaves", "Cooling, carminative, clarifying", "Infusion, steam, roll-on", "May worsen severe acid reflux"),
        ("Ginger", "Zingiber officinale", "Rhizome", "Warming, circulatory, digestive", "Decoction, syrup, tonic", "Consult doctor if on blood thinners"),
        ("Elderberry", "Sambucus nigra", "Cooked Berries", "Seasonal immune & antioxidant", "Cooked syrup, oxymel", "Never eat raw berries or leaves"),
        ("Ashwagandha", "Withania somnifera", "Root", "Adaptogenic, grounding, restorative", "Warm milk tonic, tincture", "Avoid during pregnancy; check thyroid"),
        ("Lavender", "Lavandula angustifolia", "Flowering Buds", "Relaxing, aromatic, skin-soothing", "Tea, bath soak, skin gel", "Use essential oil externally diluted"),
        ("Echinacea", "Echinacea purpurea", "Root & Herb", "Short-term seasonal immune support", "Tincture, decoction", "Best for short 7–10 day cycles"),
        ("Nettle", "Urtica dioica", "Leaf & Root", "Mineral-rich nutritive, seasonal ease", "Long infusion, root tea", "Consult doctor if on diuretics"),
        ("Dandelion", "Taraxacum officinale", "Root & Leaf", "Bitter liver & gentle fluid balance", "Roasted root brew, leaf tea", "Avoid if bile ducts are blocked"),
        ("Calendula", "Calendula officinalis", "Blossoms", "Skin-comforting, gentle soothing", "Infused oil, salve, rinse", "Avoid if sensitive to Asteraceae"),
        ("Holy Basil (Tulsi)", "Ocimum tenuiflorum", "Leaves", "Adaptogenic clarity & mood balance", "Daily tea, tincture", "May mildly lower blood sugar"),
        ("Hawthorn", "Crataegus monogyna", "Berry, Leaf, Flower", "Traditional cardiovascular tonic", "Decoction, tincture", "Check with cardiologist if medicated"),
        ("Marshmallow", "Althaea officinalis", "Root & Leaf", "Demulcent, moistening, soothing", "Cold infusion, throat tea", "Space 1 hour from medications"),
        ("Lemon Balm", "Melissa officinalis", "Leaves", "Uplifting nervine, gentle calm", "Tea, glycerite, tincture", "Check with doctor if hypothyroid"),
        ("Turmeric", "Curcuma longa", "Rhizome", "Warming antioxidant & joint ease", "Golden paste, decoction", "Consult doctor if on anticoagulants"),
        ("Thyme", "Thymus vulgaris", "Aerial Herb", "Aromatic respiratory & throat care", "Steam inhalation, oxymel", "Use culinary doses during pregnancy"),
        ("Rosemary", "Salvia rosmarinus", "Needles", "Invigorating focus & scalp care", "Tea, hair rinse, steam", "Avoid high doses during pregnancy"),
        ("Valerian", "Valeriana officinalis", "Root", "Deep evening rest & relaxation", "Night elixir, tincture", "Avoid combining with sedatives")
    ]
    for q_idx in range(2):
        draw_page_chrome(c, W, H, page_num, "HERBAL QUICK-REFERENCE CHART")
        c.setFillColor(SAGE_DARK)
        c.setFont("Times-Bold", 16)
        c.drawCentredString(W / 2, 9.92 * inch, "QUICK-REFERENCE MATERIA MEDICA CHART")
        c.line(1.8 * inch, 9.76 * inch, W - 1.8 * inch, 9.76 * inch)

        headers = ["Common Name", "Botanical Name", "Part Used", "Primary Actions", "Preparations", "Safety Note"]
        col_xs = [0.55 * inch, 1.65 * inch, 3.05 * inch, 3.95 * inch, 5.45 * inch, 6.65 * inch]
        col_ws = [1.10 * inch, 1.40 * inch, 0.90 * inch, 1.50 * inch, 1.20 * inch, 1.30 * inch]

        y_tbl = 9.48 * inch
        c.setFillColor(SAGE_DARK)
        c.rect(0.55 * inch, y_tbl - 0.28 * inch, W - 1.10 * inch, 0.28 * inch, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7.5)
        for hx, hw, htxt in zip(col_xs, col_ws, headers):
            c.drawString(hx + 0.05 * inch, y_tbl - 0.18 * inch, htxt)

        y_tbl -= 0.28 * inch
        subset = herbs_ref[q_idx * 9 : (q_idx + 1) * 9]
        row_h = 0.88 * inch
        for r_idx, row_vals in enumerate(subset):
            bg = SAGE_CARD if r_idx % 2 == 0 else colors.white
            c.setFillColor(bg)
            c.setStrokeColor(SAGE_BORDER)
            c.rect(0.55 * inch, y_tbl - row_h, W - 1.10 * inch, row_h, fill=1, stroke=1)
            for cx_i, cw_i, val in zip(col_xs, col_ws, row_vals):
                fnt = "Times-Bold" if cx_i == col_xs[0] else ("Times-Italic" if cx_i == col_xs[1] else "Times-Roman")
                draw_wrapped_block(c, val, cx_i + 0.05 * inch, y_tbl - 0.18 * inch, cw_i - 0.10 * inch,
                                   font=fnt, size=7.8, leading=10.2, color=INK, max_lines=5)
            y_tbl -= row_h
        c.showPage()
        page_num += 1

    # Page 38: Personal Apothecary Formulation Journal
    draw_page_chrome(c, W, H, page_num, "APOTHECARY JOURNAL")
    c.setFillColor(SAGE_DARK)
