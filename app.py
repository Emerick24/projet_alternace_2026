from flask import Flask, render_template,request,redirect,url_for
import sqlite3

app = Flask(__name__)




#-----------fonctions--------------
def init_db():
    """pour crée la base de donnée (db) et la table
    """
    cnx=sqlite3.connect("tasks.db")#ouvre la connection avec la base
    crs=cnx.cursor()#crée le curseur pour commender a la base
    crs.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            description TEXT,
            importance TEXT
        )
    """)#envoi cette commende (écrite en SQL) a SQLite
    cnx.commit()#on enregistre et envoie les données dans la base
    cnx.close()#on ferme l'accès a la base


def get_tasks():
    """fonction qui recupère et lit toute les tâches.
    """
    cnx=sqlite3.connect("tasks.db")
    cnx.row_factory=sqlite3.Row #transforme les tuple normalement renvoyer pas SQLite en objet qui s'utilise comme un dictionnaite (permet de faire tasks["titre"] plutôt que tasks.[0], -> plus lisible)
    crs=cnx.cursor()

    crs.execute("SELECT * FROM tasks ORDER BY id DESC")#selectionne toute les tâches dans un ordre decroissant.
    tasks = crs.fetchall()

    cnx.close()
    return tasks

def get_3l_tasks():
    cnx = sqlite3.connect("tasks.db")
    cnx.row_factory=sqlite3.Row#transforme les tuple normalement renvoyer pas SQLite en objet qui s'utilise comme un dictionnaite (permet de faire tasks["titre"] plutôt que tasks.[0], -> plus lisible)
    crs=cnx.cursor()

    crs.execute("SELECT * FROM tasks ORDER BY id DESC LIMIT 3")#récupère les 3 tâches avec l'id le plus grand (les 3 dernières)
    tasks=crs.fetchall()

    cnx.close()
    return tasks


#----------routes----------------
@app.route("/")
def home():
    tasks=get_3l_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/tasks")
def tasks():
    tasks = get_tasks()
    return render_template("tasks.html", tasks=tasks)

@app.route("/add_task",methods=["GET", "POST"])
def add_task():
    if request.method=="POST":
        titre = request.form.get('titre-tâche')
        description=request.form.get('description')
        importance=request.form.get('importance')
        
        cnx=sqlite3.connect("tasks.db")
        crs=cnx.cursor()

        crs.execute(
            "INSERT INTO tasks (titre,description,importance) VALUES (?,?,?)",
            (titre,description,importance))

        cnx.commit()#confirme et sauvegarde les changement 
        cnx.close()

        return redirect(url_for("tasks"))
    return render_template("add_task.html")

@app.route("/delete/<int:id>")
def delete(id):
    cnx=sqlite3.connect("tasks.db")
    crs=cnx.cursor()

    crs.execute("DELETE FROM tasks WHERE id = ?",(id,))

    cnx.commit()#confirme et sauvegarde les changement 
    cnx.close()

    return redirect(url_for("tasks"))

@app.route("/edit/<int:id>")
def edit(id):
    cnx = sqlite3.connect("tasks.db")
    cnx.row_factory=sqlite3.Row#transforme les tuple normalement renvoyer pas SQLite en objet qui s'utilise comme un dictionnaite (permet de faire tasks["titre"] plutôt que tasks.[0], -> plus lisible)
    crs = cnx.cursor() 

    crs.execute("SELECT * FROM tasks WHERE id=?",(id,))
    task=crs.fetchone()

    cnx.close()

    return render_template("edit.html",task=task)

@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    titre=request.form.get("titre-tâche")
    description=request.form.get("description")
    importance=request.form.get("importance")

    cnx = sqlite3.connect("tasks.db")
    crs = cnx.cursor()

    crs.execute("UPDATE tasks SET titre = ?, description = ?, importance = ? WHERE id=?",(titre, description, importance, id,))

    cnx.commit()#confirme et sauvegarde les changement 
    cnx.close()
    
    return redirect(url_for("tasks"))


init_db()
app.run(host="0.0.0.0", port=5000, debug=True)
