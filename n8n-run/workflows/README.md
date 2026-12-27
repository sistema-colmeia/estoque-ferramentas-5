# Workflows do n8n — Kit Destrava-Venda

## `kit-lancamento-esqueleto.json` — RASCUNHO

Esqueleto de automação pra **fase de lançamento** do Kit Destrava-Venda (o Kit ainda é protótipo — nada aqui está ativo nem conectado a serviço real):

**Webhook (pagamento confirmado)** → **Dados do comprador** (nome, e-mail, WhatsApp) → **Conceder acesso ao painel** → **Registrar venda** → **Avisar o Hiago**

- Todos os passos são **placeholders**: os nós de ação são nós Code que só repassam/montam os dados, com comentários do que substituir na fase de lançamento. **Nenhuma credencial real**, nenhum envio real, nenhum destino real.
- Pra usar: importar o JSON no n8n (Workflows → Import from File) quando o lançamento for montado, e então trocar cada placeholder pelo nó real (webhook da plataforma de checkout, HTTP pro painel, planilha/CRM, canal de aviso).
- Decisão do Hiago que o fluxo respeita: a entrega do Kit é **acesso ao painel** (login), não arquivos — reembolso = acesso bloqueado.

## O n8n desta máquina

- Instalado em `~/workspace/github-tools/n8n-run/` (pacote oficial do npm, v2.50.9 — testado em 2026-12-12: subiu na porta 5678 e respondeu `/healthz` HTTP 200; foi desligado limpo depois do teste).
- **Não fica rodando sozinho:** sobe a pedido do Hiago, em ~1 minuto.
- A interface roda dentro desta VM (localhost:5678) — quem opera é o Muse, a pedido dele pelo chat; o celular dele não alcança esse endereço sozinho.
- A conta de dono (primeiro acesso) ainda não foi criada.
- Nós comuns (webhook, agendamento, integrações) funcionam sem custo; **nós de IA (OpenAI e afins) exigiriam chave de API paga do próprio Hiago** — nenhuma chave está configurada.

*Criado em 2026-12-12, na autorização permanente do Hiago de operar tudo que for útil das ferramentas do GitHub.*
