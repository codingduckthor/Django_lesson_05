from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView

from bboard.forms import BbForm, ImgForm
from bboard.models import Bb, Rubric



class IndexView(ListView):
    model = Bb
    template_name = 'index.html'
    context_object_name = 'bbs'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context



# import django.core.paginator import Paginator
#
# def index(request):
#     rubrics = Rubric.objects.all()
#     bbs = Bb.objects.all()
#
#     paginator = Paginator(bbs, 3)
#     if 'page' in request.GET:
#         page_num = request.GET['page']
#     else:
#         page_num = 1
#
#     page = paginator.get_page(page_num)
#
#     context = {'bbs': page.objects_list, 'page': page, 'rubrics': rubrics}



def by_rubric(request, rubric_id):
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)
    context = {'bbs': bbs, 'rubrics': rubrics, 'current_rubric': current_rubric}
    return render(request, 'by_rubric.html', context)



class BbCreateView(CreateView):
    template_name = 'bboard/bb_create.html'
    form_class = BbForm
    initial = {'price': 0.0}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def get_success_url(self):
        return reverse('bboard:by_rubric',
                       kwargs={'rubric_id': self.object.cleaned_data['rubric'].pk})



class BbEditView(UpdateView):
    model = Bb
    form_class = BbForm
    success_url = reverse_lazy('bboard:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context



def edit(request, pk):
    bb = Bb.objects.get(pk=pk)
    if request.method == 'POST':
        bbf = BbForm(request.POST, instance=bb)
        if bbf.is_valid():
            if bbf.has_changed():
                bbf.save()
            return HttpResponseRedirect(reverse('bboard:by_rubric',
                                                kwargs={'rubric_id': bbf.cleaned_data['rubric'].pk}))
        else:
            context = {'form': bbf}
            return render(request, 'bboard/bb_form.html', context)
    else:
        bbf = BbForm(instance=bb)
        context = {'form': bbf}
        return render(request, 'bboard/bb_form.html', context)



class BbDeleteView(DeleteView):
    model = Bb
    success_url = '/{rubric_id}'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context



class BbRubricBbsView(ListView):
    # template_name = 'by_rubric.html'
    context_object_name = 'bbs'

    def get_queryset(self):
        return Bb.objects.filter(rubric=self.kwargs['rubric_id'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        context['current_rubric'] = Rubric.objects.get(pk=self.kwargs['rubric_id'])
        return context



class BbDetailView(DetailView):
    model = Bb
    # template_name = 'bb_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context



class BbAddView(CreateView):
    form_class = BbForm
    template_name = 'add.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def get_success_url(self):
        return reverse(
            'bboard:by_rubric',
            kwargs={'rubric_id': self.object.rubric.pk}
        )



class BbDetailView(DetailView):
    model = Bb
    template_name = 'bb_detail.html'
    context_object_name = 'bb'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

# ДЗ №26 контролер-функция, которая при успешной валидации выводит форму, при неуспешной - отображает ошибку
def add_bb(request):
    if request.method == 'POST':
        form = BbForm(request.POST)

        if not form.is_valid():
            return render(
                request,
                'bboard/bb_form.html',
                {
                    'form': form,
                    'rubrics': Rubric.objects.all()
                }
            )

        bb = form.save()
        return redirect(
            reverse(
                'bboard:by_rubric',
                kwargs={'rubric_id': bb.rubric.pk}
            )
        )

    else:
        form = BbForm()
        return render(
            request,
            'bboard/bb_form.html',
            {
                'form': form,
                'rubrics': Rubric.objects.all()
            }
        )


def add_img(request):
    if request.method == 'POST':
        form = ImgForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('bboard:index'))
    else:
        form = ImgForm()

    context = {'form': form}
    return render(request, 'bboard/add_img.html', context)