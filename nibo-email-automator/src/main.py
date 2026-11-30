import logging
from src.nibo_client import RouteRequest
from src.config import CLIENTES, CLIENTES_EMAILS
from typing import Any
from logs.authentication_logs import NiboAuthError 
from src.userful.generating_documents import generate_reports
from src.send_email import SendEmail



def main():
  data_client: list[dict[str, Any]] = []
  file_path: str = ""
  i: int = 0
  email = SendEmail()

  for client in CLIENTES:
    emails = CLIENTES_EMAILS.get(client, [])
    if not emails:
      logging.warning(f"Nenhum e-mail cadastrado para {client}, pulando envio.")
      continue

    try:
      data_client = RouteRequest(client).routes_requests()
      file_path = generate_reports(data_client, client)
      email.send_email(file_path, client, emails)
    except NiboAuthError as error:
      logging.error(f"Erro na autenticacao ({client}): {error}")
      continue

    # TODO: send the generated report PDFs to clients via WhatsApp/email
  
if __name__=='__main__':
  main()