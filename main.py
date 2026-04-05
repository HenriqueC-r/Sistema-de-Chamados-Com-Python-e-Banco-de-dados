import mysql.connector


conexao = mysql.connector.connect(
   host="localhost",
   user="root",
   password="",
   database="Guincho"
)


cursor = conexao.cursor()


while True:
   print("\n--- Sistema de Chamados ---")
   print("1 - Novo Chamado")
   print("2 - Ver Chamados")
   print("3 - Atualizar Status")
   print("4 - Sair")
   print()


   opcao = input("Escolha uma opção: ")


   if opcao == "1":
       cliente = input("Cliente: ")
       problema = input("Problema: ")


       sql = "INSERT INTO chamados (cliente, problema, status) VALUES (%s, %s, %s)"
       valores = (cliente, problema, "Pendente")


       cursor.execute(sql, valores)
       conexao.commit()


       print("Chamado cadastrado com sucesso!")


   elif opcao == "2":
       cursor.execute("SELECT * FROM chamados")
       chamados = cursor.fetchall()


       for chamado in chamados:
           print(f"ID: {chamado[0]}, Cliente: {chamado[1]}, Problema: {chamado[2]}, Status: {chamado[3]}")
  
   elif opcao == "3":
       id_chamado = input("ID do chamado: ")
       novo_status = input("Novo status (Pendente/Finalizado): ")


       sql = "UPDATE chamados SET status = %s WHERE id = %s"
       valores = (novo_status, id_chamado)


       cursor.execute(sql, valores)
       conexao.commit()


       print("Status atualizado com sucesso!")


   elif opcao == "4":
       print("Encerrando o sistema...")
       break


   else:
       print("Opção inválida. Tente novamente.")

