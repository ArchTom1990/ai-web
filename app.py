from flask import Flask
from controllers.web import web_bp

app = Flask(__name__)
app.secret_key = "test_key"

# 注册蓝图
# app.register_blueprint(web_bp, url_prefix="/api") # 宝宝，这个url地址是什么？
app.register_blueprint(web_bp)

if __name__ == '__main__':
    app.run(debug=True)
