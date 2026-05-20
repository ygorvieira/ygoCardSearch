# ygoCardSearch 🃏

Um buscador de cartas de Yu-Gi-Oh! via terminal, extremamente leve, rápido e projetado para rodar em um **Raspberry Pi 3** com **Alpine Linux**. 

O script consome a API pública do **YGOPRODeck** para retornar informações detalhadas sobre qualquer carta (Nome, Tipo, Atributo, Raça/Tipo, ATK, DEF, Nível/Classe e Texto Descritivo) instantaneamente no console.

A combinação do **Raspberry Pi 3** com o **Alpine Linux** é excelente para utilitários de terminal, pois o sistema operacional consome pouquíssima memória RAM e processamento, permitindo que a aplicação seja executada instantaneamente sem onerar o hardware.

---

## 🚀 Funcionalidades

- **Busca Rápida:** Encontre detalhes de qualquer carta apenas passando o nome como argumento.
- **Formatação Limpa:** Exibição estruturada das estatísticas da carta diretamente no console.
- **Baixíssimo Consumo:** Sem interface gráfica pesada ou dependências complexas. Ideal para conexões SSH ou uso direto em tty.
- **Tratamento de Erros:** Mensagens claras caso a carta não seja encontrada ou ocorra uma falha de conexão.

---

## 🛠️ Instalação no Alpine Linux

O Alpine Linux preza pelo minimalismo extremo. Em vez de instalar o gerenciador de pacotes `pip` do Python e compilar bibliotecas na placa ARM (o que consome muita CPU e memória), instalamos a biblioteca `requests` diretamente dos repositórios oficiais do Alpine de forma nativa e pré-compilada.

### 1. Atualizar a lista de pacotes
Acesse o terminal do seu Raspberry Pi e atualize os índices do gerenciador `apk`:
```bash
apk update
```

### 2. Instalar o Python 3 e a biblioteca Requests
Instale o interpretador Python e o pacote `py3-requests` nativo:
```bash
apk add python3 py3-requests
```

*(Opcional)* Caso queira clonar o repositório diretamente na placa usando Git:
```bash
apk add git
```

---

## ⚙️ Como Usar

### 1. Tornar o script executável
Como o script `ygo.py` já possui a declaração `#!/usr/bin/env python3` no topo, você pode torná-lo executável diretamente no sistema:
```bash
chmod +x ygo.py
```

### 2. Executar uma busca
Para buscar uma carta, execute o script passando o nome da carta entre aspas como argumento:
```bash
./ygo.py "Blue-Eyes White Dragon"
```

---

## ⚠️ Dica Crucial para Alpine OS: Modo Diskless (Run-from-RAM)

Se a sua instalação do Alpine Linux no Raspberry Pi estiver configurada no modo **Diskless** (onde o sistema operacional roda inteiramente na memória RAM para evitar corrupção de dados no cartão MicroSD), **quaisquer alterações feitas serão perdidas ao reiniciar**.

Isso inclui pacotes instalados com `apk` (como `py3-requests`), clonagens de repositórios ou alterações em arquivos.

Para garantir que tudo seja salvo permanentemente no cartão SD:
```bash
lbu commit -d
```
Execute o comando acima após instalar as dependências e clonar/configurar o script para que ele persista mesmo após quedas de energia ou reinicializações do Raspberry Pi.

---

## 📊 Exemplo de Saída no Terminal

```text
==================================================
Nome: Blue-Eyes White Dragon
Tipo de Card: Normal Monster
Atributo: LIGHT
Tipo: Dragon
ATK: 3000
DEF: 2500
Nível: 8
Texto: This legendary dragon is a powerful engine of destruction. Virtually invincible, very few have faced this awesome creature and lived to tell the tale.
==================================================
```

---
*Desenvolvido com foco em eficiência, simplicidade e amor por hardware retrô/embarcado!* 🐧⚡
