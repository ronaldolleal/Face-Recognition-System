import os
import cv2
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import numpy as np
import mediapipe as mp
from config import FRAME_WIDTH, FRAME_HEIGHT, FRAME_FPS, IMAGE_EXTENSIONS
from face_utils import carregar_faces, comparar_com_professores, obter_faces
import face_recognition
import re

image_folder = "./face_library"
professores_folder = "./professores_upt"

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
cap.set(cv2.CAP_PROP_FPS, FRAME_FPS)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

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

def iniciar_interface():
    if not cap.isOpened():
        print("ERRO: Não foi possível acessar a câmera")
        return

    root = tk.Tk()
    root.title("Reconhecimento Facial")

    frame_camera = tk.Label(root)
    frame_camera.pack(side=tk.LEFT, padx=10, pady=10)

    frame_faces = tk.Frame(root)
    frame_faces.pack(side=tk.TOP, padx=20, pady=10)

    def atualizar_miniaturas():
        for widget in frame_faces.winfo_children():
            widget.destroy()

        for filename in os.listdir(image_folder):
            if filename.lower().endswith(IMAGE_EXTENSIONS):
                image_path = os.path.join(image_folder, filename)
                try:
                    img = Image.open(image_path).resize((80, 80))
                    img = ImageTk.PhotoImage(img)
                    label = tk.Label(frame_faces, image=img)
                    label.image = img
                    label.pack(side=tk.LEFT, padx=5)
                except Exception as e:
                    print(f"Erro ao carregar {filename}: {e}")

    def limpar_biblioteca():
        for file in os.listdir(image_folder):
            file_path = os.path.join(image_folder, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
        carregar_faces(image_folder)
        atualizar_miniaturas()

    def comparar():
        correspondencias = comparar_com_professores(professores_folder, image_folder)
        if correspondencias:
            msg = "\n".join([f"{nome} - {arquivo}: {acuracia:.2f}%" for nome, arquivo, acuracia in correspondencias])
        else:
            msg = "Nenhuma correspondência encontrada."
        messagebox.showinfo("Resultado da Comparação", msg)


    def atualizar_camera():
        ret, frame = cap.read()
        if not ret:
            root.after(10, atualizar_camera)
            return

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_frame, model="hog")
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        known_faces, known_names = obter_faces()

        hand_open_detected = False
        rostos_desconhecidos = any(not any(face_recognition.compare_faces(known_faces, fe)) for fe in face_encodings)

        if rostos_desconhecidos:
            hand_results = hands.process(rgb_frame)
            if hand_results.multi_hand_landmarks:
                for hand_landmarks in hand_results.multi_hand_landmarks:
                    index_extended = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].y < \
                                     hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_PIP].y
                    middle_extended = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y < \
                                      hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].y
                    ring_folded = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP].y > \
                                  hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_PIP].y
                    pinky_folded = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP].y > \
                                   hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_PIP].y
                    thumb_folded = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP].x > \
                                   hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP].x

                    if index_extended and middle_extended and ring_folded and pinky_folded and thumb_folded:
                        hand_open_detected = True

        contador_desconhecido = 1

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            nome = "Desconhecido"
            matches = face_recognition.compare_faces(known_faces, face_encoding)
            if True in matches:
                match_index = matches.index(True)
                nome = known_names[match_index]
            else:
                face_image_original = frame[top:bottom, left:right].copy()
                if not hand_open_detected:
                    frame[top:bottom, left:right] = cv2.GaussianBlur(face_image_original, (35, 35), 30)

                if hand_open_detected:
                    # Agora compara com professores para sugestão
                    face_encoding_capture = face_recognition.face_encodings(face_image_original)
                    sugestao_nome = ""
                    if face_encoding_capture:
                        face_encoding_capture = face_encoding_capture[0]
                        distancias = face_recognition.face_distance(professores_faces, face_encoding_capture)
                        if len(distancias) > 0:
                            min_dist = min(distancias)
                            if min_dist < 0.5:
                                indice_melhor = np.argmin(distancias)
                                nome_arquivo_prof = professores_nomes[indice_melhor]
                                nome_sem_ext = os.path.splitext(nome_arquivo_prof)[0]
                                # Remove tudo que não for letra ou espaço
                                nome_sem_ext = re.sub(r'[^a-zA-Z\s]', '',
                                                      nome_sem_ext.replace("-", " ").replace("_", " "))
                                partes = nome_sem_ext.split()
                                if len(partes) >= 2:
                                    sugestao_nome = f"{partes[0].capitalize()} {partes[1].capitalize()}"
                                elif partes:
                                    sugestao_nome = partes[0].capitalize()
                                else:
                                    sugestao_nome = ""

                    def prompt_nome():
                        prompt = tk.Toplevel(root)
                        prompt.title("Novo rosto detectado")
                        prompt.grab_set()

                        img_pil = Image.fromarray(cv2.cvtColor(face_image_original, cv2.COLOR_BGR2RGB))
                        img_pil = img_pil.resize((150, 150))
                        img_tk = ImageTk.PhotoImage(img_pil)
                        label_img = tk.Label(prompt, image=img_tk)
                        label_img.image = img_tk
                        label_img.pack()

                        label_text = tk.Label(prompt, text="Digite o nome da pessoa detectada:")
                        label_text.pack()

                        entry_nome = tk.Entry(prompt)
                        entry_nome.pack()
                        if sugestao_nome:
                            entry_nome.insert(0, sugestao_nome)

                        nome_final = []

                        def on_confirm():
                            nome_digitado = entry_nome.get().strip()
                            if nome_digitado:
                                nome_final.append(nome_digitado)
                                prompt.destroy()
                            else:
                                messagebox.showwarning("Aviso", "Por favor, digite um nome válido.")

                        btn_confirmar = tk.Button(prompt, text="Confirmar", command=on_confirm)
                        btn_confirmar.pack()

                        prompt.wait_window()
                        return nome_final[0] if nome_final else None

                    novo_nome = prompt_nome()
                    if novo_nome:
                        nome_arquivo = novo_nome.strip().replace(" ", "_")
                        cv2.imwrite(os.path.join(image_folder, f"{nome_arquivo}.jpg"), face_image_original)
                        carregar_faces(image_folder)
                        atualizar_miniaturas()

                nome = f"Desconhecido{contador_desconhecido}"
                contador_desconhecido += 1

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, nome, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        img = ImageTk.PhotoImage(img)
        frame_camera.config(image=img)
        frame_camera.image = img

        root.after(10, atualizar_camera)

    carregar_faces(image_folder)
    atualizar_miniaturas()

    # Carrega os professores uma vez só
    professores_faces, professores_nomes = obter_faces_da_pasta(professores_folder)

    atualizar_camera()

    tk.Button(root, text="Limpar Biblioteca", command=limpar_biblioteca).pack(side=tk.TOP, pady=5)
    tk.Button(root, text="Recarregar Biblioteca", command=lambda: [carregar_faces(image_folder), atualizar_miniaturas()]).pack(side=tk.TOP, pady=5)
    tk.Button(root, text="Comparar com Professores", command=comparar).pack(side=tk.TOP, pady=5)
    tk.Button(root, text="Fechar Programa", command=root.quit).pack(side=tk.LEFT, pady=5)

    root.mainloop()
    cap.release()
    cv2.destroyAllWindows()
