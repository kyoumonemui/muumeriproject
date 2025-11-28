from django.contrib import admin

# CustomUserをインポート
from .models import CustomUser

# Djangoの管理画面で CustomUser を
# どのように表示するかを定義するクラスです。
class CustomUserAdmin(admin.ModelAdmin):

  # 管理画面の一覧ページで表示するカラム（列）を指定します。
  list_display = ('id', 'username')

  # 一覧ページで、どの項目をクリックすると
  # 詳細ページに移動できるかを指定します。
  list_display_links = ('id', 'username')

# Djangoの管理画面に CustomUser モデルを登録します。
# 第二引数に CustomUserAdmin を指定することで、
# 表示方法をカスタマイズした設定が反映されます。
admin.site.register(CustomUser, CustomUserAdmin)