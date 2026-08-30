from django.contrib import messages
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import DeleteView, DetailView, ListView, UpdateView

from .forms import CatagoryForm
from .models import Catagory


class CatagoryListView(ListView):
    model = Catagory
    template_name = 'list.html'
    context_object_name = 'catagories'


def addcat(request):
    if request.method == 'POST':
        name = request.POST.get('catname', '').strip()
        if name:
            Catagory.objects.get_or_create(name=name)
            return redirect('catagorylist')
        messages.error(request, 'Enter a category name.')
    return render(request, 'add.html')


class CatagoryDetailView(DetailView):
    model = Catagory
    template_name = 'details.html'
    context_object_name = 'catagory'
    pk_url_kwarg = 'id'


class CatagoryUpdateView(UpdateView):
    model = Catagory
    form_class = CatagoryForm
    template_name = 'update.html'
    pk_url_kwarg = 'id'

    def get_success_url(self):
        return reverse('showcatagory', kwargs={'id': self.object.id})


class CatagoryDeleteView(DeleteView):
    model = Catagory
    template_name = 'catagory_confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('catagorylist')

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            messages.error(self.request, 'This category cannot be deleted while trainees use it.')
            return redirect('catagorylist')


class CatagorySDeleteView(CatagoryDeleteView):
    pass