
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


class N8NIntegracao:

    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    def enviar(self, dados):
        try:
            corpo = json.dumps(dados).encode("utf-8")

            requisicao = Request(
                self.webhook_url,
                data=corpo,
                headers={"Content-Type": "application/json"},
                method="POST"
            )

            # Aguarda o n8n concluir o fluxo e responder
            with urlopen(requisicao, timeout=60) as resposta:
                resultado = resposta.read().decode("utf-8")

            if not resultado.strip():
                return {
                    "sucesso": False,
                    "erro": "O n8n retornou uma resposta vazia."
                }

            try:
                resultado = json.loads(resultado)
            except json.JSONDecodeError:
                return {
                    "sucesso": False,
                    "erro": "O n8n retornou uma resposta inválida.",
                    "resposta": resultado
                }

            # Aceita também uma resposta em formato de lista
            if isinstance(resultado, list):
                resultado = resultado[0] if resultado else {}

            # Confirma a criação pelo ID do evento
            if isinstance(resultado, dict) and resultado.get("id"):
                return {
                    "sucesso": True,
                    "resposta": resultado,
                    "evento": {
                        "id": resultado.get("id"),
                        "titulo": resultado.get("summary"),
                        "inicio": resultado.get("start"),
                        "fim": resultado.get("end"),
                        "link": resultado.get("htmlLink")
                    }
                }

            return {
                "sucesso": False,
                "erro": "O Google Calendar não confirmou a criação do evento.",
                "resposta": resultado
            }

        except HTTPError as erro:
            detalhes = erro.read().decode("utf-8", errors="replace")

            return {
                "sucesso": False,
                "erro": f"Erro HTTP {erro.code}: {detalhes}"
            }

        except URLError as erro:
            return {
                "sucesso": False,
                "erro": f"Não foi possível conectar ao n8n: {erro.reason}"
            }

        except TimeoutError:
            return {
                "sucesso": False,
                "erro": "O n8n demorou demais para responder."
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "erro": str(erro)
            }


URL_N8N = "http://localhost:5678/webhook/bloom-comando"

n8n = N8NIntegracao(URL_N8N)
