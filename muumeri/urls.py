from django.urls import path
from . import views

app_name = 'muu'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreatePhotoView.as_view(), name='post'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),

    path('photos/<int:category>',
         views.CategoryView.as_view(),
         name = 'photos_cat'
        ),
    #ユーザーの投稿一覧ページ
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name = 'user_list'
         ),
        #詳細ページ
    path('photo-detail/<int:pk>',
         views.DetailView.as_view(),
         name = 'photo_detail'
        ),
    path(
        #問い合わせページのUPLは「contact/]
        'contact/',
        #viewsモジュールのcontactViweを実行
        views.ContactView.as_view(),
        #URLパターンの名前を'contact'にする
        name = 'contact'
    ),
             
    path('photo/<int:pk>/delete/',
         views.PhotoDeleteView.as_view(),
         name='photo_delete'
         ),
]