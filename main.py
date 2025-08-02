from flask import Flask, jsonify, request



app = Flask(__name__)


produtos = [
    {"id": 1, "nome": "Notebook Dell Inspiron", "categoria": "Informática", "preço": 3499.90},
    {"id": 2, "nome": "Smartphone Samsung Galaxy S21", "categoria": "Telefonia", "preço": 2999.00},
    {"id": 3, "nome": "Cafeteira Elétrica Arno", "categoria": "Eletrodomésticos", "preço": 249.90},
    {"id": 4, "nome": "Tênis Nike Air Max", "categoria": "Moda", "preço": 499.90},
    {"id": 5, "nome": "Monitor LG 24'' Full HD", "categoria": "Informática", "preço": 899.00},
    {"id": 6, "nome": "Livro: O Hobbit", "categoria": "Livros", "preço": 39.90},
    {"id": 7, "nome": "Smart TV Samsung 50'' 4K", "categoria": "Eletrônicos", "preço": 2699.90},
    {"id": 8, "nome": "Mochila Jansport", "categoria": "Acessórios", "preço": 199.90}
]

tarefas = [
    {"id": 1, "titulo": "Comprar ingredientes para o jantar", "status": "pendente"},
    {"id": 2, "titulo": "Finalizar relatório de vendas", "status": "concluída"},
    {"id": 3, "titulo": "Estudar para a prova de matemática", "status": "pendente"},
    {"id": 4, "titulo": "Lavar a roupa", "status": "concluída"},
    {"id": 5, "titulo": "Organizar a reunião de equipe", "status": "pendente"},
    {"id": 6, "titulo": "Fazer compras no mercado", "status": "concluída"},
    {"id": 7, "titulo": "Ligar para o cliente X", "status": "pendente"},
    {"id": 8, "titulo": "Enviar e-mail de agradecimento", "status": "concluída"},
    {"id": 9, "titulo": "Revisar código do projeto", "status": "pendente"},
    {"id": 10, "titulo": "Arrumar a casa", "status": "concluída"}
]

# @app.route('/produtos', methods=['GET'])
# def get_produtos():
#     return [{
#         'nome': 'areia de gato',
#         'preco': 50
#     }]

@app.route("/produtos/<int:id>")
def buscar_produtos(id):
    for produto in produtos:
        if produto["id"] == id:
            return jsonify(produto)
    return jsonify({'erro': 'Produto não encontrado'}), 404
# usar o 404 como recurso não encontrado, se não declarar ele vai vim como padrão 200

@app.route("/produtos")
def buscar_categoria():
    categoria = request.args.get('categoria')
    max_preco = request.args.get('max_preco')
    filtrados = []
    if categoria:
        for produto in produtos:
            if categoria and produto['categoria'] != categoria:
                continue
            if max_preco and produto['preço'] > float(max_preco):
                continue

            filtrados.append(produto)
        return jsonify(filtrados)  
    
# na requisição do postman deve está declarado : http://localhost:5000/produtos?categoria=Informática

        
@app.route('/tarefas/<int:id>')
def buscar_tarefa(id):
    for tarefa in tarefas:
        if tarefa['id'] == id:
            return jsonify(tarefa)
    return jsonify({'error': 'Tarefa não encontrada'}), 404

@app.route('/tarefas')
def buscar_status():
    status = request.args.get('status')
    tarefa_status = []
    if status:
        for tarefa in tarefas:
            if tarefa['status'] == status:
                tarefa_status.append(tarefa)
        return jsonify(tarefa_status)
    return jsonify(tarefas)

@app.route('/produtos', methods=['POST'])
def add_produto():
    dados = request.json

    if not dados.get('nome') or not dados.get('preço'):
        return jsonify({'error': 'Dados inválidos'}), 400
    
    if dados.get('nome') == '':
        return jsonify({'error': 'O nome não pode estar em branco'}), 400
    
    produtos.append(dados)
    return jsonify({'mensagem': 'Produto cadastrado'}), 201


@app.route('/tarefas', methods=['POST'])
def add_tarefas():
    json_tarefa = request.json


    if not json_tarefa.get('id') or not json_tarefa('titulo'):
        return jsonify ({'error': 'Dados inválidos'}), 400
    
    
