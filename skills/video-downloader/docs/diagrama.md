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
    dest -->|"Não falou de pasta, ou disse qual"| liveUrl{"Modo vídeo ou teto, e o URL ainda não está confirmado como VOD?"}
    liveUrl -->|"Não"| plan["Confirmar o plano numa frase. Pasta omitida é a padrão."]
    liveUrl -->|"Sim"| askVod["Perguntar: esperar VOD (recomendado), gravar agora, ou desde o início"]
    askVod -->|"Esperar VOD, recusa ou silêncio"| stopWait["Parar sem dl. Se esperou o VOD, repetir o pedido quando sair."]
    askVod -->|"Gravar agora ou desde o início"| planLive["Confirmar o plano. Live já autorizada."]
    plan --> extra{"Cookies, playlist ou live ainda sem autorização?"}
    planLive --> extraRest{"Cookies ou playlist ainda sem autorização?"}
    extra -->|"Não"| run["Executar dl"]
    extraRest -->|"Não"| run
    extra -->|"Sim"| askExtra["Perguntar essa autorização"]
    extraRest -->|"Sim"| askExtra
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
