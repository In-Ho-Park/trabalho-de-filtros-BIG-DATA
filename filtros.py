import streamlit as st
import pandas as pd

# Carregar a planilha
df = pd.read_csv("dataset_carros.csv")

st.title("🔍 Filtros de Carros - Big Data com Streamlit")

# Explicação geral
st.markdown("Este aplicativo permite filtrar carros com base em **marca**, **ano**, **preço** e **tipo de combustível**. Use os filtros abaixo para encontrar os veículos que atendem aos seus critérios.")

# 1️⃣ Filtro por Marca
st.markdown("### 1️⃣ Filtro por Marca")
st.markdown("Selecione a marca dos carros que deseja visualizar. O filtro mostrará apenas os veículos daquela marca.")
st.code("""
marcas = df['Marca'].unique()
marca_selecionada = st.selectbox("Selecione a Marca:", marcas)
df_filtrado_marca = df[df['Marca'] == marca_selecionada]
""")
marcas = df['Marca'].unique()
marca_selecionada = st.selectbox("Selecione a Marca:", marcas)
df_filtrado_marca = df[df['Marca'] == marca_selecionada]
st.write(f"Carros da marca **{marca_selecionada}**:", df_filtrado_marca)

# 2️⃣ Filtro por Ano mínimo
st.markdown("### 2️⃣ Filtro por Ano")
st.markdown("Escolha o **ano mínimo** de fabricação dos veículos. Serão exibidos apenas os carros fabricados a partir desse ano.")
st.code("""
ano_minimo = st.slider("Ano mínimo do carro:", int(df['Ano'].min()), int(df['Ano'].max()), int(df['Ano'].min()))
df_filtrado_ano = df[df['Ano'] >= ano_minimo]
""")
ano_minimo = st.slider("Ano mínimo do carro:", int(df['Ano'].min()), int(df['Ano'].max()), int(df['Ano'].min()))
df_filtrado_ano = df[df['Ano'] >= ano_minimo]
st.write(f"Carros com ano **maior ou igual a {ano_minimo}**:", df_filtrado_ano)

# 3️⃣ Filtro por Preço máximo
st.markdown("### 3️⃣ Filtro por Preço")
st.markdown("Defina o **preço máximo** dos veículos. O filtro mostrará apenas os carros com valor menor ou igual ao escolhido.")
st.code("""
preco_maximo = st.number_input("Preço máximo (R$):", min_value=0, value=int(df['Preco'].max()))
df_filtrado_preco = df[df['Preco'] <= preco_maximo]
""")
preco_maximo = st.number_input("Preço máximo (R$):", min_value=0, value=int(df['Preco'].max()))
df_filtrado_preco = df[df['Preco'] <= preco_maximo]
st.write(f"Carros com preço **até R$ {preco_maximo:,.2f}**:", df_filtrado_preco)

# 4️⃣ Filtro por Combustível
st.markdown("### 4️⃣ Filtro por Tipo de Combustível")
st.markdown("Selecione um ou mais **tipos de combustível**. Serão exibidos os carros que utilizam os combustíveis escolhidos.")
st.code("""
combustiveis = df['Km_L'].unique()
combustivel_selecionado = st.multiselect("Selecione o tipo de combustível:", combustiveis, default=combustiveis)
df_filtrado_combustivel = df[df['Km_L'].isin(combustivel_selecionado)]
""")
combustiveis = df['Km_L'].unique()
combustivel_selecionado = st.multiselect("Selecione o tipo de combustível:", combustiveis, default=combustiveis)
df_filtrado_combustivel = df[df['Km_L'].isin(combustivel_selecionado)]
st.write("Carros com o(s) combustível(is) selecionado(s):", df_filtrado_combustivel)

# 5️⃣ Filtro combinado (Marca + Ano + Preço)
st.markdown("### 5️⃣ Filtro Combinado")
st.markdown("Abaixo você pode aplicar **vários filtros ao mesmo tempo**: marca, ano mínimo e preço máximo. O resultado mostrará apenas os carros que atendem **a todos os critérios**.")
st.code("""
marca_comb = st.selectbox("Marca:", marcas, key='marca_comb')
ano_comb = st.slider("Ano mínimo:", int(df['Ano'].min()), int(df['Ano'].max()), int(df['Ano'].min()), key='ano_comb')
preco_comb = st.number_input("Preço máximo:", min_value=0, value=int(df['Preco'].max()), key='preco_comb')

df_filtrado_combinado = df[
    (df['Marca'] == marca_comb) &
    (df['Ano'] >= ano_comb) &
    (df['Preco'] <= preco_comb)
]
""")
marca_comb = st.selectbox("Marca:", marcas, key='marca_comb')
ano_comb = st.slider("Ano mínimo:", int(df['Ano'].min()), int(df['Ano'].max()), int(df['Ano'].min()), key='ano_comb')
preco_comb = st.number_input("Preço máximo:", min_value=0, value=int(df['Preco'].max()), key='preco_comb')

df_filtrado_combinado = df[
    (df['Marca'] == marca_comb) &
    (df['Ano'] >= ano_comb) &
    (df['Preco'] <= preco_comb)
]
st.write("Resultado do filtro combinado:", df_filtrado_combinado)
