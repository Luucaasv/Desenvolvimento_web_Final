"""
Models para as tabelas do banco de dados (agora gerenciadas pelo Django)
"""
from django.db import models


class CorrenteDescascadores(models.Model):
    nome_servidor = models.CharField(max_length=255)
    corrente = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'Corrente_Descascadores'
        ordering = ['-timestamp']


class CorrenteBrunidores(models.Model):
    nome_servidor = models.CharField(max_length=255)
    corrente = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'Corrente_Brunidores'
        ordering = ['-timestamp']


class CorrentePolidores(models.Model):
    nome_servidor = models.CharField(max_length=255)
    corrente = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'Corrente_Polidores'
        ordering = ['-timestamp']


class Temperatura(models.Model):
    nome_servidor = models.CharField(max_length=255)
    temperatura = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'Temperatura'
        ordering = ['-timestamp']


class Umidade(models.Model):
    nome_servidor = models.CharField(max_length=255)
    umidade = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'Umidade'
        ordering = ['-timestamp']


class GrandezasEletricas(models.Model):
    nome_servidor = models.CharField(max_length=255)
    tensao_r = models.FloatField()
    tensao_s = models.FloatField()
    tensao_t = models.FloatField()
    corrente_r = models.FloatField()
    corrente_s = models.FloatField()
    corrente_t = models.FloatField()
    potencia_ativa = models.FloatField()
    potencia_reativa = models.FloatField()
    fator_potencia = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'GrandezasEletricas'
        ordering = ['-timestamp']
