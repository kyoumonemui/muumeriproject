# Djangoが提供する「ユーザー新規作成用フォーム」。
# パスワードの入力欄が2つ（確認用含む）あり、
# バリデーション(入力データのチェック)も自動で行ってくれます。
from django.contrib.auth.forms import UserCreationForm

# models.pyで定義したカスタムUserモデルをインポート
from .models import CustomUser

# UserCreationFormのサブクラス
# Djangoのフォームクラスでは、
# Meta クラスを使ってモデルとの連携やフォームの設定を行います。
class CustomUserCreationForm(UserCreationForm):
    class Meta:

        # 連携するUserモデルを設定
        # このフォームが操作する対象のモデルを指定します。
        model = CustomUser

        # フォームで使用するフィールドを設定
        # ユーザー名、メールアドレス、パスワード、パスワード(確認用)
        fields = ('username', 'email', 'password1', 'password2')