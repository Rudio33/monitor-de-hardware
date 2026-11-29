# Importação das bibliotecas
import psutil  # Informações da RAM e do processador
import winreg  # Acesso ao Registro do Windows
import pynvml  # Informações da GPU NVIDIA

# Inicializa a comunicação com o driver da NVIDIA
pynvml.nvmlInit()


# FUNÇÃO DA MEMÓRIA RAM
def memoria():

    # Coleta as informações da memória RAM
    ram = psutil.virtual_memory()

    # Dicionário da memória RAM
    return {
        # Memória total em GB
        "total": round(ram.total / 1000 ** 3, 2),

        # Memória disponível em GB
        "disponivel": round(ram.available / 1000 ** 3, 2),

        # Porcentagem de memória utilizada
        "utilizacao": ram.percent
    }


# FUNÇÃO DE IDENTIFICAÇÃO DO PROCESSADOR
def nome_cpu():

    # Abre a chave do Registro do Windows
    chave = winreg.OpenKey(
        winreg.HKEY_LOCAL_MACHINE,
        r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
    )

    # Obtém o nome comercial do processador
    nome = winreg.QueryValueEx(chave, "ProcessorNameString")[0]

    # Fecha a chave do Registro
    winreg.CloseKey(chave)

    # Retorna o nome do processador
    return nome


# FUNÇÃO DO PROCESSADOR
def processador():

    # Mede a utilização da CPU durante 1 segundo
    cpu = psutil.cpu_percent(interval=1)

    # Dicionário do processador
    return {
        # Nome do processador
        "nome": nome_cpu(),

        # Porcentagem de utilização
        "utilizacao": cpu,

        # Quantidade de núcleos físicos
        "nucleos": psutil.cpu_count(logical=False),

        # Quantidade de processadores lógicos
        "threads": psutil.cpu_count()
    }


# FUNÇÃO DA PLACA DE VÍDEO
def gpu():

    # Identifica a primeira GPU NVIDIA
    placa = pynvml.nvmlDeviceGetHandleByIndex(0)

    # Coleta as informações da memória de vídeo
    vram = pynvml.nvmlDeviceGetMemoryInfo(placa)

    # Dicionário da placa de vídeo
    return {
        # Nome comercial da GPU
        "nome": pynvml.nvmlDeviceGetName(placa),

        # Porcentagem de utilização
        "utilizacao": pynvml.nvmlDeviceGetUtilizationRates(placa).gpu,

        # Temperatura em graus Celsius
        "temperatura": pynvml.nvmlDeviceGetTemperature(placa, 0),

        # Memória de vídeo total em GB
        "vram_total": round(vram.total / 1000 ** 3, 2),

        # Memória de vídeo utilizada em GB
        "vram_utilizada": round(vram.used / 1000 ** 3, 2),

        # Memória de vídeo disponível em GB
        "vram_disponivel": round(vram.free / 1000 ** 3, 2)
    }


# FUNÇÃO PRINCIPAL DO MONITOR DE HARDWARE
def hardware():

    # Dicionário que reúne os dados de todos os componentes
    return {
        "ram": memoria(),
        "cpu": processador(),
        "gpu": gpu()
    }


