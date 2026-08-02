from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///secret_agents.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Agent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    email = db.Column(db.String(120), nullable=True)
    access_level = db.Column(db.String(50), default="Секретно")

    def __repr__(self):
        return f"<Agent {self.code_name}>"

with app.app_context():
    db.create_all()

#список всех агентов + поиск
@app.route('/')
@app.route('/agents')
def index():
    search_query = request.args.get('search')

    if search_query:
        agents = Agent.query.filter(Agent.code_name.ilike(f"%{search_query}%")).all()
    else:
        agents = Agent.query.all()

    return render_template('agents_list.html', agents=agents)


# добавление нового агента
@app.route('/add', methods=['GET', 'POST'])
def add_agent():
    if request.method == 'POST':
        code_name = request.form['code_name']
        phone = request.form['phone']
        email = request.form['email']
        access_level = request.form['access_level']

        if code_name.strip():
            new_agent = Agent(
                code_name=code_name,
                phone=phone,
                email=email,
                access_level=access_level
            )
            db.session.add(new_agent)
            db.session.commit()
            return redirect(url_for('index'))

    return render_template('add.html')


# просмотр досье конкретного агента
@app.route('/agent/<int:id>')
def agent_detail(id):
    agent = Agent.query.get_or_404(id)
    return render_template('agent.html', agent=agent)


# редактирование данных агента
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_agent(id):
    agent = Agent.query.get_or_404(id)

    if request.method == 'POST':
        new_code_name = request.form['code_name']

        if new_code_name.strip():
            agent.code_name = new_code_name
            agent.phone = request.form['phone']
            agent.email = request.form['email']
            agent.access_level = request.form['access_level']

            db.session.commit()
            return redirect(url_for('index'))

    return render_template('edit.html', agent=agent)


# удаление агента из базы
@app.route('/delete/<int:id>')
def delete_agent(id):
    agent = Agent.query.get_or_404(id)
    db.session.delete(agent)
    db.session.commit()
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=False)
