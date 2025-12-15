from django.urls import path
from . import views

urlpatterns = [
    path('UserRegister/',views.RegisterUser.as_view()),
    path('LoginUser/',views.LoginUser.as_view()),
    path('bookCread',views.BookGetApi.as_view()),
    path('bookrd/<str:id>/',views.BookRd.as_view()),
    path('searchBook/',views.BookSearch.as_view()),
    path('issuebook/',views.IssueBookAPI.as_view()),
    path('getbookissuedata/',views.GetBookIssueAll.as_view()),
    path('bookreportapi/',views.BookReportApi.as_view()),
]
