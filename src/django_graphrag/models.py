from typing import Self

from django.db import models


class Stats(models.Model):
    data: models.JSONField[dict[str, object], dict[str, object]] = models.JSONField(
        default=dict
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "Stats"

    @classmethod
    def create(cls, data: dict) -> Self:
        return cls.objects.create(data=data)

    def update(self, data: dict):
        self.data = data
        self.save()


class Context(models.Model):
    data: models.JSONField[dict[str, object], dict[str, object]] = models.JSONField(
        default=dict
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "Context"

    @classmethod
    def create(cls, data: dict) -> Self:
        return cls.objects.create(data=data)

    def update(self, data: dict):
        self.data = data
        self.save()
