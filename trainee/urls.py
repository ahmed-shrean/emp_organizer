from django.urls import path
from .views import (
    TraineeDeleteView,
    TraineeDetailView,
    TraineeListView,
    TraineeSDeleteView,
    TraineeUpdateView,
    addtrainee,
)
urlpatterns = [
    path('',TraineeListView.as_view(),name='traineelist'),
    path('Add/',addtrainee,name='traineeadd'),
    path('Show/<int:id>',TraineeDetailView.as_view(),name='showtrainee'),
    path('Update/<int:id>',TraineeUpdateView.as_view(),name='traineeupdate'),
    path('Delete/<int:id>',TraineeDeleteView.as_view(),name='traineedelete'),
    path('SDelete/<int:id>',TraineeSDeleteView.as_view(),name='StrTraineedelete'),
     ]
