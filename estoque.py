from datetime import date, timedelta

def verificar_validade(data_validade, dias=7):
    hoje = date.today()

    if data_validade < hoje:
        return "Vencido"
    elif data_validade <= hoje + timedelta(days=dias):
        return "Próximo do vencimento"
    return "Dentro da validade"


def consultar_estoque(produtos):
    return produtos
