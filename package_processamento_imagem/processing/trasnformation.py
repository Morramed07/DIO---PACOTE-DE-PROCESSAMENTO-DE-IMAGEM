from skimage.transform import resize

def resize_image(image, proportion): #redimensiona a imagem de acordo com a proporção informada
    assert 0 <= proportion <= 1, "Informe uma proporção entre 0 e 1!"
    height = round(image.shape[0] * proportion) #calcula a nova altura, precisa ser inteiro
    width = round(image.shape[1] * proportion) #calcula a nova largura, precisa ser inteiro
    imagem_resize = resize(image, (height, width), anti_aliasing=True) #redimensiona a imagem utilizando anti-aliasing
    return imagem_resize