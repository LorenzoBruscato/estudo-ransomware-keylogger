from cryptography.fernet import Fernet
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJETO_DIR = os.path.dirname(BASE_DIR)
TESTE_DIR = os.path.join(PROJETO_DIR, "teste_files")
CHAVE_PATH = os.path.join(BASE_DIR, "chave.key")

IGNORAR = {"ransoware.py", "descriptografar.py", "mensagem_resgate.txt"}


def carregar_chave():
    with open(CHAVE_PATH, "rb") as f:
        return f.read()


def descriptografar_arquivo(arquivo, chave):
    fernet = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = fernet.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)
    print(f"\nArquivo '{arquivo}' descriptografado com sucesso.\n")


def encontrar_arquivos(diretorio):
    "Encontra todos os arquivos em um diretório e seus subdiretórios."
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in IGNORAR and not nome.endswith('.key'):
                lista.append(caminho)
    return lista


def main():
    print("\n=== Descriptografando ARQUIVOS ===\n")

    if not os.path.exists(CHAVE_PATH):
        print(f"Chave não encontrada em '{CHAVE_PATH}'. Rode o ransomware primeiro.")
        return

    chave = carregar_chave()
    arquivos = encontrar_arquivos(TESTE_DIR)

    if not arquivos:
        print(f"Nenhum arquivo encontrado em '{TESTE_DIR}'.")
        return

    for arquivo in arquivos:
        try:
            descriptografar_arquivo(arquivo, chave)
        except Exception as e:
            print(f"Falha ao descriptografar '{arquivo}': {e}")

    print("Processo de descriptografia concluído.\n")


if __name__ == "__main__":
    main()