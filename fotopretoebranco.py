from PIL import Image

# Abrir a imagem
imagem = Image.open("minhafoto2.png")

# Converter para preto e branco (tons de cinza)
preto_e_branco = imagem.convert("L")

# Salvar o resultado
preto_e_branco.save("foto_pb.jpg")

# Exibir a imagem
preto_e_branco.show()
