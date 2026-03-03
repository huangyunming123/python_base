from flask import jsonify, Flask

# 实例化
app = Flask(__name__)


@app.route('/data')
def get_data():
    user_info = {'name': 'zzz', 'age': 18, 'address': 'aufe'}

    return jsonify(user_info)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
