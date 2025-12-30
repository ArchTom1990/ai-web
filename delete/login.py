from flask import Flask, request, session, redirect, url_for, render_template,make_response
from app import app

app.secret_key = 'secret123'  # 必须设置

# 假设用户数据
users = {'admin': '123456'}


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['username']
        pwd = request.form['password']
        if users.get(name) == pwd:
            session['user'] = name
            resp = make_response(redirect(url_for('home')))
            resp.set_cookie('username', name, max_age=3600)  # 写 cookie，有效1小时
            return resp
        return '登录失败'
    return render_template('login.html')


@app.route('/home')
def home():
    if 'user' in session:
        return f'欢迎 {session["user"]}！'

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/get_cookie')
def get_cookie():
    user = request.cookies.get('username')  # 获取名为 username 的 cookie
    return f'用户名: {user}'


