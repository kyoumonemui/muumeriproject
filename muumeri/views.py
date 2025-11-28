from django.shortcuts import render
# django.views.genericからTemplateView、ListViewをインポート
from django.views.generic import TemplateView,ListView
# django.views.genericからCreateViewをインポート
from django.views.generic import CreateView
# formsモジュールからPhotoPostFormをインポート
from .forms import PhotoPostForm
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# method_decoratorをインポート
# デコレーターとは？
# 関数やクラスに「追加の機能」を簡単にくっつける仕組み
from django.utils.decorators import method_decorator
# login_requiredをインポート
# 「このページはログインしている人だけ見られるようにしたい！」
# というときに使うアクセス制限の機能
from django.contrib.auth.decorators import login_required

# modelsモジュールからモデルPhotoPostをインポート
from .models import PhotoPost

from django.views.generic import DetailView

from django.shortcuts import render, redirect

from django.views.generic import FormView
# formsモジュールからContactFormをインポート
# 自作のフォームクラスContactFormを、同じアプリケーション内のforms.pyからインポート
from .forms import ContactForm
# 例：messages.success(request, "お問い合わせを送信しました。")
# Djangoのメッセージフレームワークを使うためのインポートです。
from django.contrib import messages

# Djangoのメール送信機能を使うためのクラスです。
# EmailMessageを使うと、件名・本文・送信先などを指定してメールを送信できます。
from django.core.mail import EmailMessage

from django.views.generic import DeleteView


class IndexView(ListView):
    # index.htmlをレンダリングする
    template_name ='index01.html'
    # モデルBlogPostのオブジェクトにorder_by()を適用して
    # 投稿日時の降順で並べ替える
    # 通常は model = モデル名 を指定
    # queryset = モデル.objects.フィルタ() を指定することで、取得するデータをカスタマイズ
    queryset = PhotoPost.objects.order_by('-posted_at')
    # 1ページに表示するレコードの件数
    paginate_by = 9


@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    # forms.pyのPhotoPostFormをフォームクラスとして登録
    form_class = PhotoPostForm
    # レンダリングするテンプレート
    template_name = "post_photo.html"
    # フォームデータ登録完了後のリダイレクト先
    # 投稿成功後にリダイレクトするURL
    success_url = reverse_lazy('muu:post_done')
    
    # フォームがバリデーションを通過したときの処理
    def form_valid(self, form):
        # commit=False
        # フォームから取得したデータを一時的に保存するが、まだデータベースには保存しない
        postdata = form.save(commit=False)
        # 投稿ユーザーのidを取得してモデルのuserフィールドに格納
        # 投稿者情報を追加
        postdata.user = self.request.user
        # 投稿データをデータベースに登録
        # DBに保存
        postdata.save()
        # リダイレクト処理を実行
        return super().form_valid(form)        


# 投稿完了後に表示されるページ。
class PostSuccessView(TemplateView):

    template_name ='post_success.html'

class CategoryView(ListView):
    #カテゴリページのビュー

    #Attributes:
    #templete_name:　レンダリングするレコード
    #paginate_by: １ページに表示するレコードの件数

    #index.htmlをレンダリングする
    template_name = 'index01.html'
    #1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
        #クエリを実行する

        #self.kwargsの取得が必要なため、クラス変数querysetではなく、
        #get_queryset()のオーバーライドによりクエリを実行する

        #retuens:クエリによって取得されたレコード
        #self.kwargsでキーワードの辞書を取得し、
        #categorキーの値(Categorysテーブルのid)を取得
        category_id = self.kwargs['category']
        #filter(フィールド名=id)で絞り込む
        categories = PhotoPost.objects.filter(
            category = category_id).order_by('-posted_at')
        #クエリによって取得されたレコードを返す
        return categories

class DetailView(DetailView):
    
    
    template_name ='detail01.html'
    model = PhotoPost

class UserView(ListView):

    template_name ='index01.html'
    paginate_by = 9

    def get_queryset(self):
        
        user_id = self.kwargs['user']

        user_list = PhotoPost.objects.filter(
            user=user_id).order_by('-posted_at')
        
        return user_list
class ContactView(FormView):
    # このビューで使うHTMLテンプレートのファイル名
    template_name ='contact.html'

    # 使用するフォームのクラスを指定します。
    # ContactForm（名前・メール・件名・メッセージ）を使います。
    form_class = ContactForm

    # フォーム送信が成功した後に移動するURLです。
    success_url = reverse_lazy('muu:contact')

    # ユーザーがフォームに入力して「送信」ボタンを押す → POSTリクエストが発生
    # Djangoがフォームに入力された値をチェック（バリデーション）
    # 問題なければ form_valid() が呼ばれる
    # 問題があれば form_invalid() が呼ばれて、エラーメッセージ付きでフォームを再表示
    def form_valid(self, form):
        
        # フォームに入力されたデータをフィールド名を指定して取得
        # 入力されたデータを取り出す
        # cleaned_dataは、バリデーション（入力チェック）済みのデータです。
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']

        # 件名は「お問い合わせ: 件名」
        # 本文には、名前・メール・件名・メッセージが含まれます。
        # 件名は「お問い合わせ: 件名」
        # 本文には、名前・メール・件名・メッセージが含まれます。
        subject = 'お問い合わせ: {}'.format(title)
        message = \
          '送信者名: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}' \
          .format(name, email, title, message)

        # メールの送信元のアドレス(Gmail)
        from_email = 'knz009mori@gmail.com'
        # 送信先のメールアドレス(Gmail)
        to_list = ['knz009mori@gmail.com']        

        # EmailMessageオブジェクトを生成
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        
        # EmailMessageクラスのsend()でメールサーバーからメールを送信
        message.send()

        # 送信完了後に表示するメッセージ
        # 成功メッセージを表示
        # HTML
        # {% if messages %}
        #   {% for message in messages %} {{ message }} {% endfor %}
        # {% endif %}     
        messages.success(
          self.request, 'お問い合わせは正常に送信されました。')
        
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        # FormViewの標準の処理を呼び出して、success_urlへリダイレクトします。        
        return super().form_valid(form)
    
class PhotoDeleteView(DeleteView):
    model = PhotoPost
    template_name = 'photo_delete.html'
    success_url = reverse_lazy('muu:index')
    
    def delete(self,request,*args,**kwargs):
        return super().delete(request,*args,**kwargs)