# Approximate nutrition per serving, from standard UK per-100g values (McCance & Widdowson-style
# typical values / typical supermarket labels). Raw weights. Rice / salt to taste excluded.
# per 100g: kcal, protein, carbs, sugars, fat, saturates, fibre, sodium_mg
F = {
 'oil':            (899, 0, 0, 0, 99.9, 14.0, 0, 0),
 'olive oil':      (899, 0, 0, 0, 99.9, 14.3, 0, 0),
 'onion':          (36, 1.2, 7.9, 5.6, 0.2, 0.0, 1.4, 3),
 'garlic':         (98, 7.9, 16.3, 1.6, 0.6, 0.1, 4.1, 4),
 'ginger':         (80, 1.8, 15.8, 1.7, 0.8, 0.2, 2.0, 13),
 'chilli':         (40, 1.9, 8.8, 5.3, 0.4, 0.0, 1.5, 9),
 'ground spices':  (330, 12.0, 40.0, 3.0, 12.0, 2.0, 25.0, 40),
 'cauliflower':    (34, 3.6, 3.0, 2.5, 0.9, 0.2, 1.8, 9),
 'tomato':         (18, 0.7, 3.1, 3.1, 0.3, 0.1, 1.0, 9),
 'tinned tomato':  (20, 1.0, 3.0, 3.0, 0.1, 0.0, 0.7, 13),
 'salt':           (0, 0, 0, 0, 0, 0, 0, 38758),
 'peas':           (66, 6.0, 9.7, 2.7, 0.9, 0.2, 5.1, 3),
 'raw prawns':     (70, 15.4, 0.0, 0.0, 0.8, 0.2, 0.0, 300),
 'natural yoghurt':(79, 5.7, 7.8, 7.8, 3.0, 1.9, 0, 80),
 'vinegar':        (22, 0, 0.6, 0, 0, 0, 0, 20),
 'dried pasta':    (352, 12.0, 71.0, 3.0, 1.5, 0.3, 3.0, 5),
 'chicken thigh':  (128, 19.5, 0, 0, 5.5, 1.5, 0, 90),
 'spinach':        (25, 2.8, 1.6, 1.5, 0.8, 0.1, 2.1, 140),
 'double cream':   (467, 1.6, 1.7, 1.7, 50.5, 31.6, 0, 37),
 'parmesan':       (415, 36.0, 0, 0, 29.7, 19.3, 0, 600),
 'beef mince 12%': (195, 20.0, 0, 0, 12.8, 5.6, 0, 75),
 'tomato puree':   (76, 5.0, 12.9, 12.9, 0.3, 0.0, 2.8, 50),
 'beef stock cube':(265, 17.0, 38.0, 2.0, 4.5, 2.0, 1.5, 17000),
 'cheddar':        (416, 25.4, 0.1, 0.1, 34.9, 21.7, 0, 720),
 'egg':            (131, 12.6, 0, 0, 9.0, 2.5, 0, 140),
 'cooked rice':    (131, 2.8, 31.1, 0, 0.4, 0.1, 0.5, 1),
 'spring onion':   (25, 2.0, 3.0, 2.8, 0.5, 0.1, 1.5, 7),
 'soy sauce':      (60, 6.0, 8.0, 3.0, 0.1, 0.0, 0.5, 5900),
 'sesame oil':     (899, 0, 0, 0, 99.9, 14.6, 0, 0),
}
recipes = {
 'prawns-and-cauliflower': (2, [('oil',27),('onion',150),('garlic',6),('ginger',5),('chilli',4),('ground spices',7),
     ('cauliflower',500),('tomato',200+85),('tinned tomato',200),('salt',3),('peas',100),('raw prawns',200),('natural yoghurt',30),('vinegar',5)]),
 'mince-and-tinned-tomatoes': (2, [('oil',13.5),('onion',150),('beef mince 12%',250),('garlic',6),('tomato puree',15),('tinned tomato',400),('beef stock cube',6),('dried pasta',150),('cheddar',30)]),
 'leftover-rice-and-eggs': (2, [('cooked rice',350),('egg',200),('oil',27),('spring onion',60),('peas',100),('garlic',6),('soy sauce',18),('sesame oil',4.5)]),
 'chicken-and-spinach': (2, [('dried pasta',150),('chicken thigh',250),('olive oil',13.5),('garlic',6),('spinach',100),('double cream',100*1.0),('parmesan',30)]),
}
keys=['kcal','protein','carbs','sugars','fat','saturates','fibre','sodium_mg']
import json
out={}
for name,(serves,items) in recipes.items():
    tot=[0]*8
    for ing,g in items:
        for i,v in enumerate(F[ing]): tot[i]+=v*g/100
    per={k: tot[i]/serves for i,k in enumerate(keys)}
    out[name]=per
    print(name, {k: round(v,1) for k,v in per.items()}, 'salt g', round(per['sodium_mg']*2.5/1000,1))
json.dump(out,open('nutrition.json','w'),indent=1)
