"""
Views para o dashboard de monitoramento industrial
"""
import csv
from datetime import datetime, timedelta
from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Max, Min, Avg
from .models import (
    CorrenteDescascadores, CorrenteBrunidores, CorrentePolidores,
    Temperatura, Umidade, GrandezasEletricas
)

# Configuração das variáveis disponíveis
VARIAVEIS_CONFIG = {
    'corrente_descascadores': {
        'nome': 'Corrente Descascadores',
        'model': CorrenteDescascadores,
        'campo': 'corrente',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#4a9eff'
    },
    'corrente_brunidores': {
        'nome': 'Corrente Brunidores',
        'model': CorrenteBrunidores,
        'campo': 'corrente',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#ff922b'
    },
    'corrente_polidores': {
        'nome': 'Corrente Polidores',
        'model': CorrentePolidores,
        'campo': 'corrente',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#fab005'
    },
    'temperatura': {
        'nome': 'Temperatura',
        'model': Temperatura,
        'campo': 'temperatura',
        'unidade': '°C',
        'icone': 'bi-thermometer-half',
        'cor': '#ff8c42'
    },
    'umidade': {
        'nome': 'Umidade',
        'model': Umidade,
        'campo': 'umidade',
        'unidade': '%',
        'icone': 'bi bi-droplet-half',
        'cor': '#ffffff'
    },
}

# Grandezas Elétricas
GRANDEZAS_ELETRICAS = {
    'tensao_r': {
        'nome': 'Tensão R',
        'model': GrandezasEletricas,
        'campo': 'tensao_r',
        'unidade': 'V',
        'icone': 'bi-lightning',
        'cor': '#4a9eff'
    },
    'tensao_s': {
        'nome': 'Tensão S',
        'model': GrandezasEletricas,
        'campo': 'tensao_s',
        'unidade': 'V',
        'icone': 'bi-lightning',
        'cor': '#74c0fc'
    },
    'tensao_t': {
        'nome': 'Tensão T',
        'model': GrandezasEletricas,
        'campo': 'tensao_t',
        'unidade': 'V',
        'icone': 'bi-lightning',
        'cor': '#228be6'
    },
    'corrente_r': {
        'nome': 'Corrente R',
        'model': GrandezasEletricas,
        'campo': 'corrente_r',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#ff922b'
    },
    'corrente_s': {
        'nome': 'Corrente S',
        'model': GrandezasEletricas,
        'campo': 'corrente_s',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#fab005'
    },
    'corrente_t': {
        'nome': 'Corrente T',
        'model': GrandezasEletricas,
        'campo': 'corrente_t',
        'unidade': 'A',
        'icone': 'bi-lightning-charge',
        'cor': '#fcc419'
    },
    'potencia_ativa': {
        'nome': 'Potência Ativa',
        'model': GrandezasEletricas,
        'campo': 'potencia_ativa',
        'unidade': 'W',
        'icone': 'bi-bolt',
        'cor': '#12b886'
    },
    'potencia_reativa': {
        'nome': 'Potência Reativa',
        'model': GrandezasEletricas,
        'campo': 'potencia_reativa',
        'unidade': 'VAr',
        'icone': 'bi-bolt',
        'cor': '#20c997'
    },
    'fator_potencia': {
        'nome': 'Fator de Potência',
        'model': GrandezasEletricas,
        'campo': 'fator_potencia',
        'unidade': '',
        'icone': 'bi-graph-up',
        'cor': '#e64980'
    }
}

VARIAVEIS_CONFIG.update(GRANDEZAS_ELETRICAS)


