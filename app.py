from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_name = request.form['name']
        user_email = request.form['email']
        user_message = request.form['message']

        print(
            f'''
                Новая заявка
                Имя: {user_name}
                Почта: {user_email}
                Сообщение: {user_message}
            '''
        )
        return render_template('thankyou.html')
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)