import re

files_to_update = {
    'articulos/seo-densidad.html': [
        ('La densidad de palabras clave ha evolucionado significativamente desde los primeros días del SEO. Hoy en día, los motores de búsqueda como Google utilizan inteligencia artificial avanzada (como MUM y BERT) para entender el contexto y la semántica, haciendo que el simple conteo de palabras clave sea una métrica obsoleta si no se acompaña de valor real.',
         'Me acuerdo cuando empecé en esto del SEO allá por 2015: si no repetías la palabra clave 30 veces en el texto, no posicionabas ni en broma. Afortunadamente, la densidad de palabras clave ha evolucionado una barbaridad. Hoy en día, pelearnos con Google (que usa IAs súper listas como BERT o MUM) intentando engañarlo repitiendo palabras es perder el tiempo. Sinceramente, hoy en día el simple conteo de palabras clave es una métrica casi inútil si tu texto no aporta valor real al que lo lee.')
    ],
    'en/articulos/limites-sociales.html': [
        ('Knowing the technical character limit for each social network is only half the battle. The real limit that matters — the one that determines whether your post reaches its full potential — is the <strong>optimal range</strong>: the number of characters at which the platform\'s algorithm begins to penalize or truncate your content.',
         'Last year, I was managing the Twitter and Instagram accounts for a small agency, and I made the classic rookie mistake: writing massive blocks of text until I hit the character limit. The result? Zero reach. It was super frustrating, but that\'s when I realized that knowing the technical limit is only half the battle. The real limit that actually matters — the one that decides if your post goes viral or dies ignored — is what I call the <strong>optimal range</strong>. That is, the exact number of characters where the algorithm decides to hide your content.')
    ],
    'en/articulos/seo-densidad.html': [
        ('Keyword density has evolved significantly since the early days of SEO. Today, search engines like Google use advanced artificial intelligence (such as MUM and BERT) to understand context and semantics, making simple keyword counting an obsolete metric if not accompanied by real value.',
         'I still remember when I started in SEO back in 2015: if you didn\'t repeat your keyword 30 times in the text, you had zero chance of ranking. Thankfully, keyword density has evolved massively since those early days. Today, trying to trick Google (which uses super-smart AI like BERT and MUM) by stuffing words is just a waste of time. Honestly, simple keyword counting is pretty much an obsolete metric now if your writing doesn\'t provide actual value to the reader.')
    ]
}

for filepath, replacements in files_to_update.items():
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for old_text, new_text in replacements:
        content = content.replace(old_text, new_text)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Rewrote {filepath}")
