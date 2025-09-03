from tasks import send_email


def reg_view():
    print("正在校验数据...")
    # 发送邮件
    # 异步任务.delay() 推送至消息中间件redis中
    send_email.delay("I like","study!")
    print("注册完成,跳转首页")


reg_view()
