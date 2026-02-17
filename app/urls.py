from django.urls import path

from . import views

urlpatterns=[
    path('',views.HomeView.as_view(),name='home'),
    path('feedback/',views.FeedbackView.as_view(),name='feedback'),
    path('calculator',views.CalculatorView.as_view(),name='calculator'),
    path('area-calculcator',views.AreaCalculatorView.as_view(),name='area-calculator'),
    path('temperature-converter',views.TemperatureConverterView.as_view(),name='temperature-converter'),
    path('history-details/<int:id>/',views.HistoryDetailView.as_view(),name='history-details')
]