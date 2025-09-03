"""dashopt URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from dashopt import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    # 用户模块
    path('v1/users/', include('users.urls')),
    # 商品模块
    path('v1/goods/',include('goods.urls')),
    # 购物车模块
    path('v1/carts/',include('carts.urls')),
    # 订单模块
    path('v1/orders/',include('orders.urls')),
    # 支付模块
    path('v1/pays/',include('pays.urls')),
]
# MEDIA_URL -> /media/
# MEDIA_ROOT -> /home/tarena/project/dashopt/media
# 以MEDIA_URL开头的请求 到MEDIA_ROOT路径下寻找文件
# http://127.0.0.1:8000/media/sku/1.png
urlpatterns += static(settings.MEDIA_URL,
                      document_root=settings.MEDIA_ROOT)
