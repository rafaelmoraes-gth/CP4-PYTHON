#RM: 565075 Rafael Moraes Ribeiro dos Santos; RM:562112 Guilherme Andrade Amaral
#Sistema de facilitador para manutenção e vistoria de bikes para a Easy Bike
#Matéria: Computational Thinking with Python
#Professor: Allen Fernando Oberleitner Lima

import datetime

usuarios = []
bikes = []
vistorias = []
relatorios = []
sinistros = []
reparos = []
feedbacks = []

# Funções auxiliares

def validar_email(email):

   if "@" in email and "." in email:
       return True
   return False
def validar_senha(senha):

   if len(senha) < 8:
       return False
   tem_letra = False
   tem_numero = False
   for c in senha:
       if c.isalpha():
           tem_letra = True
       if c.isdigit():
           tem_numero = True
   return tem_letra and tem_numero
def usuario_por_email(email):
   for u in usuarios:
       if u[1] == email:
           return u
   return None
def vistoria_por_email(email):
   for v in vistorias:
       if v[0] == email:
           return v
   return None

# RF: Cadastro de usuário

def cadastrar_usuario():
   nome = input("Digite seu nome completo: ")
   email = input("Digite seu e-mail: ")
   senha = input("Digite sua senha: ")
   idade = int(input("Digite sua idade: "))
   if len(nome.split()) < 2 or not nome.replace(" ", "").isalpha():
       print(" Nome inválido. Deve ter pelo menos duas palavras, sem números ou símbolos.")
       return
   if not validar_email(email):
       print(" E-mail inválido.")
       return
   for u in usuarios:
       if u[1] == email:
           print(" Este e-mail já está cadastrado.")
           return
   if not validar_senha(senha):
       print(" Senha fraca. Use maiúscula, minúscula, número e símbolo.")
       return
   if idade < 18:
       print(" Idade mínima é 18 anos.")
       return
   usuarios.append([nome, email, senha, idade, False])  # termos aceitos = False
   print(" Usuário cadastrado com sucesso!")

# RF: Aceitar termos

def aceitar_termos(email):
   u = usuario_por_email(email)
   if u:
       u[4] = True
       print(" Termos aceitos com sucesso!")
   else:
       print(" Usuário não encontrado.")

# RF: Cadastro da bike

def cadastrar_bike(email):
   u = usuario_por_email(email)
   if not u:
       print(" Usuário não encontrado.")
       return
   numero_serie = input("Número de série: ")
   modelo = input("Modelo: ")
   nota_fiscal = input("Nota Fiscal: ")
   preco = input("Preço: ")
   if not numero_serie or not modelo or not nota_fiscal or not preco:
       print(" Todos os campos são obrigatórios.")
       return
   bikes.append([email, numero_serie, modelo, nota_fiscal, preco])
   print(" Bike cadastrada com sucesso!")

# RF: Agendar Vistoria

def agendar_vistoria(email):
   u = usuario_por_email(email)
   if not u:
       print(" Usuário não encontrado.")
       return
   if not u[4]:
       print(" Você deve aceitar os termos antes de agendar a vistoria.")
       return
   data_str = input("Digite a data da vistoria (dd/mm/aaaa): ")
   try:
       data = datetime.datetime.strptime(data_str, "%d/%m/%Y")
   except ValueError:
       print(" Data inválida. Use o formato dd/mm/aaaa.")
       return
   v = vistoria_por_email(email)
   if v:
       print(" Já existe uma vistoria registrada para este usuário.")
       return
   vistorias.append([email, data, "agendada"])
   print(f" Vistoria agendada para {data.strftime('%d/%m/%Y')}.")

# RF: Registrar Vistoria (nova função)

def registrar_vistoria(email):
   v = vistoria_por_email(email)
   if not v:
       print(" Nenhuma vistoria agendada para este usuário.")
       return
   if v[2] != "agendada":
       print(" A vistoria já foi registrada ou está em outro status.")
       return
   v[2] = "concluída"
   print(f" Vistoria do usuário {email} foi concluída com sucesso!")

