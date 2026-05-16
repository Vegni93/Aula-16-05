from flask import Flask, render_template, abort
import os

app = Flask(__name__)

@app.route('/')
def home():
   
    dados_empresa = {
        "nome": "VeggniTech",
        "segmento_mercado": "E-commerce Premium",
        "sobre": "A VeggniTech é uma loja virtual focada em democratizar o acesso a acessórios tecnológicos premium, oferecendo atendimento humanizado e logística acelerada para o mercado nacional.",
        "missao": "Conectar entusiastas, estudantes e profissionais às melhores inovações tecnológicas de forma simples, segura e com máxima agilidade.",
        "canvas": {
            "parcerias": "Fabricantes de eletrônicos, transportadoras e gateways de pagamento.",
            "atividades": "Manutenção do e-commerce, marketing digital e gestão de estoque.",
            "recursos": "Website ativo, estoque inicial e sistema de gestão ERP.",
            "proposta": "Acessórios premium com preço justo, garantia nacional e entrega em 48h.",
            "relacionamento": "Suporte ágil via WhatsApp e ouvidoria com feedback em 24h.",
            "canais": "Site mobile-friendly, anúncios no Instagram e e-mail marketing.",
            "segmentos": "Jovens entusiastas de tecnologia, estudantes e profissionais em home office.",
            "custos": "Hospedagem de servidores, compra de estoque e anúncios pagos.",
            "receitas": "Venda direta de produtos e planos de garantia estendida."
        }
    }
    
   
    if not os.path.exists(os.path.join(app.template_folder, 'index.html')):
        return "Erro Crítico: O ficheiro 'index.html' não foi encontrado na pasta 'templates'.", 500
        
    return render_template('index.html', empresa=dados_empresa)

if __name__ == '__main__':
   
    app.run(debug=True, port=5000)