# Face-Recognition-System

Projeto de **Reconhecimento Facial em tempo real** utilizando **Python**, **OpenCV**, **MediaPipe** e **face_recognition**.  
Detecta múltiplos rostos na câmera, aplica desfoque em desconhecidos, permite cadastro de novos usuários através de gesto de mão e sugere nomes automaticamente com base em uma biblioteca de professores.

---

## Funcionalidades
- Detecção e reconhecimento facial em tempo real.
- Suporte a múltiplos rostos simultaneamente.
- Desfoque automático em rostos desconhecidos.
- Cadastro de novos usuários via gesto com a mão.
- Sugestão de nome a partir da biblioteca de professores (ex: `joao-silva004.jpg` → sugestão: **Joao Silva**).
- Interface gráfica simples em **Tkinter** para interação.

---

## Tecnologias Utilizadas
- [Python 3](https://www.python.org/)
- [OpenCV](https://opencv.org/)
- [MediaPipe](https://developers.google.com/mediapipe)
- [face_recognition](https://github.com/ageitgey/face_recognition)
- [Tkinter](https://wiki.python.org/moin/TkInter)
- [PIL / Pillow](https://pillow.readthedocs.io/)

---

## Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   cd seu-repositorio
2. Crie um ambiente virtual e instale as dependências:
   ```bash
   pip install -r requirements.txt
3. Execute o programa:
   ```bash
   python main.py

---

## Estrutura do Projeto
   ```bash
projeto-reconhecimento-facial
 face_library         # Biblioteca local de rostos cadastrados
 professores_upt      # Biblioteca de professores para sugestão de nomes
 main.py              # Arquivo principal
 interface.py         # Interface gráfica e lógica principal
 face_utils.py        # Funções auxiliares de reconhecimento facial
 config.py            # Configurações globais (resolução, fps, extensões)
 requirements.txt     # Dependências do projeto
 README.md            # Documentação

---

## Melhorias Futuras
- Integração com banco de dados.
- Relatórios automáticos de presença.
- Suporte a múltiplas câmeras.


---

## Licença
Este projeto é distribuído sob a licença MIT. Consulte o arquivo LICENSE para mais detalhes.
