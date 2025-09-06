from flask import Flask, render_template, request, redirect
from db import get_db_connection
app = Flask(__name__)
# tous les livres (select)
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("select * from livres")
    livres = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html',livres=livres)
# add livres
@app.route('/ajouter',methods=['GET','POST'])
def ajouter_livre():
    if request.method=='POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        titre = request.form['titre']
        auteur =request.form['auteur']
        annee = request.form['annee']
        cursor.execute("insert into livres (titre,auteur,annee)values (%s, %s, %s)",
        (titre,auteur,annee))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')
    return render_template('ajouter.html')
#  update livre
@app.route('/modifier/<int:id>',methods=['GET','POST'])
def modifier_livre(id):
    if request.method=='POST':
        conn = get_db_connection()
        cursor = conn.cursor()
        titre = request.form['titre']
        auteur =request.form['auteur']
        annee = request.form['annee']
        cursor.execute("update livres set titre=%s,auteur=%s,annee=%s where id=%s",
                (titre,auteur,annee,id))

        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("select * from livres where id=%s",(id,))
    livre = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('modifier.html', livre=livre)

# Delete livres
@app.route('/supprimer/<int:id>')
def supprimer_livre(id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("delete from livres where id=%s",(id,))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')
if __name__ == '__main__':
    app.run(debug=True)

