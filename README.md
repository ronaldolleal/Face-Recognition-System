# Face Detection & Gesture Control System

Sistema interativo de detecção e reconhecimento facial em tempo real com suporte a controle por gestos e interface gráfica. Desenvolvido no âmbito da Unidade Curricular de **Visão por Computadores** (3º Ano de Engenharia Informática) da **Universidade Portucalense (UPT)**.

---

## 📌 Visão Geral do Projeto

O sistema captura vídeo via webcam em tempo real e realiza:
* **Reconhecimento Facial:** Identificação de rostos conhecidos e aplicação de desfoque (blur) automático em rostos não identificados.
* **Cadastro por Gestos:** Identificação do sinal de "paz/vitória" (mão esquerda) via MediaPipe para salvar novos rostos na biblioteca.
* **Comparação com Base Externa:** Módulo de validação de similaridade comparando rostos detectados com a base de professores do Departamento de Ciência e Tecnologia da UPT.

---

## 🛠️ Tecnologias Utilizadas

* **[Python](https://www.python.org/):** Linguagem principal do projeto.
* **[OpenCV](https://pypi.org/project/opencv-python/):** Processamento de vídeo, manipulação de frames e aplicação de desfoque.
* **[face_recognition](https://pypi.org/project/face-recognition/):** Extração de embeddings faciais via modelos baseados em CNN.
* **[MediaPipe](https://pypi.org/project/mediapipe/):** Rastreamento de hand landmarks para reconhecimento de gestos.
* **[Tkinter](https://docs.python.org/pt-br/dev/library/tkinter.html):** Interface gráfica leve e intuitiva.

---

## 📁 Estrutura do Projeto

```text
.
├── main.py              # Ponto de entrada da aplicação
├── interface.py         # Interface gráfica Tkinter e loop de captura de vídeo
├── face_utils.py        # Algoritmos de codificação, comparação e busca de faces
├── config.py            # Configurações globais (resolução, FPS, extensões)
├── face_library/        # Diretório contendo os rostos salvos pelo usuário
└── professores_upt/     # Base de dados para testes de similaridade
