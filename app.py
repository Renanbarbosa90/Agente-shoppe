import streamlit as st
import requests

# --- LÓGICA DO AGENTE ---
class AgenteShopeeWhatsApp:
    def __init__(self, nome_vendedor):
        self.nome_vendedor = nome_vendedor
        self.template = (
            "🛍️ *ACHADINHO DA SHOPEE!* 🛍️\n\n"
            "{nome_produto}\n\n"
            "🔥 {chamada_venda}\n"
            "💰 *Apenas: R$ {preco}*\n\n"
            "🛒 Compre aqui: {link_afiliado}\n\n"
            "✨ Siga para mais ofertas: {insta_link}"
        )

    def encurtar_link(self, url_longa):
        try:
            url_api = f"http://tinyurl.com/api-create.php?url={url_longa}"
            resposta = requests.get(url_api)
            if resposta.status_code == 200:
                return resposta.text
            return url_longa 
        except:
            return url_longa

    def gerar_mensagem(self, dados_produto):
        link_final = self.encurtar_link(dados_produto['link'])
        try:
            mensagem = self.template.format(
                nome_produto=dados_produto['nome'].upper(),
                chamada_venda=dados_produto['chamada'],
                preco=dados_produto['preco'],
                link_afiliado=link_final,
                insta_link=f"instagram.com/{self.nome_vendedor}"
            )
            return mensagem
        except Exception as e:
            return f"Erro ao gerar a mensagem: {e}"

# --- INTERFACE DO APLICATIVO ---

# Configuração da página para celular
st.set_page_config(page_title="Agente Shopee", page_icon="🤖", layout="centered")

st.title("🤖 Meu Agente Shopee")
st.write("Crie postagens virais para o WhatsApp em segundos!")
st.divider()

# Campos de preenchimento
nome_produto = st.text_input("📦 Nome do Produto")
chamada_venda = st.text_input("🔥 Chamada de Venda (Ex: O mais vendido do mês!)")
preco = st.text_input("💰 Preço (Ex: 29,90)")
link_longo = st.text_input("🔗 Seu Link de Afiliado (Longo)")

# Botão de ação
if st.button("Gerar Mensagem Pronta", use_container_width=True):
    if nome_produto and chamada_venda and preco and link_longo:
        with st.spinner('Encurtando link e gerando texto...'):
            dados = {
                "nome": nome_produto,
                "chamada": chamada_venda,
                "preco": preco,
                "link": link_longo
            }
            
            # Altere "jappabarbosa" se quiser mudar o seu Instagram padrão
            agente = AgenteShopeeWhatsApp(nome_vendedor="jappabarbosa")
            mensagem_pronta = agente.gerar_mensagem(dados)
            
            st.success("✅ Mensagem gerada com sucesso!")
            
            # Exibe o texto em um bloco fácil de copiar no celular
            st.code(mensagem_pronta, language="markdown")
            st.info("👆 Clique no ícone de 'copiar' no canto superior direito da caixa acima para colar no seu WhatsApp.")
    else:
        st.warning("⚠️ Por favor, preencha todos os 4 campos antes de gerar.")
      
