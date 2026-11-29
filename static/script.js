
async function atualizar() {

    try {

        // Solicita os dados ao servidor Flask
        const resposta = await fetch("/hardware");

        // Verifica se a requisição foi bem-sucedida
        if (!resposta.ok) {
            throw new Error("Erro na requisição");
        }

        // Converte o JSON em um objeto JavaScript
        const dados = await resposta.json();


        // PROCESSADOR (CPU)

        document.getElementById("nome-cpu").textContent = dados.cpu.nome;

        document.getElementById("uso-cpu").textContent = dados.cpu.utilizacao + "%";

        document.getElementById("nucleos-cpu").textContent = "Núcleos: " + dados.cpu.nucleos;

        document.getElementById("threads-cpu").textContent = "Threads: " + dados.cpu.threads;

        // Atualiza a barra da CPU
        document.getElementById("barra-cpu").value = dados.cpu.utilizacao;


        // MEMÓRIA RAM

        document.getElementById("total-ram").textContent = "Total: " + dados.ram.total + " GB";

        document.getElementById("uso-ram").textContent = dados.ram.utilizacao + "%";

        document.getElementById("ram-disponivel").textContent = "Disponível: " + dados.ram.disponivel + " GB";

        // Atualiza a barra da RAM
        document.getElementById("barra-ram").value = dados.ram.utilizacao;


        // PLACA DE VÍDEO (GPU)

        document.getElementById("nome-gpu").textContent = dados.gpu.nome;

        document.getElementById("uso-gpu").textContent = dados.gpu.utilizacao + "%";

        document.getElementById("temperatura-gpu").textContent = "Temperatura: " + dados.gpu.temperatura + " °C";

        // Atualiza a barra da GPU
        document.getElementById("barra-gpu").value = dados.gpu.utilizacao;


        // MEMÓRIA DE VÍDEO (VRAM)

        document.getElementById("total-vram").textContent = "Total: " + dados.gpu.vram_total + " GB";

        document.getElementById("uso-vram").textContent = "Utilizada: " + dados.gpu.vram_utilizada + " GB";

        document.getElementById("vram-disponivel").textContent = "Disponível: " + dados.gpu.vram_disponivel + " GB";

        // Calcula a porcentagem de utilização da VRAM
        const porcentagemVram = (dados.gpu.vram_utilizada / dados.gpu.vram_total) * 100;

        // Atualiza a barra da VRAM
        document.getElementById("barra-vram").value = porcentagemVram;


        // STATUS DO SERVIDOR

        document.getElementById("status").textContent = "● ONLINE";

        document.getElementById("status").classList.remove("offline");

    } catch (erro) {

        // Caso ocorra um erro de comunicação
        console.error(erro);

        document.getElementById("status").textContent = "● OFFLINE";

        document.getElementById("status").classList.add("offline");

    }

    // Agenda a próxima atualização
    setTimeout(atualizar, 1000);
}

// Inicia o monitoramento
atualizar();