# RF: Interrupção da vistoria

def interromper_vistoria(email):
   v = vistoria_por_email(email)
   if v and v[2] == "em andamento":
       v[2] = "interrompida"
       print(" Vistoria interrompida, dados salvos para retomada.")
   else:
       print(" Nenhuma vistoria em andamento para este usuário.")

# RF: Emissão de relatório

def emitir_relatorio(email):
   v = vistoria_por_email(email)

   if not v or v[2] != "concluída":
       print(" Relatório só pode ser emitido após conclusão da vistoria.")
       return
   status = input("Status da vistoria (em análise/aprovada/reprovada): ")
   if status not in ["em análise", "aprovada", "reprovada"]:
       print(" Status inválido.")
       return
   relatorios.append([email, status, datetime.datetime.now()])
   print(f" Relatório emitido! Enviado para {email} status: {status}")

# RF: Feedback da vistoria

def feedback_vistoria(email):
   comentario = input("Digite seu feedback sobre a vistoria: ")
   feedbacks.append([email, comentario])
   print(" Feedback registrado com sucesso.")

# RF: Acionamento de sinistro

def acionar_sinistro(email):
   v = vistoria_por_email(email)
   if not v:
       print(" Usuário não possui vistoria registrada.")
       return
   dias_passados = (datetime.datetime.now() - v[1]).days
   if dias_passados > 30:
       print(" Prazo de 30 dias após vistoria expirado.")
       return
   sinistros.append([email, datetime.datetime.now()])
   print(" Sinistro acionado com sucesso!")

# RF: Acionamento de reparo

def acionar_reparo(email):
   reparos.append([email, datetime.datetime.now(), "pendente", "técnico credenciado"])
   print("🔧 Reparo acionado, será executado em até 24h por técnico credenciado.")

# RF: Finalizar pedido

def finalizar_pedido(email):
   v = vistoria_por_email(email)
   if not v or v[2] != "concluída":
       print(" Não é possível finalizar, vistoria ainda não concluída.")
       return
   print(f" Pedido finalizado com sucesso para {email}.")

# RF: Interface intuitiva (menu)

def menu():
   while True:
       print("\n===== MENU =====")
       print("1 - Cadastrar Usuário")
       print("2 - Aceitar Termos")
       print("3 - Cadastrar Bike")
       print("4 - Agendar Vistoria")
       print("5 - Registrar Vistoria")
       print("6 - Interromper Vistoria")
       print("7 - Emitir Relatório")
       print("8 - Feedback da Vistoria")
       print("9 - Acionar Sinistro")
       print("10 - Acionar Reparo")
       print("11 - Finalizar Pedido")
       print("0 - Sair")
       opcao = input("Escolha: ")
       if opcao == "1":
           cadastrar_usuario()
       elif opcao == "2":
           email = input("Digite seu e-mail: ")
           aceitar_termos(email)
       elif opcao == "3":
           email = input("Digite seu e-mail: ")
           cadastrar_bike(email)
       elif opcao == "4":
           email = input("Digite seu e-mail: ")
           agendar_vistoria(email)
       elif opcao == "5":
           email = input("Digite seu e-mail: ")
           registrar_vistoria(email)
       elif opcao == "6":
           email = input("Digite seu e-mail: ")
           interromper_vistoria(email)
       elif opcao == "7":
           email = input("Digite seu e-mail: ")
           emitir_relatorio(email)
       elif opcao == "8":
           email = input("Digite seu e-mail: ")
           feedback_vistoria(email)
       elif opcao == "9":
           email = input("Digite seu e-mail: ")
           acionar_sinistro(email)
       elif opcao == "10":
           email = input("Digite seu e-mail: ")
           acionar_reparo(email)
       elif opcao == "11":
           email = input("Digite seu e-mail: ")
           finalizar_pedido(email)
       elif opcao == "0":
           print(" Obrigado por utilizar o sistema. Até logo!")
           break
       else:
           print(" Opção inválida!")

# Programa Principal

menu()