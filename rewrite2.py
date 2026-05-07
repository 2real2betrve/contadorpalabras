import os

replacements = {
    'articulos/tiempo-lectura.html': [
        ('<p>El tiempo de lectura no es una ciencia exacta, pero es una de las métricas más útiles para mejorar la experiencia de usuario (UX) en un blog o sitio web. Calcular cuánto tiempo tardará un usuario en leer tu artículo reduce la tasa de rebote y establece una expectativa clara antes de que comience a invertir su atención.</p>',
         '<p>Te cuento un secreto: la primera vez que vi el "Tiempo de lectura: 5 min" en un blog de Medium, pensé que era pura magia negra. Resulta que el tiempo de lectura no es una ciencia exacta, pero te aseguro que es una de las métricas más brutales para mejorar la retención de los usuarios que entran a tu web. Calcular cuánto va a tardar alguien en leer tu artículo reduce la tasa de rebote porque le estás diciendo directamente: "Oye, relájate, que esto solo te va a llevar 3 minutos".</p>')
    ],
    'articulos/hashtags-tiktok.html': [
        ('<p>El algoritmo de TikTok es el sistema de recomendación de contenido más agresivo y preciso del mercado actual. A diferencia de Instagram o YouTube, donde el gráfico social (quién te sigue) determina tu alcance inicial, en TikTok el gráfico de contenido (qué publicas) es el rey.</p>',
         '<p>Mira, he estado obsesionado con TikTok últimamente, subiendo vídeos de prueba para ver cómo reacciona el algoritmo. Y te lo digo claro: es el sistema de recomendación más bestia y agresivo que he visto en mi vida. A diferencia de Instagram o YouTube, donde si no tienes seguidores nadie te ve, en TikTok puedes tener 0 seguidores y de repente conseguir un millón de vistas en un día. Aquí manda el contenido, no quién eres.</p>')
    ],
    'en/articulos/write-1000-words-day.html': [
        ('<p>1,000 words a day. It sounds like a lot until you do the math: at 200 words per minute of active typing (not thinking), that\'s 5 minutes of actual text. The problem is never the typing speed. The problem is everything that happens before: the indecision about what to write, the self-censorship that appears in the second sentence, and the habit of editing while writing.</p>',
         '<p>A few years ago, I set myself a ridiculous challenge: to write 1,000 words a day. At first, it seemed like an impossible mountain to climb. But then I did a super simple calculation: if I type at 200 words per minute (which is my speed when I\'m just typing without thinking), that\'s literally only 5 minutes of actual text! Obviously, the catch is that the problem is never how fast your fingers move. The real drama is everything that happens in your head before that: staring at the blinking cursor not knowing what to say, deleting the second sentence because it "sounds weird," and that terrible habit we all have of trying to edit the text while we are writing it.</p>')
    ],
    'en/articulos/reading-time.html': [
        ('<p>Reading time is not an exact science, but it is one of the most useful metrics for improving user experience (UX) on a blog or website. Calculating how long it will take a user to read your article reduces bounce rates and sets a clear expectation before they start investing their attention.</p>',
         '<p>I\'ll let you in on a secret: the first time I saw the "Reading time: 5 min" tag on a Medium blog, I thought it was pure dark magic. It turns out reading time is not an exact science, but I promise you it\'s one of the absolute best metrics for improving user retention on your website. Calculating how long it will take someone to read your article drops your bounce rate because you are basically telling them: "Hey, relax, this is only going to take 3 minutes of your life."</p>')
    ],
    'en/articulos/tiktok-hashtags.html': [
        ('<p>The TikTok algorithm is the most aggressive and accurate content recommendation system on the market today. Unlike Instagram or YouTube, where the social graph (who follows you) determines your initial reach, on TikTok the content graph (what you post) is king.</p>',
         '<p>Look, I\'ve been slightly obsessed with TikTok lately, uploading test videos just to see how the algorithm reacts. And I can tell you straight up: it is the most aggressive and ruthless recommendation system I\'ve ever seen. Unlike Instagram or YouTube, where if you have zero followers nobody sees you, on TikTok you can have literally zero followers and suddenly hit a million views in a day. On this platform, the content graph is king, not your follower count.</p>')
    ]
}

for filepath, substitutions in replacements.items():
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for old_txt, new_txt in substitutions:
            content = content.replace(old_txt, new_txt)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
    else:
        print(f"Not found: {filepath}")

