from flask import Flask, request
from app import app


@app.before_request
def before():
    # 修改参数
    if request.method == 'GET':
        args = request.args.to_dict()
        args['extra'] = 'added'
        request.args = args  # 注意：request.args 实际是不可直接改的，建议用 g 存储
    # 添加日志
    app.logger.info(f"访问路径: {request.path}, 参数: {request.args}")
    print(f"访问路径: {request.path}, 参数: {request.args}")  # 宝宝，这里中文乱码
    # print(f"访问路径: {request.path}, 参数: {request.args}")


@app.after_request
def after(resp):
    app.logger.info(f"响应状态: {resp.status}")
    return resp
