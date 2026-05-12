import streamlit as st
from pymongo import MongoClient
import pandas as pd

# Configuração da página
st.set_page_config(page_title="E-Shop Brasil: Tech Stack", layout="centered")

# Conexão com o Banco NoSQL (MongoDB)
# O nome 'mongodb' deve ser o mesmo que você colocou no docker-compose.yml
client = MongoClient("mongodb://mongodb:27017/")
db = client.eshop_db
collection = db.pedidos

st.title("📦 E-Shop Brasil - Gestão de Big Data")
st.markdown("---")

# Formulário para simular entrada de dados de clientes
st.subheader("Simular Novo Pedido")
with st.form("meu_formulario"):
    cliente = st.text_input("Nome do Cliente")
    produto = st.selectbox("Produto", ["Smartphone", "Notebook", "Tablet", "Monitor"])
    quantidade = st.number_input("Quantidade", min_value=1, step=1)
    
    enviar = st.form_submit_button("Cadastrar no MongoDB")
    
    if enviar:
        if cliente:
            novo_item = {"cliente": cliente, "produto": produto, "quantidade": quantidade}
            collection.insert_one(novo_item)
            st.success(f"Pedido de {cliente} gravado com sucesso no banco NoSQL!")
        else:
            st.error("Por favor, preencha o nome do cliente.")

# Área para visualizar os dados (Onde o Big Data acontece!)
st.markdown("---")
st.subheader("Visualização em Tempo Real (Pedidos)")

try:
    dados = list(collection.find())
    if dados:
        df = pd.DataFrame(dados).drop(columns=['_id'])
        st.table(df)
    else:
        st.info("O banco de dados está vazio. Cadastre o primeiro pedido acima!")
except Exception as e:
    st.error(f"Erro ao ler do banco: {e}")
