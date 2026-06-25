# 🗂️ Organizador de Arquivos — Python

Script de automação em Python que organiza automaticamente os arquivos de uma pasta, separando-os em subpastas por tipo (imagens, documentos, vídeos, etc.).

## 🚀 Como usar

```bash
# Clone o repositório
git clone https://github.com/joaquimGuellis/OrganizadorDeArquivosPython.git

# Entre na pasta
cd OrganizadorDeArquivosPython

# Execute o script
python organizador.py
```

## ⚙️ Funcionamento

O script analisa todos os arquivos da pasta alvo e os move automaticamente para subpastas organizadas por categoria:

| Categoria     | Extensões                        |
|---------------|----------------------------------|
| 📄 Documentos | `.pdf`, `.docx`, `.txt`, `.xlsx` |
| 🖼️ Imagens    | `.jpg`, `.jpeg`, `.png`, `.gif`  |
| 🎵 Músicas    | `.mp3`, `.wav`, `.flac`          |
| 🎬 Vídeos     | `.mp4`, `.mov`, `.avi`           |
| 🗜️ Compactados| `.zip`, `.rar`, `.tar`           |
| 💻 Código     | `.py`, `.js`, `.html`, `.css`    |
| ❓ Outros     | Demais extensões                 |

## 🛠️ Tecnologias

- Python 3
- `os` — navegação e manipulação de diretórios
- `shutil` — movimentação de arquivos
- `pathlib` — leitura de extensões

## 📌 Sobre

Projeto desenvolvido para praticar automação com Python e manipulação de arquivos do sistema operacional.

---

Desenvolvido por [Joaquim Guellis](https://github.com/joaquimGuellis)

