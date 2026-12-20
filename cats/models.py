from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

# Кортеж с допустимыми вариантами цвета.
# Формат: ('значение_в_БД', 'человекочитаемое_название').
# Используется для ограничения выбора на уровне модели.
CHOICES = (
    ('Gray', 'Серый'),
    ('Black', 'Чёрный'),
    ('White', 'Белый'),
    ('Ginger', 'Рыжий'),
    ('Mixed', 'Смешанный'),
)


class Owner(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    # ... остальные поля Owner без изменений


class Achievement(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name


# Промежуточная модель для связи «многие-ко-многим» между Cat и Achievement.
class AchievementCat(models.Model):
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    cat = models.ForeignKey('Cat', on_delete=models.CASCADE)


class Cat(models.Model):
    name = models.CharField(max_length=16)

    # В поле color добавлен параметр choices=CHOICES:
    # теперь на уровне модели разрешены только значения из CHOICES.
    color = models.CharField(max_length=16, choices=CHOICES)

    birth_year = models.IntegerField()

    owner = models.ForeignKey(
        Owner, related_name='cats', on_delete=models.CASCADE, blank=True, null=True
    )

    # Связь M2M через промежуточную модель AchievementCat.
    achievements = models.ManyToManyField(Achievement, through='AchievementCat')

    def __str__(self):
        return self.name