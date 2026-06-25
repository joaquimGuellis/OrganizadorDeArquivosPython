import os # Interage com o Sistema Operacional, lista arquivos cria pastas etc.
import shutil # Move e copia arquivos
from pathlib  import Path # Leitura de arquivos e pega a extensão ccomo pdf de forma simples

CATEGORIAS = {
    "Imagens":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documentos":  [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos":      [".mp4", ".mov", ".avi", ".mkv"],
    "Musicas":     [".mp3", ".wav", ".flac"],
    "Compactados": [".zip", ".rar", ".tar", ".gz"],
    "Codigo":      [".py", ".js", ".html", ".css", ".java"],
}

def organizar(pasta):
    pasta = Path(pasta)

    for arquivo in pasta.iterdir():
        if arquivo.is_dir():
            continue
        extensao = arquivo.suffix.lower()
        destino = "Outros"

        for categoria, extensoes in CATEGORIAS.items():
            if extensao in extensoes:
                destino = categoria
                break

        pasta_destino = pasta / destino
        pasta_destino.mkdir(exist_ok=True)
        shutil.move(str(arquivo), str(pasta_destino / arquivo.name))
        print(f"Movido: {arquivo.name} → {destino}")
if __name__ == "__main__":
    pasta = input("Digite o caminho da pasta: ")
    organizar(pasta)