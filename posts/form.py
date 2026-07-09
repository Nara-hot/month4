from django import forms

class PostForm(forms.Form):
    title = forms.CharField()
    content = forms.CharField()
    rate = forms.IntegerField()
    image = forms.ImageField(required=False)

    def clean_title(self):
        data = self.cleaned_data["title"]

        if "war" in data:
            raise forms.ValidationError("this is banned word!")

        return data

    
    def clean_content(self):
        content = self.cleaned_data.get("content", "")
        if len(content) < 30:
            raise forms.ValidationError("Текст должен содержать не менее 30 символов.")
        return content


    def clean_rate(self):
        rate = self.cleaned_data.get("rate")
        if rate is not None:
            if rate < 1 or rate > 10:
                raise forms.ValidationError("Рейтинг должен быть в диапазоне от 1 до 10.")
        return rate