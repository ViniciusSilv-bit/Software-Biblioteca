

estande_livros = []
contabilidade = []
usuarios_cadastrados = []

#Criando Classe Livro
class Livro:
  def __init__(self,autor,ano_publicacao,titulo,numero_copias = 0):
    self.autor = autor
    self.ano_publicacao = ano_publicacao
    self.titulo = titulo
    self.numero_copias = numero_copias
#Getters
  @property
  def autor(self):
    return self._autor

  @property
  def ano_publicacao(self):
    return self._ano_publicacao

  @property
  def titulo(self):
    return self._titulo

  @property
  def numero_copias(self):
    return self._numero_copias
#Setter
  @autor.setter
  def autor(self, new_autor):
    try:
      if isinstance(new_autor,str) and len(new_autor) > 0:
          self._autor = new_autor
    except ValueError:
      print("Digite um nome valido!")

  @ano_publicacao.setter
  def ano_publicacao(self, new_ano_publicacao):
    if isinstance(new_ano_publicacao,int):
      self._ano_publicacao = new_ano_publicacao
    else:
      print("Digite um ano valido!")

  @titulo.setter
  def titulo(self, new_titulo):
      if len(new_titulo) > 0:
          self._titulo = new_titulo
      else:
        print("Digite o nome do livro")

  @numero_copias.setter
  def numero_copias(self, new_numero_copias):
    if isinstance(new_numero_copias, int) and new_numero_copias > 0:
      self._numero_copias = new_numero_copias
    else:
      print("Digite uma quantidade valida!")

#Criando classe Usuairo
class Usuario:
  def __init__(self,nome,ID,contato):
    self.nome = nome
    self.ID = ID
    self.contato = contato
#Getters
  @property
  def nome(self):
    return self._nome

  @property
  def ID(self):
    return self._ID

  @property
  def contato(self):
    return self._contato
#Setters
  @nome.setter
  def nome(self, new_nome):
    try:
      if isinstance(new_nome,str) and len(new_nome) > 0:
          self._nome = new_nome
    except ValueError:
      print("Digite um nome valido!")

  @ID.setter
  def ID(self, new_ID):
    try:
      if isinstance(new_ID,str) and len(new_ID) > 0:
          self._ID = new_ID
    except ValueError:
      print("Digite um ID valido!")

  @contato.setter
  def contato(self, new_contato):
    try:
      if isinstance(new_contato,str) and len(new_contato) > 0:
          self._contato = new_contato
    except ValueError:
      print("Digite um contato valido!")
    except:
      print("Digite um contato valido!")

#Função que permite a realização de emprestimos
#Pesquisa pelo nome do livro no array com os livros cadastrados
#Caso exista, retorna um array com o nome do usuario solicitande, ID e nome do livro
  def emprestimos(self, Usuario, Livro, estande_livros, contabilidade):
    try:
      nome_livro = input("Digite o nome do livro: ")
      for livro in estande_livros:
        if livro.titulo == nome_livro:
          if livro.numero_copias > 0:
            Livro.numero_copias -= 1
            return contabilidade.append([Usuario._nome, Usuario._ID, Livro._titulo])
    except ValueError:
      print("Digite um titulo valido!")
    except TypeError:
      print("Digite novamente")

#Função percorre a lista de livros cadastrados e retorna todos com valor maior que 0
def livros_disponiveis(estande_livros):
  for livro in estande_livros:
    if livro.numero_copias > 0:
      print(f"O livro{livro._titulo} ainda tem {livro._numero_copias} copias disponiveis\n")

#Percorre a lista de emprestimos e retorna o nome do livro e do usuario
def livros_emprestados(contabilidade):
  for emprestimo in contabilidade:
    print(f"O livro {emprestimo[2]} está emprestado para {emprestimo[0]}")

#Criando novos livros
def novo_livro(Livro):
  autor = input("Digite o nome do autor: ")
  ano_publicacao = input("Digite o ano de publicacao: ")
  titulo = input("Digite o titulo do livro: ")
  numero_copias = input("Digite a quantidade de copias: ")

  try:
    ano_publicacao = int(ano_publicacao)
  except ValueError:
    print("Digite um ano valido!")
    return

  try:
    numero_copias = int(numero_copias)
    if numero_copias < 0:
      print("A quantidade de livros não pode ser negativa!")
      return
  except ValueError:
    print("Digite uma quantidade valida!")
    return

  novo_registro = Livro(autor,ano_publicacao,titulo,numero_copias)
  estande_livros.append(novo_registro)
  print(f"Livro '{titulo}' adicionado com sucesso")

#Recebendo o nome de um livro e pesquisando se ele existe entre os cadastrados
def consultar_livro(estande_livros):
  temp = []
  item = input("Digite a chaven de pesquisa: ")
  for livro in estande_livros:
      temp = [livro.titulo, livro.autor, str(livro.ano_publicacao), livro.numero_copias]
      for i in temp:
        try:
          if item == i:
            print(f"Título: {livro.titulo}, Autor: {livro.autor}, Ano: {livro.ano_publicacao}")
        except:
          print("Digite uma chave de pesquisa valida!")

