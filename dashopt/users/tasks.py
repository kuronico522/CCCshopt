"""
users/task.py
存放用户模块应用下所有的异步任务
"""
from django.core import mail
from dashopt import settings
from dashopt.celery import app
from utils.smsapi import send_message


@app.task
def async_send_active_email(email, username, verify_url):
    """
    功能函数：发送激活邮件
    """
    subject = "数码3C商城激活邮件"
    message = f"""
    尊敬的{username}用户您好！请点击激活链接进行激活：{verify_url},有效期三天
"""
    mail.send_mail(
        # 标题、正文、发件人、收件人
        subject=subject,
        message=message,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
    )


@app.task
def async_send_message(tid, mobile, datas):
    send_message(tid, mobile, datas)
