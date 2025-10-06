from PIL import Image

imagem = Image.open("image.jpg")
# imagem.show()

imagem.format
imagem.mode
imagem.size
imagem.width
imagem.resize(size=(200,500))