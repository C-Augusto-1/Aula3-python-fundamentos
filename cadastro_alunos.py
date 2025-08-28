import csv
import os
from typing import List, Dict


class Aluno:

   #Classe que representa um aluno com seus dados básicos
    
    def __init__(self, nome: str, idade: int, nota: float):
        self.nome = nome
        self.idade = idade
        self.nota = nota
    
    def exibir_informacoes(self) -> str:

    #Método para exibir as informações do aluno de forma formatada
      
        return f"Nome: {self.nome}, Idade: {self.idade}, Nota: {self.nota:.1f}"
    
    def situacao_escolar(self) -> str:

    #Método para determinar a situação do aluno

        if self.nota >= 7:
            return "Aprovado"
        elif self.nota >= 5:
            return "Recuperação"
        else:
            return "Reprovado"
    
    def to_dict(self) -> Dict[str, any]:

    #Converte o objeto Aluno para dicionário

        return {
            'nome': self.nome,
            'idade': self.idade,
            'nota': self.nota
        }

class GerenciadorAlunos:
   
   #Classe para gerenciar operações com alunos
    
    def __init__(self):
        self.alunos: List[Aluno] = []
        self.arquivo_dados = "alunos.csv"

    def adicionar_aluno(self, aluno: Aluno):    #Adiciona um aluno à lista
        self.alunos.append(aluno)

    def calcular_media_notas(self) -> float:     #Calcula a média das notas de todos os alunos
        if not self.alunos:
            return 0.0
        return sum(aluno.nota for aluno in self.alunos) / len(self.alunos)

    def contar_aprovados(self) -> int:      #Conta quantos alunos têm nota acima de 7
        return sum(1 for aluno in self.alunos if aluno.nota >= 7)
    
    def obter_nomes_ordenados(self) -> List[str]:      #Retorna lista de nomes dos alunos em ordem alfabética.
        return sorted([aluno.nome for aluno in self.alunos])
    
    def salvar_em_arquivo(self):

                #Salva os dados dos alunos em arquivo CSV.
        try:
            with open(self.arquivo_dados, 'w', newline='', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)

                     #Escreve cabeçalho

                escritor.writerow(['Nome', 'Idade', 'Nota', 'Situação'])
                
                    #Escreve dados dos alunos

                for aluno in self.alunos:
                    escritor.writerow([
                        aluno.nome, 
                        aluno.idade, 
                        aluno.nota, 
                        aluno.situacao_escolar()
                    ])
            print(f"Dados salvos com sucesso no arquivo '{self.arquivo_dados}'!")
            
        except Exception as e:
            print(f"Erro ao salvar arquivo: {e}")

    def ler_arquivo(self):      #Lê e exibe o conteúdo do arquivo de dados
        try:
            if not os.path.exists(self.arquivo_dados):
                print("Arquivo não encontrado!")
                return
            
            print(f"\nConteúdo do arquivo '{self.arquivo_dados}':")
            print("-" * 60)
            
            with open(self.arquivo_dados, 'r', encoding='utf-8') as arquivo:
                leitor = csv.reader(arquivo)
                for linha in leitor:
                    print(" | ".join(linha))
                    
        except Exception as e:
            print(f"Erro ao ler arquivo: {e}")

        # FUNÇÕES AUXILIARES 

def obter_dados_aluno() -> Aluno:

    #Função para coletar dados de um aluno via input.

    while True:
        try:
            nome = input("Digite o nome do aluno: ").strip()
            if not nome:
                print("Nome não pode estar vazio!")
                continue
            
            idade = int(input("Digite a idade do aluno: "))
            if idade <= 0 or idade > 120:
                print("Idade deve estar entre 1 e 120 anos!")
                continue
            
            nota = float(input("Digite a nota do aluno (0-10): "))
            if nota < 0 or nota > 10:
                print("Nota deve estar entre 0 e 10!")
                continue
            
            return Aluno(nome, idade, nota)
            
        except ValueError:
            print("Por favor, digite valores válidos!")
        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
            return None

