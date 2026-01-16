from django.core import validators
from django.forms import ModelForm
from django import forms
from django.contrib.auth.models import User
from bboard.models import Bb, Img
from django.core.validators import RegexValidator, FileExtensionValidator



class BbForm(ModelForm):
    title = forms.CharField(
        label='Название товара',
        validators=[RegexValidator(regex=r'^.{4,}$',)],
        error_messages={'invalid': 'Слишком короткое название товара'}
    )

    content=forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea(),
    )

    # price=forms.DecimalField(
    #     label='Цена',
    #     decimal_places=2,
    # )
    #
    # rubric=forms.ModelChoiceField(
    #     queryset=Rubric.objects.all(),
    #     label='Рубрика',
    #     help_text='Не забудьте указать рубрику',
    #     widget=forms.widgets.Select(attrs={'size': 8}),
    # )


    # def clean_title(self):
    #     val = self.cleaned_data['title']
    #     if val == 'Прошлогодний снег':
    #         raise ValidationError('К продаже не допускается')
    #     return val
    #
    #
    # def clean(self):
    #     super().clean()
    #     errors = {}
    #     if not self.cleaned_data['content']:
    #         errors['content'] = ValidationError('Укажите описание продоваемого товара')
    #     elif self.cleaned_data['price'] < 0:
    #         errors['price'] = ValidationError('Цена не может быть отрицательной')
    #     if errors:
    #         raise ValidationError(errors)


    class Meta:
        model = Bb
        fields = ('title', 'content', 'rubric') # , 'price',



class RegisterUserForm(forms.ModelForm):
    password1 = forms.CharField(label='Пароль')
    password2 = forms.CharField(label='Пароль (повторно)')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'first_name', 'last_name')


class ImgForm(forms.ModelForm):
    img = forms.ImageField(
        label = 'Изображение',
        validators = [validators.FileExtensionValidator(
            allowed_extensions = ('jpg', 'png'))],
        error_messages={
            'invalid_extension': 'Неподдерживаемый формат файла'
        }
    )

    desc = forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea(),
    )

    class Meta:
        model = Img
        fields = '__all__'