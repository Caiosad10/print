import os 
import streamlit as st
import time

def salvar_arquivo(arquivo):
    pasta_temp =  "temp"

    if not os.path.exists(pasta_temp):
        os.makedirs(pasta_temp)

    caminho_arquivo = []

    for arquivo in arquivo:
        caminho = os.path.join(pasta_temp, arquivo.name)

        with open(caminho, "wb") as f:
            f.write(arquivo.getbuffer())

        caminho_arquivo.append(caminho)


def limpar_temp():
    pasta_temp = "temp"

    if not os.path.exists(pasta_temp):
        return
    
    for arquivo in os.listdir(pasta_temp):
        caminho = os.path.join(pasta_temp, arquivo)
        if os.path.isfile(caminho):
            os.remove(caminho)

def impressao():
    arquivos = ["arquivo1.txt", "arquivo2.txt", "arquivo3.txt"]

    status = st.empty()
    progress = st.progress(0)

    total = len(arquivos)

    for i, nome in enumerate(arquivos, start=1):
        status.write(f'Imprimindo: {nome} ({i} de {total})')
        progress.progress(i / total)
        time.sleep(1)

    st.success("Impressão concluída!")


def main():
    st.title("Simulador de Impressão")
    st.write("Clique no botão para iniciar a impressão dos arquivos.")

    if st.button("Iniciar Impressão"):
        impressao()

if __name__ == "__main__":
    main()