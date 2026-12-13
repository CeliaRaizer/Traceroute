# Traceroute – Rastreamento de Rotas em Python

## 📌 Sobre o projeto

Este projeto foi desenvolvido como atividade prática da disciplina de Redes de Computadores, com o objetivo de compreender o funcionamento do rastreamento de rotas em redes utilizando o protocolo **ICMP (Internet Control Message Protocol)**.

A aplicação implementa um programa semelhante ao comando `traceroute` (Linux) ou `tracert` (Windows), permitindo identificar os roteadores intermediários pelos quais os pacotes passam até alcançar um determinado destino.

Para realizar esse rastreamento, o programa utiliza o campo **TTL (Time To Live)** dos pacotes IP, aumentando seu valor gradualmente a cada tentativa para identificar os diferentes saltos da rota.

## 🎯 Objetivos

- Compreender o funcionamento do protocolo ICMP.
- Implementar a criação e o envio de pacotes ICMP utilizando sockets RAW.
- Entender a função do TTL no encaminhamento de pacotes IP.
- Identificar os roteadores intermediários de uma comunicação.
- Calcular o tempo de ida e volta (RTT) de cada salto.
- Identificar quando o destino é alcançado.
- Interpretar mensagens ICMP de tempo excedido e destino inalcançável.
- Consultar os nomes dos roteadores por meio de DNS reverso.
- Implementar timeout para pacotes sem resposta.

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Socket:** comunicação de rede utilizando sockets RAW.
- **Struct:** montagem e manipulação de cabeçalhos binários.
- **Select:** monitoramento da disponibilidade de leitura do socket.
- **Time:** controle de tempo e cálculo de RTT.
- **Binascii:** biblioteca importada para manipulação de dados binários.

## ⚙️ Funcionamento

O programa realiza o rastreamento da rota até o destino informado, utilizando requisições ICMP e diferentes valores de TTL.

### Etapas do processo

1. **Resolução do destino:** converte o nome do domínio informado para um endereço IPv4.
2. **Criação do pacote ICMP:** monta uma mensagem Echo Request contendo cabeçalho, identificador, sequência e timestamp.
3. **Configuração do TTL:** define inicialmente o TTL como 1.
4. **Envio do pacote:** envia a requisição ICMP ao destino.
5. **Recebimento da resposta:** aguarda uma resposta do roteador ou do destino.
6. **Identificação do salto:** interpreta o tipo da mensagem ICMP recebida.
7. **Cálculo do RTT:** calcula o tempo de ida e volta em milissegundos.
8. **Identificação do roteador:** apresenta o endereço IP e tenta consultar seu nome por DNS reverso.
9. **Próximo salto:** aumenta o TTL e repete o processo até alcançar o destino ou atingir o limite de tentativas.

## 📡 Interpretação das mensagens ICMP

O programa identifica três tipos principais de mensagens ICMP:

| Tipo ICMP | Mensagem | Significado |
|---|---|---|
| 0 | Echo Reply | O destino respondeu à requisição. |
| 3 | Destination Unreachable | O destino ou recurso da comunicação está inalcançável. |
| 11 | Time Exceeded | O TTL do pacote foi excedido durante o encaminhamento. |

**Como funciona a identificação dos roteadores?**

- Quando o TTL chega a zero em um roteador intermediário, ele pode retornar uma mensagem ICMP do tipo 11.
- O programa identifica o endereço IP desse roteador e calcula o RTT.
- Quando recebe uma mensagem ICMP do tipo 0, identifica que o destino foi alcançado.
- Caso receba uma mensagem do tipo 3, informa que o destino está inalcançável e encerra o rastreamento.

## ⏱️ Configurações do programa

O código utiliza as seguintes configurações:

| Configuração | Valor | Descrição |
|---|---|---|
| `MAX_HOPS` | 30 | Número máximo de saltos percorridos. |
| `TIMEOUT` | 2 segundos | Tempo máximo de espera por resposta. |
| `TRIES` | 2 | Quantidade de tentativas por salto. |
| TTL inicial | 1 | Primeiro valor utilizado no rastreamento. |

