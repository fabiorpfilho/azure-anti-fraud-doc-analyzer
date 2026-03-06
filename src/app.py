import streamlit as st
from services.blob_service import upload_to_blob
from services.credit_card_service import analize_credit_card

def configure_interface():
    st.title("Upload de Arquivo DIO - Desafio 1 - Azure - Fake Docs")
    uploaded_file = st.file_uploader("Escolha um arquivo para upload", type=["jpg", "jpeg", "png"])
    
    if uploaded_file:
        fileName = uploaded_file.name
        # Enviar para o Azure Blob Storage
        blob_url = upload_to_blob(uploaded_file, fileName)
        if blob_url:
            st.success(f"Arquivo '{fileName}' enviado com sucesso!")
            credit_card_info = analize_credit_card(blob_url)
            show_image_and_validation(blob_url, credit_card_info)
        else:
            st.error("Erro ao enviar o arquivo. Tente novamente.")
    
    
def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem do Cartão de Crédito", use_column_width=True)
    st.write("Resultado da validação:")
    print(credit_card_info)
    if credit_card_info and credit_card_info["card_name"]:
        st.markdown(f"<h1 style = 'color: green;'>Cartão de Crédito Válido</h1>", unsafe_allow_html=True)
        st.write(f"Nome do Titular: {credit_card_info['card_name']}")
        st.write(f"Banco Emissor: {credit_card_info['bank_name']}")
        st.write(f"Data de Validade: {credit_card_info['expiration_date']}")
    else:
        st.markdown(f"<h1 style = 'color: red;'>Cartão de Crédito Inválido</h1>", unsafe_allow_html=True)
        st.write("O cartão de crédito é considerado inválido. Verifique os dados e tente novamente.")
if __name__ == "__main__":
    configure_interface()