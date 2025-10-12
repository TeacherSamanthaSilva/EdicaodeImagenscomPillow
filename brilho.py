from PIL import Image, ImageEnhance
img = Image.open("minhafoto.jpeg")

brilho = ImageEnhance.Brightness(img).enhance(1.5)  # mais brilho
contraste = ImageEnhance.Contrast(img).enhance(0.8)  # menos contraste
saturacao = ImageEnhance.Color(img).enhance(1.2)  # cores mais vivas

brilho.show()
