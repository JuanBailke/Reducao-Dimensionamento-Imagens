# Processador de Imagens para Redução de Dimensionalidade

## 📖 Sobre o Projeto
Este projeto foi desenvolvido como parte dos estudos práticos do bootcamp BairesDev - Machine Learning Training, uma parceria entre a BairesDev e a Digital Innovation One (DIO).

O objetivo principal deste script é automatizar o pré-processamento de imagens, aplicando técnicas de redução de dimensionalidade. O sistema monitora uma pasta de entrada, converte todas as imagens encontradas para escala de cinza e, em seguida, para preto e branco (binarização), salvando os resultados em pastas de saída distintas. Este é um passo fundamental em muitos pipelines de Visão Computacional e Machine Learning para simplificar a entrada de dados e otimizar o treinamento de modelos.

## ✨ Funcionalidades
- Processamento em Lote: Processa todas as imagens (```.jpg```, ```.jpeg```, ```.png```) de uma pasta de uma só vez.

- Criação Automática de Diretórios: As pastas de saída (```imagens_cinza``` e ```imagens_pb```) são criadas automaticamente se não existirem.

- Redução de Dimensionalidade:

  1. Converte imagens coloridas (3 canais de cor) para escala de cinza (1 canal).

  2. Converte imagens em escala de cinza para preto e branco (binário) com base em um limiar configurável.

- Organização: Mantém o projeto organizado com pastas separadas para cada etapa do processo.

## 🛠️ Tecnologias e Bibliotecas Utilizadas
Este projeto foi construído em Python e utiliza as seguintes bibliotecas:

- OpenCV (cv2): Uma biblioteca de visão computacional de código aberto extremamente poderosa. Foi utilizada para todas as operações de manipulação de imagem, como leitura (imread), conversão de espaço de cores (cvtColor), binarização (threshold) e salvamento (imwrite).

- OS (Módulo nativo do Python): Utilizado para interagir com o sistema operacional, permitindo a criação de pastas (makedirs) e a listagem de arquivos em um diretório (listdir).

## 📂 Estrutura do Projeto
Para que o script funcione corretamente, a estrutura de pastas deve ser a seguinte:

```
projeto_imagens_nn/
├── .gitignore
├── README.md
├── imagens_originais/
│   ├── imagem1.jpg
│   └── imagem2.png
└── processador_de_imagens.py
```
As pastas ```imagens_cinza/``` e ```imagens_pb/``` serão criadas na primeira execução do script.

## 🚀 Como Executar o Projeto
Siga os passos abaixo para configurar e executar o projeto em sua máquina local.

**Pré-requisitos**
- Python 3.x instalado

- Git (opcional, para clonar o repositório)

### Passos
### 1. Clone o repositório (opcional):

```Bash
git clone https://github.com/JuanBailke/Reducao-Dimensionamento-Imagens
cd Reducao-Dimensionamento-Imagens
```

### 2. Crie e ative um ambiente virtual:
É uma forte recomendação usar um ambiente virtual para isolar as dependências do projeto.

```Bash
# Criar o ambiente
python -m venv venv

# Ativar no Windows
.\venv\Scripts\activate

# Ativar no macOS/Linux
source venv/bin/activate
```

### 3. Instale as dependências:
Crie um arquivo ```requirements.txt``` com o conteúdo abaixo:

```Plaintext
opencv-python
```
Em seguida, instale-o com o pip:

```Bash

pip install -r requirements.txt
```
### 4. Adicione suas imagens:
Coloque todas as imagens que você deseja processar dentro da pasta ```imagens_originais/.```

### 5. Execute o script:
Com o ambiente virtual ainda ativo, execute o script principal:

```Bash
python processador.py
```
## ✅ Resultado Esperado
Após a execução, você verá mensagens no terminal indicando o progresso do processamento de cada imagem. Ao final, as novas imagens processadas estarão disponíveis nas seguintes pastas:

```imagens_cinza/```: Contém as versões em escala de cinza das imagens originais.

```imagens_pb/```: Contém as versões em preto e branco (binarizadas) das imagens originais.