#Cadastrando novos usuarios
def cadastrar_usuario(usuarios_cadastrados, Usuario):
  nome = input("Digite o nome do usuario: ")
  ID = input("Digite o ID do usuario: ")
  contato = input("Digite o contato do usuario: ")

  novo_usuario = Usuario(nome,ID,contato)
  usuarios_cadastrados.append(novo_usuario)
  print(f"Usuario '{nome}' adicionado com sucesso")

#Soliciantando emprestimo
def solicitar_emprestimo(usuarios_cadastrados, estande_livros, contabilidade):
    #Recendo informações para registro do emprestimo
    nome_usuario = input("Digite o nome do usuario: ")
    nome_livro = input("Digite o nome do livro: ")
    qta_copias = input("Digite a quantidade de copias: ")
    #Verificando se há livros cadastrados...
    tamanho_estande_livros = len(estande_livros)
    #... caso não
    if tamanho_estande_livros == 0:
      print("Não há livros no estande")
    else:
      #..Se sim, verifica se o nome de usuario é valido
      try:
        #Caso o nome seja valido, é aceito
        if isinstance(nome_usuario,str) and len(nome_usuario) > 0:
            nome_usuario = nome_usuario
        #...Caso o nome do usuario não seja valido, retorna erro
        else:
          print("Digite um nome valido!")
      except ValueError:
        print("Digite um nome valido!")
      #Verificando se o valor de livros solicitado é valido
      try:
        qta_copias = int(qta_copias)
        if qta_copias < 0:
          print("A quantidade de livros não pode ser negativa!")
          return
      except ValueError:
        print("Digite uma quantidade valida!")
      except TypeError:
        print("Apenas numero são aceitos!")

      #Percorrendo a lista de usuarios cadastrados
      for usuario in usuarios_cadastrados:
        i = 0
        i += 1

        #Se nome do usuario constar entre os cadastrados
        #Verifica se o livro buscado e a quantidade também são verdadeiras
        if usuario.nome == nome_usuario:
          print(f"Usuario '{nome_usuario}' encontrado!")
          for livro in estande_livros:
            if livro.titulo == nome_livro:
              print(f"Livro '{nome_livro}' encontrado!")
              if livro._numero_copias >= qta_copias:
                livro._numero_copias -= qta_copias
                print(f"O usuario'{nome_usuario} pegou emprestado o livro'{nome_livro}")

                #Retornando o emprestimo para a contabilidade
                return contabilidade.append([usuario._nome, usuario._ID, livro._titulo, livro._numero_copias])
              elif i - 1 < len(usuarios_cadastrados):
                continue
              #Caso a quantidade solicitada seja maior que a disponivel, retorna quantidade disponivel
              else:
                print(f"Esse livro tem apenas {livro.numero_copias} disponiveis")
                pass
            elif i - 1 < len(usuarios_cadastrados):
              continue
            else:
              print("Livro não encontrado")
              continue
        elif i - 1 < len(usuarios_cadastrados):
          continue
        else:
          print("Usurio não encontrado")




#Devolvendo livro tomado por emprestimo
def devolver_emprestimo(contabilidade):
  #Rebendo informações do livro e do titular do emprestimo
  titular_do_emprestimo = input("Digite o nome do titular do emprestimo: ")
  nome_livro = input("Digite o nome do livro: ")
  qta_copias = input("Digite a quantidade de copias: ")

  #Verificando se o nome do titular é valido
  try:
    if isinstance(titular_do_emprestimo,str) and len(titular_do_emprestimo) > 0:
        titular_do_emprestimo = titular_do_emprestimo
    else:
      print("Digite um nome valido!")
  except ValueError:
    print("Digite um nome valido!")

  #Verificando se o valor passado é valido
  try:
    qta_copias = int(qta_copias)
    if qta_copias < 0:
      print("A quantidade de livros não pode ser negativa!")
      return
  except ValueError:
    print("Digite uma quantidade valida!")
  except TypeError:
    print("Apenas numero são aceitos!")

  #Percorrendo a lista de emprestimos registrados
  for registro in contabilidade:
    for dado in registro:
      #Se o nome do informado constar na lista de emprestimos, percorrer a lista de livros cadastrados
      if dado == titular_do_emprestimo:
        for livro in estande_livros:
          #Se o livro devolvido constar entre os cadastrados, atribui o valor devolvido ao valor total de unidades disponveis
          if livro.titulo == nome_livro:
            livro.numero_copias += qta_copias

#Percorre lista de usuarios cadastrados e retorna as informações de cada um
def consultar_usuarios(usuarios_cadastrados):
  for usuario in usuarios_cadastrados:
    print(f"Nome: {usuario.nome}, ID: {usuario.ID}, Contato: {usuario.contato}")

novo_livro(Livro)
cadastrar_usuario(usuarios_cadastrados, Usuario)
solicitar_emprestimo(usuarios_cadastrados, estande_livros, contabilidade)
consultar_livro(estande_livros)
livros_emprestados(contabilidade)
devolver_emprestimo(contabilidade)

livros_disponiveis(estande_livros)

livros_emprestados(contabilidade)

devolver_emprestimo(contabilidade)

livros_disponiveis(estande_livros)

solicitar_emprestimo(usuarios_cadastrados, estande_livros, contabilidade)

consultar_usuarios(usuarios_cadastrados)