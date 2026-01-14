import numpy as np
from skimage.color import rgb2gray
from skimage.exposure import match_histograms 
from skimage.metrics import structural_similarity

def find_difference(image1, image2):  #encontra diferença entre 2 imagens
    assert image1.shappe == image2.shape, "Informe 2 imagens com mesmo formato!" #verifica se as imagens tem o mesmo formato
    gray_image1 = rgb2gray(image1) #converte as imagens para escala de cinza
    gray_image2 = rgb2gray(image2) #converte as imagens para escala de cinza
    (score, difference_image) = structural_similarity(gray_image1, gray_image2, full = True) #compara as imagens e retorna a similaridade e a imagem de diferença
    print("Similaridade das imagens:", score)
    normalized_difference_image= (difference_image - np.min(difference_image))/(np.max(difference_image)-np.min(difference_image)) #normaliza a imagem de diferença
    return normalized_difference_image

def transfer_histogram(image1, image2): 
    matched_image= match_histograms(image1, image2, multichannel=True) #transfere o histograma de image2 para image1
    return matched_image