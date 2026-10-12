# Fluxo

Fonte do protocolo. O quadro remoto da outra skill não faz parte desta unidade.

```mermaid
flowchart TD
    start["Pedido"] --> link{"A mensagem tem o link?"}
    link -->|"Não"| askUrl["Perguntar o link"]
    askUrl --> link
    link -->|"Sim"| mode{"A mensagem tem o modo?"}
    mode -->|"Não"| askMode["Perguntar o modo. Cinco opções. Vídeo MKV é a recomendada."]
    askMode --> mode
    mode -->|"Sim"| dest{"Pediu outra pasta sem dizer qual?"}
    dest -->|"Sim"| askDir["Perguntar a pasta, com a padrão recomendada"]
    askDir --> dest
    dest -->|"Não falou de pasta, ou disse qual"| plan["Confirmar o plano numa frase. Pasta omitida é a padrão."]
    plan --> extra{"Cookies, playlist ou live ainda sem autorização?"}
    extra -->|"Não"| run["Executar dl"]
    extra -->|"Sim"| askExtra["Perguntar essa autorização"]
    askExtra --> kind{"Qual autorização?"}
    kind -->|"Playlist"| decidedPl{"Autorizou a playlist?"}
    kind -->|"Cookies ou live"| decidedOther{"Autorizou?"}
    decidedPl -->|"Sim"| run
    decidedPl -->|"Não"| single["Um item só, ou parar"]
    decidedPl -->|"Sem resposta"| askExtra
    decidedOther -->|"Sim"| run
    decidedOther -->|"Não"| stop["Parar"]
    decidedOther -->|"Sem resposta"| askExtra
```
