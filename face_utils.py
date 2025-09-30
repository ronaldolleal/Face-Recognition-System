# face_utils.py
import os
import face_recognition
from config import IMAGE_EXTENSIONS

known_faces = []
known_names = []

def carregar_faces(image_folder):
    global known_faces, known_names
    known_faces = []
    known_names = []

    for filename in os.listdir(image_folder):
        if filename.lower().endswith(IMAGE_EXTENSIONS):
            image_path = os.path.join(image_folder, filename)
            image = face_recognition.load_image_file(image_path)
            encoding = face_recognition.face_encodings(image)

            if encoding:
                nome = os.path.splitext(filename)[0].split("_")[0]
                known_faces.append(encoding[0])
                known_names.append(nome)

    print("✅ Biblioteca de faces recarregada!")

def comparar_com_professores(professores_folder, image_folder):
    correspondencias = []

    for filename in os.listdir(professores_folder):
        if not filename.lower().endswith(IMAGE_EXTENSIONS):
            continue

        caminho_imagem = os.path.join(professores_folder, filename)
        imagem = face_recognition.load_image_file(caminho_imagem)
        encodings_professor = face_recognition.face_encodings(imagem)

        if not encodings_professor:
            print(f"Não foi possível encontrar rosto em {filename}")
            continue

        encoding_professor = encodings_professor[0]

        for i, encoding_known in enumerate(known_faces):
            resultado = face_recognition.compare_faces([encoding_known], encoding_professor)
            distancia = face_recognition.face_distance([encoding_known], encoding_professor)
            acuracia = (1 - distancia[0]) * 100

            if resultado[0]:
                correspondencias.append((known_names[i], filename, acuracia))

    return correspondencias

def obter_faces():
    return known_faces, known_names

def obter_faces_da_pasta(pasta):
    encodings = []
    nomes = []
    for arquivo in os.listdir(pasta):
        if arquivo.lower().endswith(IMAGE_EXTENSIONS):
            caminho = os.path.join(pasta, arquivo)
            image = face_recognition.load_image_file(caminho)
            faces = face_recognition.face_encodings(image)
            if faces:
                encodings.append(faces[0])
                nomes.append(arquivo)
    return encodings, nomes
