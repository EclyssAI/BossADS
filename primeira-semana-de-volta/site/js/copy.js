const COPY = {
  "q1": {
    "Q1_T7": {
      "label": "Nesta semana",
      "response": "Então a prioridade são as próximas 48 horas. Vamos olhar só para os primeiros dois dias.",
      "action": "AP_T7"
    },
    "Q1_T30": {
      "label": "Nos próximos 30 dias",
      "response": "Dá tempo de organizar a semana inteira, um dia de cada vez.",
      "action": "AP_T30"
    },
    "Q1_TND": {
      "label": "Ainda sem data",
      "response": "Antes de montar a semana, vale listar o que ainda falta confirmar.",
      "action": "AP_TND"
    },
    "Q1_SKIP": {
      "label": "Prefiro pular",
      "response": "Tudo bem. Vamos seguir com um passo que serve para qualquer data.",
      "action": "AP_SKIP"
    }
  },
  "q2": {
    "Q2_QUEM": {
      "label": "Quem cuida ou busca",
      "scene": "SCENE_QUEM",
      "action": "APR_QUEM",
      "free": "FREE_F1"
    },
    "Q2_HORA": {
      "label": "Horários e deslocamento",
      "scene": "SCENE_HORA",
      "action": "APR_HORA",
      "free": "FREE_F1"
    },
    "Q2_CUSTO": {
      "label": "Custos do cuidado",
      "scene": "SCENE_CUSTO",
      "action": "APR_CUSTO",
      "free": "FREE_F2"
    },
    "Q2_IMPREV": {
      "label": "Imprevistos",
      "scene": "SCENE_IMPREV",
      "action": "APR_IMPREV",
      "free": "FREE_F3"
    },
    "Q2_SKIP": {
      "label": "Prefiro pular",
      "scene": "SCENE_DEFAULT",
      "action": "APR_SKIP",
      "free": "FREE_F1"
    }
  },
  "actions": {
    "AP_T7": "Nas próximas 48 horas, confirme por mensagem quem cuida e quem busca nos dois primeiros dias. Só nos dois primeiros. O resto da semana pode esperar até amanhã.",
    "AP_T30": "Esta semana, preencha a grade dos cinco dias e escreva LACUNA em toda célula sem responsável. Uma lacuna escrita é mais fácil de resolver do que uma lacuna lembrada.",
    "AP_TND": "Escreva três linhas: a data provável de volta, o horário de trabalho previsto e a opção de cuidado em que você está pensando. Ao lado de cada uma, marque se já foi confirmada ou não.",
    "AP_SKIP": "Escolha um dia da sua primeira semana e anote quem leva, quem cuida e quem busca. Um dia completo já mostra onde estão as lacunas.",
    "APR_QUEM": "Em cada dia, escreva o nome de quem busca. Onde não houver nome, escreva LACUNA. Depois mande uma mensagem para uma pessoa sobre uma lacuna. Uma só.",
    "APR_HORA": "Some o tempo real do trajeto ao seu horário de saída e compare com o horário limite da busca. Anote a diferença em minutos. Esse número é o que você vai levar para a conversa com a creche, a cuidadora ou o trabalho.",
    "APR_CUSTO": "Para cada opção de cuidado, anote o valor que alguém disse para você, quem disse e quando. Onde ninguém disse, escreva \"não informado\" e mande hoje a pergunta.",
    "APR_IMPREV": "Complete a frase: \"Se ninguém puder buscar às [horário], a primeira pessoa para quem vou mandar mensagem é ____.\" Se não houver ninguém, escreva isso também. Saber que falta uma alternativa já é informação para agir.",
    "APR_SKIP": "Abra a ficha abaixo e preencha só a primeira linha. O resto pode vir depois."
  },
  "scenes": {
    "SCENE_QUEM": "16h12. Chega a mensagem: \"hoje não vou conseguir buscar\". Falta pouco mais de uma hora, e a pergunta é uma só: quem vai?",
    "SCENE_HORA": "Saída às 17h. Quarenta minutos de ônibus. A creche fecha às 17h30. No papel parece pouco. Na segunda-feira, são dez minutos que não existem.",
    "SCENE_CUSTO": "Três números anotados num canto: creche, cuidadora, vizinha. Nenhum deles foi confirmado por quem cobra. Ainda são palpites.",
    "SCENE_IMPREV": "6h50. A cuidadora avisa que hoje não vem. O plano B era \"dou um jeito na hora\". A hora chegou.",
    "SCENE_DEFAULT": "O expediente termina às 17h. A creche fecha às 17h30. O ônibus leva 40 minutos. A conta não fecha por dez minutos."
  },
  "samples": {
    "FREE_F1": [
      "Um dia na grade",
      "Dia:\nTrabalho (entrada e saída):\nQuem leva e a que horas:\nQuem cuida:\nQuem busca:\nLimite de busca:\nTrajeto em minutos:\nSaída + trajeto = chegada:\nFolga ou atraso:\nConfirmado ou suposição?",
      "Segunda, Dia 1 · Creche A até 17h30. Saída às 17h + 40 min de ônibus = 17h40. Busca: LACUNA."
    ],
    "FREE_F2": [
      "Comparar opções de cuidado",
      "Opção A:\nCusto e período:\nQuem informou:\nConfirmado?\n\nOpção B:\nCusto e período:\nQuem informou:\nConfirmado?",
      "Creche A · R$ 0, informado pela secretaria. Vaga confirmada. Cuidadora B · R$ 1.400/mês, informado por mensagem. Disponibilidade a confirmar."
    ],
    "FREE_F3": [
      "Plano B",
      "Se acontecer:\nHorário limite para agir:\nPrimeira mensagem para:\n\nQuando não há alternativa confirmada\nQuem posso perguntar:\nAté quando:\nSe ninguém confirmar, vou:",
      "Se a Vizinha C não puder buscar na terça, ela avisa até 14h. Às 15h, a primeira mensagem vai para a Cuidadora B."
    ],
    "FREE_LISTA": [
      "O que falta confirmar",
      "Data provável de volta — confirmada?\nHorário previsto — confirmado?\nOpção de cuidado — confirmada?",
      "Dia 1: segunda. Expediente das 8h às 17h. Creche A confirmada para o dia. Falta confirmar a busca de segunda às 17h30."
    ],
    "FREE_F1_2D": [
      "Os dois primeiros dias",
      "Dia 1\nDia:\nTrabalho (entrada e saída):\nQuem leva e a que horas:\nQuem cuida:\nQuem busca:\nLimite de busca:\nTrajeto em minutos:\nSaída + trajeto = chegada:\nFolga ou atraso:\nConfirmado ou suposição?\n\nDia 2\nDia:\nTrabalho (entrada e saída):\nQuem leva e a que horas:\nQuem cuida:\nQuem busca:\nLimite de busca:\nTrajeto em minutos:\nSaída + trajeto = chegada:\nFolga ou atraso:\nConfirmado ou suposição?",
      "Segunda, Dia 1 · Creche A até 17h30. Saída às 17h + 40 min de ônibus = 17h40. Busca: LACUNA. Terça: Vizinha C ainda precisa confirmar."
    ]
  },
  "enfoques": {
    "Q2_QUEM": "Comece pela linha “Quem busca”. ",
    "Q2_HORA": "Comece pela conta de horário. "
  }
};
