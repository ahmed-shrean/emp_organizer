from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import DeleteView, DetailView, ListView, UpdateView

from course.models import Catagory

from .forms import TraineeForm
from .models import Trainee


class TraineeListView(ListView):
    model = Trainee
    template_name = 'trainee/list.html'
    context_object_name = 'trainees'

    def get_queryset(self):
        return Trainee.objects.select_related('catagory')


def addtrainee(request):
    catagories = Catagory.objects.all()
    if request.method == 'POST':
        Trainee.objects.create(
            title=request.POST.get('btitle', '').strip(),
            publisher=request.POST.get('bpublisher', '').strip(),
            author=request.POST.get('bauthor', '').strip(),
            publish_date=request.POST.get('bpdate'),
            catagory_id=request.POST.get('catagory'),
        )
        return redirect('traineelist')
    return render(request, 'trainee/newtrainee.html', {'catagories': catagories})


class TraineeDetailView(DetailView):
    model = Trainee
    template_name = 'trainee/details.html'
    context_object_name = 'trainee'
    pk_url_kwarg = 'id'

    def get_queryset(self):
        return Trainee.objects.select_related('catagory')


class TraineeUpdateView(UpdateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainee/update.html'
    pk_url_kwarg = 'id'

    def get_success_url(self):
        return reverse('showtrainee', kwargs={'id': self.object.id})


class TraineeDeleteView(DeleteView):
    model = Trainee
    template_name = 'trainee/trainee_confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('traineelist')


class TraineeSDeleteView(TraineeDeleteView):
    def delete(self, request, *args, **kwargs):
        messages.info(request, 'Trainee deleted.')
        return super().delete(request, *args, **kwargs)