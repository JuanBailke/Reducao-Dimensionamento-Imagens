import cv2
import os

# Definição das pastas utilizadas
PASTA_ORIGINAIS = 'imagens_originais'
PASTA_CINZA = 'imagens_cinza'
PASTA_PB = 'imagens_pb'
LIMIAR_BINARIZACAO = 128

# Verificação de pastas de saída
print("Verificando existência das pastas")
os.makedirs(PASTA_CINZA, exist_ok=True)
os.makedirs(PASTA_PB, exist_ok=True)
print("Pastas de saída prontas")

# Processamento das imagens em lote
print(f"Iniciando processamento das imagens na pasta '{PASTA_ORIGINAIS}'...")

for nome_arquivo in os.listdir(PASTA_ORIGINAIS):
    caminho_original = os.path.join(PASTA_ORIGINAIS, nome_arquivo)

    if os.path.isfile(caminho_original) and nome_arquivo.endswith(('.png', '.jpg', '.jpeg')):
        print(f" -> Processando imagem: {nome_arquivo}")

        try:
            # Carrega imagem colorida
            imagem_colorida = cv2.imread(caminho_original)
            if imagem_colorida is None:
                print(f"[ERRO] Não foi possível ler a imagem: {nome_arquivo}")
                continue

            # Converte para escala de cinza e salva
            imagem_cinza = cv2.cvtColor(imagem_colorida, cv2.COLOR_BGR2GRAY)
            caminho_cinza = os.path.join(PASTA_CINZA, nome_arquivo)
            cv2.imwrite(caminho_cinza, imagem_cinza)
            print(f" -> Salvo em {caminho_cinza}")

            # Conversão para P&B (Binarização)
            _, imagem_pb = cv2.threshold(imagem_cinza, LIMIAR_BINARIZACAO, 255, cv2.THRESH_BINARY)
            caminho_pb = os.path.join(PASTA_PB, nome_arquivo)
            cv2.imwrite(caminho_pb, imagem_pb)
            print(f" -> Salvo em {caminho_pb}")

        except Exception as e:
            print(f"     [ERRO] Ocorreu um problema ao processar {nome_arquivo}: {e}")

    else:
        print(f"Ignorando arquivo não suportado: {nome_arquivo}")

print("\nProcessamento concluído!")