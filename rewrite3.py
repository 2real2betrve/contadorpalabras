import os

replacements = {
    'articulos/tamano-blog-adsense.html': [
        ('<p>La pregunta que todo blogger monetizado se hace: ¿cuántas palabras necesita mi artículo para que AdSense me pague mejor? La respuesta está en entender cómo funciona el sistema de <strong>refresh de impresiones</strong> y la señal de "sesión de calidad" que Google Ads usa para clasificar tu inventario publicitario.</p>',
         '<p>El otro día leía un hilo en Reddit (en el foro de r/Blogging) de un chaval desesperado porque AdSense le rechazaba la web una y otra vez por "Contenido de bajo valor". Resulta que todos sus posts tenían unas 400-500 palabras. La gente del foro le recomendó alargar sus textos a más de 1.200 palabras aportando valor real y, ¡magia!, a la semana siguiente le aprobaron. La pregunta del millón que todos nos hacemos es: ¿cuántas palabras necesita exactamente un artículo para que AdSense no solo te apruebe, sino que te pague bien? La respuesta no es meter paja por meter paja, sino entender lo que Google considera una "sesión de calidad".</p>')
    ],
    'en/articulos/blog-post-length-adsense.html': [
        ('<p>The question every monetized blogger asks: how many words does my article need for AdSense to pay better? The answer lies in understanding how the <strong>impression refresh</strong> system works and the "quality session" signal that Google Ads uses to classify your advertising inventory.</p>',
         '<p>Just the other day I was reading a thread on Reddit (over at r/Blogging) from a guy who was totally desperate because AdSense kept rejecting his site for "Low Value Content". It turned out all his posts were hovering around 400-500 words. The community told him to bulk up his articles to over 1,200 words with actual valuable information. He did it, and like magic, he got approved the following week. The million-dollar question we all ask is: exactly how many words does an article need so that AdSense not only approves you, but actually pays you well? The answer isn\'t just adding fluff for the sake of it, but understanding what Google really considers a "quality session".</p>')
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

