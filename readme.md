# 🛠️ Organizador de Downloads

Um script Python simples que organiza sua pasta de Downloads, movendo arquivos para subpastas categorizadas com base na extensão.

## O Problema

A pasta "Downloads" se torna caótica rapidamente, misturando imagens, documentos, instaladores e arquivos `.zip`. Esta ferramenta resolve isso.

## Como Usar

1.  Clone ou baixe este repositório.
2.  Abra o arquivo `organizador.py` em um editor de texto.
3.  **Importante:** Altere a variável `PASTA_DOWNLOADS` (na linha 8) para o caminho absoluto da sua pasta de Downloads.
    ```python
    # Exemplo para Windows:
    PASTA_DOWNLOADS = "C:/Users/SeuUsuario/Downloads"
    
    # Exemplo para macOS/Linux:
    PASTA_DOWNLOADS = "/Users/SeuUsuario/Downloads"
    ```
4.  Abra seu terminal e rode o script:
    ```bash
    python organizador.py
    ```

## Estrutura de Pastas

O script criará automaticamente subpastas (como `Imagens`, `Documentos`, etc.) *dentro* da sua pasta de Downloads e moverá os arquivos para lá.

**Status do Projeto:** V1.0 - Execução manual.