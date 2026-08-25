const subcategorias = {

    energia: [
        {
            valor: "oscilacao",
            nome: "Oscilação"
        },
        {
            valor: "falta_residencia",
            nome: "Falta de energia na residência"
        },
        {
            valor: "falta_rua",
            nome: "Falta de energia na rua"
        }
    ],

    risco: [
        {
            valor: "incendio",
            nome: "Incêndio"
        },
        {
            valor: "acidente_com_vitima",
            nome: "Acidente com vítima"
        }
    ],

    faturamento: [
        {
            valor: "conta_nao_recebida",
            nome: "Conta não recebida"
        },
        {
            valor: "cobranca_indevida",
            nome: "Cobrança indevida"
        },
        {
            valor: "negociacao",
            nome: "Negociação"
        }
    ],

    cadastro: [
        {
            valor: "alteracao_endereco",
            nome: "Alteração de endereço"
        },
        {
            valor: "alteracao_dados",
            nome: "Alteração de dados"
        }
    ],

    outro: []
};


const categoria = document.getElementById("categoria");
const subcategoria = document.getElementById("subcategoria");
const formulario = document.getElementById("ticketForm");
const resultado = document.getElementById("resultado");


// ==========================================
// SELEÇÃO DE SUBCATEGORIA
// ==========================================

categoria.addEventListener("change", function () {

    const categoriaSelecionada = categoria.value;

    subcategoria.innerHTML = "";

    if (!categoriaSelecionada) {

        subcategoria.innerHTML =
            '<option value="">Selecione primeiro uma categoria</option>';

        return;
    }

    const opcoes = subcategorias[categoriaSelecionada];

    if (opcoes.length === 0) {

        subcategoria.innerHTML =
            '<option value="outro">Outro</option>';

        return;
    }

    subcategoria.innerHTML =
        '<option value="">Selecione uma subcategoria</option>';

    opcoes.forEach(function (opcao) {

        const option = document.createElement("option");

        option.value = opcao.valor;
        option.textContent = opcao.nome;

        subcategoria.appendChild(option);
    });
});


// ==========================================
// CRIAR CHAMADO
// ==========================================

formulario.addEventListener("submit", async function (event) {

    event.preventDefault();

    const dados = {

        cliente: document.getElementById("cliente").value,

        problema: document.getElementById("problema").value,

        categoria: categoria.value,

        subcategoria: subcategoria.value
    };


    try {

        const resposta = await fetch(
            "http://127.0.0.1:8000/tickets",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(dados)
            }
        );


        const resultadoAPI = await resposta.json();


        if (!resposta.ok) {

            resultado.innerHTML =
                "<p>Erro ao criar chamado.</p>";

            return;
        }


        resultado.innerHTML = `

            <h3>Chamado criado!</h3>

            <p>
                <strong>Protocolo:</strong>
                ${resultadoAPI.protocolo}
            </p>

            <p>
                <strong>Prioridade:</strong>
                ${resultadoAPI.prioridade}
            </p>

            <p>
                <strong>Status:</strong>
                ${resultadoAPI.status}
            </p>

        `;


        formulario.reset();


        subcategoria.innerHTML =
            '<option value="">Selecione primeiro uma categoria</option>';


    } catch (erro) {

        resultado.innerHTML =
            "<p>Não foi possível conectar com o servidor.</p>";

    }

});


// ==========================================
// BUSCAR CHAMADO POR PROTOCOLO
// ==========================================

const protocoloBusca =
    document.getElementById("protocoloBusca");

const buscarTicket =
    document.getElementById("buscarTicket");

const resultadoBusca =
    document.getElementById("resultadoBusca");


buscarTicket.addEventListener("click", async function () {

    const protocolo = protocoloBusca.value;


    if (!protocolo) {

        resultadoBusca.innerHTML =
            "<p>Digite um protocolo.</p>";

        return;
    }


    try {

        const resposta = await fetch(
            `http://127.0.0.1:8000/tickets/${protocolo}`
        );


        const ticket = await resposta.json();


        if (!resposta.ok || ticket.message) {

            resultadoBusca.innerHTML =
                "<p>Chamado não encontrado.</p>";

            return;
        }


        resultadoBusca.innerHTML = `

            <div class="ticket-consulta">

                <h3>Chamado encontrado</h3>

                <p>
                    <strong>Protocolo:</strong>
                    ${ticket.protocolo}
                </p>

                <p>
                    <strong>Cliente ID:</strong>
                    ${ticket.cliente_id}
                </p>

                <p>
                    <strong>Problema:</strong>
                    ${ticket.problema}
                </p>

                <p>
                    <strong>Categoria:</strong>
                    ${ticket.categoria}
                </p>

                <p>
                    <strong>Subcategoria:</strong>
                    ${ticket.subcategoria}
                </p>

                <p>
                    <strong>Prioridade:</strong>
                    ${ticket.prioridade}
                </p>

                <p>
                    <strong>Status:</strong>
                    ${ticket.status}
                </p>

            </div>

        `;


    } catch (erro) {

        resultadoBusca.innerHTML =
            "<p>Não foi possível conectar com o servidor.</p>";

    }

});