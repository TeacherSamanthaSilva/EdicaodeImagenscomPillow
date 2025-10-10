from PIL import Image, ImageFilter, ImageEnhance, ImageOps


img = Image.open("minhafoto2.png")


img_cine = ImageEnhance.Contrast(img).enhance(1.3)
img_cine = ImageEnhance.Color(img_cine).enhance(1.2)
img_cine = ImageOps.colorize(ImageOps.grayscale(img_cine), "#1c1c1c", "#ffb347")
img_cine.show()
