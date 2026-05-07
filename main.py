#usar pip install flask no terminal 

from flask import flask #importa o flask de fato
flask sqlalchemy #permite importar o banco de dados
flask qtf forms #cria forms


app = flask(__name__) #"nome" do arquivo/forma padrão de criar algo no flask

#importar rotas (do arquivo views OU routes)
from views import


if __name__ == "__main__":
    app.run(): #roda o site

    #pra criar outras páginas, devem ser feitas outras rotas com @
    #pra um site com api, inserir um json no lugar do return

    #main costuma importar o flask e criar as bases: banco de dados, sistema de autenticação
