import os 
import streamlit as st
import time
import subprocess  

#Função para copiar os arquivos selecionados para uma pasta temporaria, garantindo que os nomes dos arquivos sejam validos e evitando problemas de acesso
def copiar_para_temp(lista_de_arquivo):
    pasta_temp = "temp" # nome da pasta temporária onde os arquivos serão copiados

    # cria a pasta temp se não existir
    if not os.path.exists(pasta_temp):
        os.makedirs(pasta_temp)

    caminhos_temp = [] # lista para armazenar os caminhos dos arquivos copiados

    # loop para copiar cada arquivo selecionado para a pasta temp
    for arquivo in lista_de_arquivo: 

        nome = arquivo.name.replace(" ", "_") # substitui espaços por underscores para evitar problemas de nomeação

        destino = os.path.join(pasta_temp, nome) # caminho completo do arquivo de destino na pasta temp

        # copia o arquivo para a pasta. o metodo getbuffer() é utilizado para obter o conteudo do arquivo em bytes, para que possa ser escrito corretamente no destino
        with open(destino, "wb") as f:
            f.write(arquivo.getbuffer())

        caminhos_temp.append(destino)

    return caminhos_temp

# Função para limpar a pasta temporaria, servindo apenas para não acumular lixo e garantir que a proxima impressão não repita os mesmos arquivos
def limpar_temp():
    pasta_temp = "temp"

    if not os.path.exists(pasta_temp):
        return
    
    for arquivo in os.listdir(pasta_temp):
        caminho = os.path.join(pasta_temp, arquivo)
        if os.path.isfile(caminho):
            os.remove(caminho)

# Função imprimir
def impressao(arquivos):

    progress = st.progress(0) # barra de progresso para mostrar o andamento da impressão
    status = st.empty() # espaço para mostrar mensagens de status, como qual arquivo está sendo impresso e se houve algum erro

    total = len(arquivos)

    sumatra = r"C:\Users\Citra LTDA\AppData\Local\SumatraPDF\Sumatr aPDF.exe" # Para o programa SumatraPDF - Util para impressoes rapidas sem formatação

    adobe = r"C:\Program Files\Adobe\Acrobat DC\Acrobat\Acrobat.exe" # Para o programa Adobe Acrobat - Util para impressões com formatação, mas mais lento

    # loop para imprimir cada arquivo dentro da pasta temp
    for i, caminho in enumerate(arquivos, start=1):
        nome = os.path.basename(caminho)

        status.info(f"Imprimindo: {nome} ({i}/{total})") # Atualiza a mensagem para o arquivo atual sendo impresso

        try:
            subprocess.Popen([adobe, "/N", "/T", caminho])

            tamanho_mb = os.path.getsize(caminho) / (1024 * 1024)  # Tamanho em MB
            tempo_espera = max(5, tamanho_mb * 3)  # Simula o tempo de impressão baseado no tamanho do arquivo, garantindo um tempo mínimo de 5 segundos para arquivos pequenos

            time.sleep(tempo_espera)

        except Exception as e:
            st.error(f"Erro ao imprimir {nome}: {e}")


        progress.progress(i / total)
        

    status.success("Impressão concluída!")


def main():
    st.title("Impressão Automatizada")
    
    if "uploader_key" not in st.session_state:
        st.session_state["uploader_key"] = 0 # Inicializa a chave do uploader para garantir que ele seja recriado corretamente quando necessário

    lista_de_arquivos = st.file_uploader("Selecione os arquivos PDF para impressão", accept_multiple_files=True, type=["pdf"], key=f'uploader_{st.session_state["uploader_key"]}') # Permite selecionar varios arquivos, apenas PDF

    if lista_de_arquivos:
        st.session_state["uploads"] = lista_de_arquivos # Armazena os arquivos selecionados na sessão para que possam ser acessados posteriormente durante a impressão

        st.write(f"Arquivos selecionados: {len(lista_de_arquivos)}")
        for arquivo in lista_de_arquivos:
            st.write(arquivo.name)

        if st.button("Iniciar Impressão"):
            if "uploads" not in st.session_state:
                st.warning("Nenhum arquivo selecionado para impressão.")
                return
        
            arquivos_temp = copiar_para_temp(st.session_state["uploads"])
            impressao(arquivos_temp)

            limpar_temp()

        if st.button("Limpar Lista de Impressão"):
            try: 
                limpar_temp()
                st.session_state["uploader_key"] += 1 # Incrementa a chave do uploader para forçar a recriação do componente e limpar os arquivos selecionados
                st.session_state.pop("uploads", None) # Remove os arquivos armazenados na sessão para
                st.rerun() # Reinicia a aplicação para refletir as mudanças e limpar a interface
            except Exception as e:
                st.error(f"Erro ao limpar a lista: {e}")


if __name__ == "__main__":
    main()