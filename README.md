# Fretamento Seguro: Sistema de Logística Conectada (Desafio 2)

Projeto final de IoT para monitorar uma frota de caminhões refrigerados que transportam perecíveis. Cada caminhão envia a temperatura do baú, a vibração do motor e a localização para a nuvem, com criptografia. Um **dashboard em tempo real** mostra a frota, e uma IA prevê falhas mecânicas antes que elas aconteçam.

**Aluno:** Bernardo Ghenov Paiva  
**Curso:** Engenharia de Software, 8º período

**Painel online (Cloudflare Pages):** https://fretamento-seguro.pages.dev

## O que tem neste repositório

| Pasta / arquivo | Conteúdo |
| --- | --- |
| `relatorio/` | Relatório técnico em PDF: nuvem, segurança e LGPD, IA preditiva, casos de uso, industrialização e modelo de negócio |
| `painel/index.html` | Protótipo funcional do dashboard em tempo real, com 6 caminhões simulados (publicado em https://fretamento-seguro.pages.dev) |
| `video/Fretamento_Seguro_Bernardo.mp4` | Vídeo de apresentação animado (cerca de 6 min e 36 s, com narração em voz neural) |
| `video/codigo-fonte/` | Scripts em Python usados para gerar o vídeo |

## Resumo das escolhas

| Módulo | Escolha |
| --- | --- |
| 6. Nuvem e Plataforma IoT | Priorizar o dashboard em tempo real. Sem ver a temperatura da carga agora, a empresa perde perecíveis hoje. O OTA fica para a 2ª fase. |
| 7. Segurança e LGPD | MQTT sobre TLS (porta 8883), certificado X.509 único por caminhão, nenhuma senha no código, Secure Boot e minimização de dados |
| 8. IA e gêmeos digitais | Detecção de anomalia mais previsão de vida útil a partir da vibração e da temperatura; gêmeo digital de cada caminhão |
| 9. Casos de uso | Saúde Conectada (IoMT): cadeia de frio de vacinas, insulina e sangue |
| 10. Industrialização | PCB própria de grau automotivo e homologação na Anatel antes de vender |

## Como usar o painel

Abra `painel/index.html` no navegador; não precisa instalar nada. A simulação roda sozinha:

- depois de uns 20 segundos, o caminhão **FRT-03** fica com a porta do baú aberta e gera um alerta crítico;
- em cerca de 1 minuto e meio, a IA avisa sobre o desgaste do motor do **FRT-05**;
- clique em qualquer caminhão para ver os gráficos dele.

Todos os dados são simulados, e os motoristas aparecem só com as iniciais (minimização de dados, LGPD).

Projeto anterior (Desafio 1): https://github.com/Bernardo1Paiva/termometro-inteligente-vacinas
