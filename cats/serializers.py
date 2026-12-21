import datetime as dt
from rest_framework import serializers

from .models import Cat, Owner, Achievement, AchievementCat, CHOICES


class CatListSerializer(serializers.ModelSerializer):
    color = serializers.ChoiceField(choices=CHOICES)
    
    class Meta:
        model = Cat
        fields = ('id', 'name', 'color')

ж# Сериализатор владельца.
# Был потерян при редактировании файла — возвращаем на место,
# иначе views.py не сможет его импортировать.
class OwnerSerializer(serializers.ModelSerializer):
    # Список котиков владельца в виде строк (их __str__).
    # read_only=True — только для чтения, many=True — список.
    cats = serializers.StringRelatedField(read_only=True, many=True)

    class Meta:
        model = Owner
        fields = ('id', 'first_name', 'last_name', 'cats')


class AchievementSerializer(serializers.ModelSerializer):
    # Переименование поля через source:
    # в API поле называется achievement_name,
    # а данные берутся из поля name модели Achievement.
    achievement_name = serializers.CharField(source='name')

    class Meta:
        model = Achievement
        fields = ('id', 'achievement_name')


class CatSerializer(serializers.ModelSerializer):
    # Вложенный сериализатор достижений:
    # many=True — список, required=False — поле необязательное.
    achievements = AchievementSerializer(many=True, required=False)

    # Поле только для чтения; значение вычисляется в get_age.
    age = serializers.SerializerMethodField()

    # Ограничение допустимых значений цвета списком CHOICES.
    color = serializers.ChoiceField(choices=CHOICES)

    class Meta:
        model = Cat
        fields = (
            'id', 'name', 'color', 'birth_year', 'owner',
            'achievements', 'age'
        )

    # Метод для SerializerMethodField: get_<имя_поля>.
    def get_age(self, obj):
        return dt.datetime.now().year - obj.birth_year

    # Переопределяем create для обработки вложенных achievements.
    def create(self, validated_data):
        # Если достижения не переданы — подставляем пустой список.
        if 'achievements' not in validated_data:
            validated_data['achievements'] = []

        achievements = validated_data.pop('achievements')
        cat = Cat.objects.create(**validated_data)

        for achievement in achievements:
            current_achievement, _ = Achievement.objects.get_or_create(**achievement)
            AchievementCat.objects.create(achievement=current_achievement, cat=cat)

        return cat