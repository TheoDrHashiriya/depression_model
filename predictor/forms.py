from django import forms


class PredictForm(forms.Form):

    age = forms.IntegerField(
        min_value=13,
        max_value=19,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter age",
            }
        ),
    )

    gender = forms.ChoiceField(
        choices=[
            (0, "Male"),
            (1, "Female"),
        ],
        required=False,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    daily_social_media_hours = forms.FloatField(
        min_value=0,
        max_value=16,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Hours per day",
                "min": 0,
                "max": 16,
                "step": 0.1,
            }
        ),
    )

    screen_time_before_sleep = forms.FloatField(
        min_value=0,
        max_value=6,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Hours before sleep",
                "min": 0,
                "max": 6,
                "step": 0.1,
            }
        ),
    )

    sleep_hours = forms.FloatField(
        min_value=0,
        max_value=12,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Sleep hours",
                "step": 0.1,
            }
        ),
    )

    academic_performance = forms.FloatField(
        min_value=0,
        max_value=4,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "GPA / Academic Performance",
                "step": 0.1,
            }
        ),
    )

    physical_activity = forms.FloatField(
        min_value=0,
        max_value=2,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "type": "range",
                "class": "form-range",
                "placeholder": "Physical activity level",
                "step": 0.1,
            }
        ),
    )

    stress_level = forms.IntegerField(
        min_value=1,
        max_value=10,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "1 - 10",
                "min": 1,
                "max": 10,
            }
        ),
    )

    anxiety_level = forms.IntegerField(
        min_value=1,
        max_value=10,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "1 - 10",
                "min": 1,
                "max": 10,
            }
        ),
    )

    addiction_level = forms.IntegerField(
        min_value=1,
        max_value=10,
        required=False,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "1 - 10",
                "min": 1,
                "max": 10,
            }
        ),
    )

    social_interaction_level = forms.ChoiceField(
        choices=[
            (0, "Low"),
            (1, "Medium"),
            (2, "High"),
        ],
        required=False,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    Instagram = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                "class": "form-check-input",
            }
        ),
    )

    TikTok = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                "class": "form-check-input",
            }
        ),
    )
