#não temos o app, então devemos importar do main
from main import app
from flask import render_template #vai renderizar a pasta template 

#rotas

'blog.com'/blog 

@app.route("/") #app = site; route = rota 
#@ = decorator = dá uma funcionalidade extra a função abaixo dele
# / = rampage do site; /blog = blog; /contato = contato

def homepage():
    return "Meu site no Flask"
#// return render_template("homepage.html")


@app.route("/blog")
def blog():
    return "Bem vindo ao blog"

#pra retornar uma página com html css, precisa de 2 pastas: templates(html) e static(css e js)