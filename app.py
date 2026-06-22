from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

stock = {
    "soda": 13,
    "chips": 6,
    "status": "operational"
}

@app.route('/', methods = ['GET', 'POST'])
def home():
    if request.method == "GET":
        return render_template('index.html', name = "Brother/Sister")
    else:
        typed_choice = request.form.get('user_choice')
        if typed_choice == "soda": stock["soda"] -= 1
        elif typed_choice == "chips": stock["chips"] -= 1
        return redirect(url_for('dispense', item = typed_choice))

@app.route('/dispense/<item>')
def dispense(item):
    return render_template('dispense.html', item = item)

@app.route('/api/inventory')
def api_inventory():
    return jsonify(stock)

if __name__ == '__main__':
    # This allows the cloud environment to assign its own port dynamically
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)