def exibir_estatisticas(gerenciador: GerenciadorAlunos):

         #Exibe estatísticas dos alunos cadastrados.

    if not gerenciador.alunos:
        print("Nenhum aluno cadastrado!")
        return
    
    print("\nESTATÍSTICAS DOS ALUNOS:")
    print("-" * 40)
    
            # Média das notas

    media = gerenciador.calcular_media_notas()
    print(f"Média geral das notas: {media:.2f}")
    
            # Quantidade de aprovados

    aprovados = gerenciador.contar_aprovados()
    total = len(gerenciador.alunos)
    print(f"Alunos aprovados (nota >= 7): {aprovados}/{total}")
    
            # Nomes em ordem alfabética

    nomes_ordenados = gerenciador.obter_nomes_ordenados()
    print(f"Alunos em ordem alfabética:")
    for i, nome in enumerate(nomes_ordenados, 1):
        print(f"   {i}. {nome}")

def exibir_situacao_alunos(gerenciador: GerenciadorAlunos):

        #Exibe a situação escolar de cada aluno

    if not gerenciador.alunos:
        return
    
    print("\nSITUAÇÃO ESCOLAR DOS ALUNOS:")
    print("-" * 40)
    
    # Contadores para estatísticas

    aprovados = recuperacao = reprovados = 0
    
    # Percorre lista usando estruturas de repetição e condicionais

    for aluno in gerenciador.alunos:
        situacao = aluno.situacao_escolar()
        print(f"{aluno.nome:.<25} {situacao}")
        
        # Contabiliza estatísticas usando operadores de comparação

        if aluno.nota >= 7:
            aprovados += 1
        elif aluno.nota >= 5:
            recuperacao += 1
        else:
            reprovados += 1
    
    print("\nResumo:")
    print(f"   Aprovados: {aprovados}")
    print(f"   Recuperação: {recuperacao}")
    print(f"   Reprovados: {reprovados}")

def menu_principal() -> int:

            #Exibe menu principal e retorna opção escolhida.

    print("1. Cadastrar novo aluno")
    print("2. Exibir estatísticas")
    print("3. Exibir situação dos alunos")
    print("4. Listar todos os alunos")
    print("5. Salvar dados em arquivo")
    print("6. Ler arquivo de dados")
    print("7. Sair do programa")
    
    while True:
        try:
            opcao = int(input("Digite sua opção (1-7): "))
            if 1 <= opcao <= 7:
                return opcao
            else:
                print("Opção inválida! Digite um número entre 1 e 7.")
        except ValueError:
            print("Por favor, digite um número válido!")

def listar_alunos(gerenciador: GerenciadorAlunos):       #Lista todos os alunos cadastrados.
    if not gerenciador.alunos:
        print("Nenhum aluno cadastrado!")
        return
    
    print("\nLISTA DE ALUNOS CADASTRADOS:")
    print("-" * 60)
    
    for i, aluno in enumerate(gerenciador.alunos, 1):
        print(f"{i:2d}. {aluno.exibir_informacoes()}")

        # PROGRAMA PRINCIPAL
        
def main():
    #Função principal do programa
    # Inicializa gerenciador

    gerenciador = GerenciadorAlunos()
    
    print("SISTEMA DE CADASTRO DE ALUNOS")
    print("=" * 60)
    
    # Loop principal do programa
    while True:
        opcao = menu_principal()
        
        if opcao == 1:
            print("\nCADASTRAR NOVO ALUNO")
            print("-" * 30)
            aluno = obter_dados_aluno()
            if aluno:
                gerenciador.adicionar_aluno(aluno)
                print(f"Aluno '{aluno.nome}' cadastrado com sucesso!")
        
        elif opcao == 2:
            exibir_estatisticas(gerenciador)
        
        elif opcao == 3:
            exibir_situacao_alunos(gerenciador)
        
        elif opcao == 4:
            listar_alunos(gerenciador)
        
        elif opcao == 5:
            if gerenciador.alunos:
                gerenciador.salvar_em_arquivo()
            else:
                print("Nenhum aluno cadastrado para salvar!")
        
        elif opcao == 6:
            gerenciador.ler_arquivo()
        
        elif opcao == 7:
            print("\nObrigado por usar o Sistema de Cadastro de Alunos!")
            print("Até logo!")
            break
        
        # Pausa para o usuário ler as informações
        input("\nPressione Enter para continuar...")

        # EXECUÇÃO DO PROGRAMA
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma encerrado pelo usuário. Até logo!")
    except Exception as e:
        print(f"\nErro inesperado: {e}")
        print("Por favor, reinicie o programa.")