O TTL é incrementado gradualmente até que o destino seja alcançado ou o limite máximo de saltos seja atingido.

## 🔎 Consulta de nomes dos roteadores

Além de apresentar os endereços IP dos roteadores encontrados, o programa utiliza a função `gethostbyaddr()` para realizar uma consulta de DNS reverso.

Essa consulta tenta obter o nome associado ao endereço IP identificado.

Quando não é possível encontrar um nome correspondente, o programa apresenta a mensagem `Nome não encontrado`.

## ▶️ Como executar

### Pré-requisitos

- Python 3 instalado.
- Sistema operacional com suporte a sockets RAW.
- Permissão administrativa para criar sockets RAW.

**Observação:** no Windows, execute o terminal ou o Visual Studio Code como administrador, quando necessário.

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/Traceroute.git
```

### 2. Acessar a pasta do projeto

```bash
cd Traceroute
```

### 3. Executar o programa

Para realizar o rastreamento utilizando o destino padrão (`google.com`):

```bash
python traceroute.py
```

Também é possível informar outro domínio ou endereço IP:

```bash
python traceroute.py google.com
```

Outros exemplos:

```bash
python traceroute.py www.yahoo.co.jp
python traceroute.py www.anu.edu.au
python traceroute.py www.heise.de
```

## 📊 Resultado esperado

Durante a execução, o programa apresenta os saltos identificados, seus respectivos endereços IP, nomes dos roteadores (quando disponíveis) e tempos de resposta.

Exemplo ilustrativo:

```text
Traceroute para google.com (142.xxx.xxx.xxx)

  1    rtt=5 ms     192.168.0.1 (roteador.local)
  2    rtt=12 ms    10.0.0.1 (Nome não encontrado)
  3    rtt=18 ms    200.xxx.xxx.xxx (roteador.exemplo)
  4    rtt=25 ms    142.xxx.xxx.xxx (google.com) - Destino alcançado
```

Quando não há resposta dentro do tempo limite, o programa apresenta:

```text
1    *        *        *    Request timed out.
```

Os resultados variam conforme a rede utilizada, a rota até o destino e a disponibilidade de respostas ICMP dos roteadores.

## 📚 Conceitos aplicados

| Conceito | Descrição |
|---|---|
| ICMP | Protocolo utilizado para mensagens de controle e diagnóstico de rede. |
| TTL | Campo do pacote IP que limita a quantidade de saltos. |
| Traceroute | Técnica utilizada para identificar os roteadores intermediários de uma rota. |
| Socket RAW | Permite trabalhar diretamente com pacotes de rede. |
| Echo Request | Mensagem ICMP enviada para solicitar uma resposta. |
| Echo Reply | Resposta ICMP recebida do destino. |
| Time Exceeded | Mensagem enviada quando o TTL do pacote é excedido. |
| Destination Unreachable | Mensagem que indica que o destino não pode ser alcançado. |
| RTT | Tempo necessário para a mensagem ir até o roteador e retornar. |
| DNS reverso | Consulta que tenta identificar o nome associado a um endereço IP. |
| Timeout | Limite de tempo de espera por uma resposta. |

## 🎓 Aprendizados

Com o desenvolvimento desta atividade, foi possível compreender na prática como funciona o rastreamento de rotas em redes utilizando o protocolo ICMP.

A implementação permitiu aprofundar os conhecimentos sobre TTL, sockets RAW, montagem de pacotes, interpretação de mensagens ICMP e cálculo de RTT.

Também foi possível observar como os roteadores participam do encaminhamento dos pacotes e como ferramentas como `traceroute` ajudam a analisar o caminho percorrido por uma comunicação até seu destino.

---

**Disciplina:** Redes de Computadores  
**Linguagem:** Python  
**Protocolo:** ICMP  
**Atividade:** Traceroute
