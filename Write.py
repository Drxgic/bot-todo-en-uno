# Y así es como podemos reescribir la totalidad de un archivo de texto
f = open('text.txt', 'w', encoding='utf-8')
text = 'Drxgic Come manzanas'
f.write(text)
f.close()
