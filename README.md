# video-de-inicio-da-promocao

Trecho de abertura da promoção no Reel da Ótica Mabe: 29 s, 1080x1920, 30 quadros por segundo, com legenda e faixas. Só voz, sem música.

- `mabe-inicio-promocao.mp4`: trecho pronto.
- `monta.py`: legendas, faixas, cores e aproximações, com os tempos de cada palavra.
- `montar.sh`: gera o vídeo de novo a partir do clipe original, que não está neste repositório.

## Onde encaixa

Aos 14,1 s da versão 2 do Reel, depois que ela senta no sofá e antes de abrir a caixa. A trilha do Reel precisa ser estendida por baixo do trecho.

## Gerar de novo

```bash
pip install -r requirements.txt
./montar.sh clipe-original.mp4
```

Para ver só alguns quadros sem gerar tudo, depois que `trabalho/src.rgb` existir: `python3 monta.py fotos 2.5 10.2 22.8`. Os tempos são do clipe original, em segundos.

## Padrão visual

- Preto `#000000`, amarelo `#FFB400` e branco.
- Faixas em League Spartan 800. Legenda em Bebas Neue 78 px, com a palavra falada em amarelo.
- A legenda some enquanto há faixa na tela, e nada cobre o rosto.
- Só entra texto que ela fala.