def dashboard(request):
    """View principal do dashboard"""
    
    variavel_selecionada = request.GET.get('variavel', 'corrente_descascadores')
    variavel = VARIAVEIS_CONFIG.get(variavel_selecionada, VARIAVEIS_CONFIG['corrente_descascadores'])
    
    is_grandeza_eletrica = variavel_selecionada in GRANDEZAS_ELETRICAS
    
    model = variavel['model']
    campo = variavel['campo']
    
    data_inicio_raw = request.GET.get('inicio')
    data_fim_raw = request.GET.get('fim')
    servidor_filtro = request.GET.get('servidor')
    
    data_inicio = datetime.fromisoformat(data_inicio_raw) if data_inicio_raw else None
    data_fim = datetime.fromisoformat(data_fim_raw) if data_fim_raw else None
    
    servidores = model.objects.values_list('nome_servidor', flat=True).distinct().order_by('nome_servidor')
    queryset = model.objects.all()

    # Filtros primeiro
    if servidor_filtro:
        queryset = queryset.filter(nome_servidor=servidor_filtro)
    if data_inicio and data_fim:
        queryset = queryset.filter(timestamp__range=(data_inicio, data_fim))

    # Depois da filtragem, aplica ordenação (sem slice ainda)
    queryset = queryset.order_by('-timestamp')

    dados_servidores = {}
    todos_timestamps = []
    servidores_filtrados = [servidor_filtro] if servidor_filtro else servidores
    
    for servidor in servidores_filtrados:
        qs = queryset.filter(nome_servidor=servidor)[:100]  # slice só aqui
        registros = list(qs)[::-1]
        timestamps = [r.timestamp.strftime('%Y-%m-%d %H:%M:%S') for r in registros]
        valores = [float(getattr(r, campo)) for r in registros]
        if valores:
            dados_servidores[servidor] = {
                'timestamps': timestamps,
                'valores': valores,
                'atual': valores[-1],
                'max': max(valores),
                'min': min(valores),
                'media': sum(valores) / len(valores),
                'ultima': timestamps[-1]
            }
            todos_timestamps.extend(timestamps)
    
    todos_timestamps = sorted(list(set(todos_timestamps)))
    
    cores = [
        '#4a9eff', '#ff922b', '#fab005', '#ff8c42', '#12b886', 
        '#20c997', '#e64980', '#ffffff', '#228be6', '#74c0fc'
    ]
    
    datasets = []
    for idx, (servidor, dados) in enumerate(dados_servidores.items()):
        valores_map = dict(zip(dados['timestamps'], dados['valores']))
        valores_alinhados = [valores_map.get(ts) for ts in todos_timestamps]
        datasets.append({
            'label': servidor,
            'data': valores_alinhados,
            'borderColor': cores[idx % len(cores)],
            'backgroundColor': cores[idx % len(cores)] + '22',
            'fill': True,
            'tension': 0.4,
            'spanGaps': True
        })
    
    context = {
        'variavel_selecionada': variavel_selecionada,
        'variavel': variavel,
        'is_grandeza_eletrica': is_grandeza_eletrica,
        'servidores': servidores,
        'servidor_filtro': servidor_filtro,
        'data_inicio_raw': data_inicio_raw,
        'data_fim_raw': data_fim_raw,
        'dados_servidores': dados_servidores,
        'todos_timestamps': todos_timestamps,
        'datasets': datasets,
        'variaveis_config': VARIAVEIS_CONFIG,
        'grandezas_eletricas': GRANDEZAS_ELETRICAS,
        'agora': datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    }
    
    return render(request, 'index.html', context)
 

def exportar_csv(request):
    """Exporta dados da variável selecionada em formato CSV."""
    variavel_selecionada = request.GET.get('variavel', 'corrente_descascadores')
    variavel = VARIAVEIS_CONFIG.get(variavel_selecionada)

    if not variavel:
        return HttpResponse("Variável inválida.", status=400)

    model = variavel['model']
    campo = variavel['campo']

    # Filtra dados
    registros = model.objects.all().order_by('-timestamp')[:500]

    # Cria resposta CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{variavel_selecionada}.csv"'

    writer = csv.writer(response)
    writer.writerow(['Servidor', campo, 'Timestamp'])
    for r in registros:
        writer.writerow([r.nome_servidor, getattr(r, campo), r.timestamp])

    return response
