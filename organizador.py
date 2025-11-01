import os
import shutil
import time

# --- CONFIGURAÇÃO ---

# 1. Defina o caminho para a sua pasta de Downloads
#    (Use '/' mesmo no Windows)
PASTA_DOWNLOADS = "C:/Users/SEU_USUARIO/Downloads" # <--- MUDE AQUI

# 2. Defina as regras: { "Nome da Pasta": (lista de extensoes) }
REGRAS_PASTAS = {
    "Imagens": (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"),
    "Documentos": (".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt", ".txt", ".csv"),
    "Videos": (".mp4", ".mov", ".avi", ".mkv", ".wmv"),
    "Musicas": (".mp3", ".wav", ".aac", ".flac"),
    "Compactados": (".zip", ".rar", ".7z", ".tar", ".gz"),
    "Executaveis": (".exe", ".msi", ".bat", ".sh"),
    "Outros": () # Deixe vazio para pegar o que não for classificado
}

# --- FIM DA CONFIGURAÇÃO ---

def obter_extensao(nome_arquivo):
    """Pega a extensão do arquivo em minúsculo, ex: '.pdf' """
    try:
        # Pega a parte depois do último ponto
        extensao = os.path.splitext(nome_arquivo)[1].lower()
        return extensao
    except Exception as e:
        print(f"Erro ao obter extensão de {nome_arquivo}: {e}")
        return None

def organizar_pasta(pasta_base):
    print(f"Iniciando organização da pasta: {pasta_base}\n")
    arquivos_movidos = 0
    
    try:
        itens = os.listdir(pasta_base)
    except FileNotFoundError:
        print(f"ERRO: Pasta não encontrada: {pasta_base}")
        print("Por favor, verifique o caminho em 'PASTA_DOWNLOADS' no script.")
        return
    except Exception as e:
        print(f"ERRO ao acessar a pasta: {e}")
        return

    for item in itens:
        caminho_item_origem = os.path.join(pasta_base, item)
        
        # Ignora se for uma pasta
        if os.path.isdir(caminho_item_origem):
            continue

        extensao = obter_extensao(item)
        if extensao is None:
            continue

        # 2. Encontrar a pasta de destino correta
        pasta_destino_nome = "Outros" # Padrão
        for nome_pasta, extensoes in REGRAS_PASTAS.items():
            if extensao in extensoes:
                pasta_destino_nome = nome_pasta
                break
        
        caminho_pasta_destino = os.path.join(pasta_base, pasta_destino_nome)

        # 3. Criar a pasta de destino se ela não existir
        if not os.path.exists(caminho_pasta_destino):
            try:
                os.makedirs(caminho_pasta_destino)
                print(f"[Pasta Criada]: {caminho_pasta_destino}")
            except Exception as e:
                print(f"ERRO: Não foi possível criar a pasta {caminho_pasta_destino}: {e}")
                continue
        
        # 4. Mover o arquivo
        try:
            caminho_item_destino = os.path.join(caminho_pasta_destino, item)
            
            # Evita sobrescrever arquivos com mesmo nome
            contador = 1
            while os.path.exists(caminho_item_destino):
                nome, ext = os.path.splitext(item)
                novo_nome = f"{nome} ({contador}){ext}"
                caminho_item_destino = os.path.join(caminho_pasta_destino, novo_nome)
                contador += 1
                
            shutil.move(caminho_item_origem, caminho_item_destino)
            print(f"[Movido]: {item} -> {pasta_destino_nome}/")
            arquivos_movidos += 1
            
        except Exception as e:
            print(f"ERRO ao mover {item}: {e}")

    print(f"\nOrganização concluída!")
    print(f"Total de arquivos movidos: {arquivos_movidos}")

# --- Execução Principal ---
if __name__ == "__main__":
    if "SEU_USUARIO" in PASTA_DOWNLOADS:
        print("="*50)
        print("ATENÇÃO: Por favor, edite o script e altere a variável")
        print("'PASTA_DOWNLOADS' para o caminho correto da sua pasta.")
        print("="*50)
    else:
        organizar_pasta(PASTA_DOWNLOADS)