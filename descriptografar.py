from cryptography.fernet import Fernet
import os

def carregar_chave():
    return open("chave.key", "rb").read()

def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    try:
        dados_descriptografados = f.decrypt(dados)
        with open(arquivo, "wb") as file:
            file.write(dados_descriptografados)
        print(f"[+] Sucesso ao restaurar: {arquivo}")
    except Exception:
        print(f"[-] Falha ao restaurar {arquivo} -> Motivo: Arquivo não está criptografado")

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def main():
    print("--- INICIANDO DIAGNOSTICO ---")
    if not os.path.exists("chave.key"):
        print("ERRO FATAL: chave.key nao existe na pasta atual!")
        return

    chave = carregar_chave()
    print(f"Chave carregada: {chave[:10]}... (tamanho: {len(chave)})")

    arquivos = encontrar_arquivos("test_files")
    print(f"Arquivos encontrados em test_files: {arquivos}")

    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)

    print("--- FIM DO PROCESSO ---")

if __name__ == "__main__":
    main()